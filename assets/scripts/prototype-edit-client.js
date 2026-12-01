/* PM 原型编辑客户端：页面级编辑 + 卡片增删排序 + 保存（HTML 内置改动清单）
 * 用法：原型页在 export client 之后引入本脚本；平铺模式左下角出现「✏️ 编辑原型」。
 * 保存仅下载一份更新后的 HTML，改动清单以 <script type="application/json" id="pm-proto-changes"> 内嵌。
 */
(function () {
  'use strict';
  if (window.__pmProtoEditLoaded) return;
  window.__pmProtoEditLoaded = true;

  var EDIT_SELECTOR = [
    '.nav-title', '.intro', '.dev-name .t', '.dev-sub', '.badge', '.logout-btn',
    '.sheet-title', '.sheet-body', '.btn', '.link-btn',
    '.empty-title', '.empty-sub', '.kicked-title', '.kicked-sub',
    '.statusbar > span:first-child'
  ].join(',');

  var editing = false;
  var baseline = null;
  var toolbar = null;
  var toastEl = null;
  var exportFabEl = null;
  var exportFabPrevDisplay = '';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function removeAll(list) {
    list.forEach(function (el) { if (el.parentNode) el.parentNode.removeChild(el); });
  }
  function isTiled() { return document.body.classList.contains('tiled'); }
  function devices() { return $$('.device'); }
  function deviceId(dev) { return dev.id || ('screen-' + (devices().indexOf(dev) + 1)); }
  function wrapperOf(dev) { return dev.closest('.device-wrapper') || dev.parentElement; }
  function screenLabel(dev) {
    var wrapper = wrapperOf(dev);
    var label = wrapper ? wrapper.querySelector('.device-label') : null;
    return label ? label.textContent.trim() : deviceId(dev);
  }
  function editableEls(root) { return $$(EDIT_SELECTOR, root); }
  function cardOf(el) { return el.closest ? el.closest('.device-card') : null; }
  function cardName(card) {
    var t = card.querySelector('.dev-name .t');
    var name = t ? t.textContent : (card.getAttribute('data-name') || '');
    return name.trim();
  }
  function selectorOf(el) {
    var cls = (el.className || '').toString().trim().split(/\s+/).filter(Boolean);
    return el.tagName.toLowerCase() + (cls.length ? '.' + cls.join('.') : '');
  }
  function domPath(el, root) {
    var parts = [];
    var node = el;
    while (node && node !== root) {
      var index = 1;
      var sib = node;
      while ((sib = sib.previousElementSibling)) {
        if (sib.tagName === node.tagName) index += 1;
      }
      parts.unshift(node.tagName.toLowerCase() + ':' + index);
      node = node.parentElement;
    }
    return parts.join('/');
  }

  function snapshot() {
    return devices().map(function (dev) {
      return {
        id: deviceId(dev),
        label: screenLabel(dev),
        texts: editableEls(dev).map(function (el) {
          var card = cardOf(el);
          return {
            path: domPath(el, dev),
            element: selectorOf(el),
            card: card ? cardName(card) : '',
            text: el.textContent
          };
        }),
        cards: $$('.device-card', dev).map(cardName)
      };
    });
  }

  function ensureNameWraps() {
    $$('.dev-name').forEach(function (nameEl) {
      if (nameEl.querySelector('.t')) return;
      var text = '';
      var moved = false;
      Array.prototype.slice.call(nameEl.childNodes).forEach(function (node) {
        if (node.nodeType === 3 && node.textContent.trim()) {
          text += node.textContent;
          nameEl.removeChild(node);
          moved = true;
        }
      });
      if (!moved) return;
      var span = document.createElement('span');
      span.className = 't';
      span.textContent = text;
      nameEl.insertBefore(span, nameEl.firstChild);
    });
  }

  function flattenBreaks(el) {
    var brs = $$('br', el);
    if (!brs.length) return;
    brs.forEach(function (br) {
      br.parentNode.replaceChild(document.createTextNode('\n'), br);
    });
    el.style.whiteSpace = 'pre-line';
  }

  function applyEditable(root) {
    editableEls(root).forEach(function (el) {
      flattenBreaks(el);
      el.setAttribute('contenteditable', 'plaintext-only');
      if (el.contentEditable === 'inherit') el.setAttribute('contenteditable', 'true');
    });
  }

  function removeEditable(root) {
    $$('[contenteditable]', root).forEach(function (el) {
      el.removeAttribute('contenteditable');
    });
  }

  function onInput(event) {
    var target = event.target;
    if (!target || !target.classList) return;
    if (target.classList.contains('t')) {
      var card = cardOf(target);
      if (card) card.setAttribute('data-name', target.textContent.trim());
    }
  }

  function decorateCards(dev) {
    $$('.device-card', dev).forEach(function (card) {
      if (card.querySelector('.pm-card-ctl')) return;
      var ctl = document.createElement('div');
      ctl.className = 'pm-card-ctl';
      ctl.setAttribute('contenteditable', 'false');
      ctl.innerHTML =
        '<button type="button" data-act="up" title="上移">↑</button>' +
        '<button type="button" data-act="down" title="下移">↓</button>' +
        '<button type="button" data-act="del" title="删除卡片">✕</button>';
      ctl.addEventListener('click', function (event) {
        var btn = event.target.closest('button');
        if (!btn) return;
        var act = btn.getAttribute('data-act');
        var prev = card.previousElementSibling;
        var next = card.nextElementSibling;
        if (act === 'up' && prev && prev.classList.contains('device-card')) {
          card.parentNode.insertBefore(card, prev);
        } else if (act === 'down' && next && next.classList.contains('device-card')) {
          card.parentNode.insertBefore(next, card);
        } else if (act === 'del') {
          card.parentNode.removeChild(card);
        }
      });
      card.appendChild(ctl);
    });

    if (!$('.pm-add-card', dev)) {
      var content = $('.content', dev);
      if (content) {
        var addBtn = document.createElement('button');
        addBtn.type = 'button';
        addBtn.className = 'pm-add-card';
        addBtn.setAttribute('contenteditable', 'false');
        addBtn.textContent = '＋ 添加设备卡片';
        addBtn.addEventListener('click', function () { addCard(dev); });
        content.appendChild(addBtn);
      }
    }
  }

  function addCard(dev) {
    var cards = $$('.device-card', dev);
    var source = null;
    var i;
    for (i = cards.length - 1; i >= 0; i -= 1) {
      if (cards[i].querySelector('.logout-btn')) { source = cards[i]; break; }
    }
    if (!source) source = cards[cards.length - 1];
    if (!source) { showToast('本页还没有设备卡片，无法添加'); return; }

    var clone = source.cloneNode(true);
    removeAll($$('.pm-card-ctl', clone));
    clone.classList.remove('offline');
    removeAll($$('.badge', clone));
    var nameEl = clone.querySelector('.dev-name .t');
    if (nameEl) nameEl.textContent = '新设备';
    var sub = clone.querySelector('.dev-sub');
    if (sub) sub.textContent = '上海 · 最近活跃：刚刚';
    clone.setAttribute('data-name', '新设备');
    if (!clone.querySelector('.logout-btn')) {
      var logout = document.createElement('button');
      logout.type = 'button';
      logout.className = 'logout-btn';
      logout.textContent = '下线';
      logout.setAttribute('onclick', 'askLogout(this)');
      clone.appendChild(logout);
    }
    source.parentNode.insertBefore(clone, source.nextSibling);

    applyEditable(clone);
    decorateCards(dev);
    var focusEl = clone.querySelector('.dev-name .t');
    if (focusEl) {
      var range = document.createRange();
      range.selectNodeContents(focusEl);
      var selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      focusEl.focus();
    }
  }

  function decorateOverlays(dev) {
    var mask = dev.querySelector('.sheet-mask');
    if (!mask || dev.querySelector('.pm-overlay-toggle')) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'pm-overlay-toggle';
    btn.setAttribute('contenteditable', 'false');
    btn.textContent = '👁 预览弹层';
    btn.addEventListener('click', function () {
      mask.hidden = !mask.hidden;
      btn.textContent = mask.hidden ? '👁 预览弹层' : '✕ 收起弹层';
      if (!mask.hidden) applyEditable(mask);
    });
    dev.appendChild(btn);
  }

  function buildToolbar() {
    toolbar = document.createElement('div');
    toolbar.className = 'pm-proto-toolbar';
    toolbar.setAttribute('contenteditable', 'false');
    toolbar.innerHTML =
      '<button type="button" class="pm-edit-start">✏️ 编辑原型</button>' +
      '<button type="button" class="pm-edit-save" hidden>💾 保存修改</button>' +
      '<button type="button" class="pm-edit-cancel" hidden>↩ 放弃修改</button>' +
      '<span class="pm-edit-hint" hidden>编辑中：点文字直接改，卡片可 ↑ ↓ ✕</span>';
    document.body.appendChild(toolbar);
    toolbar.querySelector('.pm-edit-start').addEventListener('click', enterEdit);
    toolbar.querySelector('.pm-edit-save').addEventListener('click', save);
    toolbar.querySelector('.pm-edit-cancel').addEventListener('click', function () {
      if (window.confirm('放弃本次所有修改，恢复打开时的内容？')) window.location.reload();
    });
  }

  function updateToolbar() {
    if (!toolbar) return;
    toolbar.style.display = isTiled() ? '' : 'none';
    toolbar.querySelector('.pm-edit-start').hidden = editing;
    toolbar.querySelector('.pm-edit-save').hidden = !editing;
    toolbar.querySelector('.pm-edit-cancel').hidden = !editing;
    toolbar.querySelector('.pm-edit-hint').hidden = !editing;
  }

  function enterEdit() {
    if (editing || !isTiled()) return;
    editing = true;
    document.body.classList.add('pm-editing');
    exportFabEl = document.getElementById('exportFab');
    if (exportFabEl) {
      exportFabPrevDisplay = exportFabEl.style.display || '';
      exportFabEl.style.display = 'none';
    }
    devices().forEach(function (dev) {
      applyEditable(dev);
      decorateCards(dev);
      decorateOverlays(dev);
    });
    document.addEventListener('input', onInput, true);
    baseline = snapshot();
    updateToolbar();
    showToast('编辑模式：点文字直接修改；弹层内容点「👁 预览弹层」后编辑', 3800);
  }

  function exitEdit() {
    if (!editing) return;
    editing = false;
    document.removeEventListener('input', onInput, true);
    removeEditable(document);
    removeAll($$('.pm-card-ctl, .pm-add-card, .pm-overlay-toggle'));
    $$('.sheet-mask').forEach(function (mask) { mask.hidden = true; });
    document.body.classList.remove('pm-editing');
    if (exportFabEl) {
      exportFabEl.style.display = exportFabPrevDisplay;
      exportFabEl = null;
      exportFabPrevDisplay = '';
    }
    updateToolbar();
  }

  function minus(a, b) {
    var counts = {};
    b.forEach(function (item) { counts[item] = (counts[item] || 0) + 1; });
    return a.filter(function (item) {
      if (counts[item]) { counts[item] -= 1; return false; }
      return true;
    });
  }

  function diffScreens(base, current) {
    var changed = false;
    var screens = current.map(function (screen, index) {
      var old = base[index] || { texts: [], cards: [] };
      var oldTexts = {};
      old.texts.forEach(function (item) { oldTexts[item.path] = item; });
      var currentPaths = {};
      var textChanges = [];
      screen.texts.forEach(function (item) {
        currentPaths[item.path] = true;
        var before = oldTexts[item.path];
        if (before && before.text !== item.text) {
          textChanges.push({
            card: item.card,
            element: item.element,
            from: before.text.trim(),
            to: item.text.trim()
          });
        } else if (!before && item.text.trim()) {
          textChanges.push({
            card: item.card,
            element: item.element,
            from: '',
            to: item.text.trim(),
            note: '新增元素'
          });
        }
      });
      old.texts.forEach(function (item) {
        if (!currentPaths[item.path] && item.text.trim()) {
          textChanges.push({
            card: item.card,
            element: item.element,
            from: item.text.trim(),
            to: '',
            note: '元素不存在'
          });
        }
      });

      var beforeCards = old.cards.slice();
      var afterCards = screen.cards.slice();
      var added = minus(afterCards, beforeCards);
      var removed = minus(beforeCards, afterCards);
      var reordered = added.length === 0 && removed.length === 0 &&
        beforeCards.join('\u0001') !== afterCards.join('\u0001');
      if (textChanges.length || added.length || removed.length || reordered) changed = true;
      return {
        screenId: screen.id,
        screen: screen.label,
        textChanges: textChanges,
        cards: {
          before: beforeCards,
          after: afterCards,
          added: added,
          removed: removed,
          reordered: reordered
        }
      };
    });
    return { changed: changed, screens: screens };
  }

  function buildSavedHtml(diff) {
    var root = document.documentElement.cloneNode(true);
    removeAll($$('.pm-proto-toolbar, .pm-card-ctl, .pm-add-card, .pm-overlay-toggle, .pm-edit-toast, .pm-proto-edit-style', root));
    $$('[contenteditable]', root).forEach(function (el) { el.removeAttribute('contenteditable'); });
    $$('.sheet-mask', root).forEach(function (mask) { mask.setAttribute('hidden', ''); });
    $$('body', root).forEach(function (body) { body.classList.remove('pm-editing'); });
    var fab = $('#exportFab', root);
    if (fab) {
      if (exportFabPrevDisplay) fab.style.display = exportFabPrevDisplay;
      else fab.style.removeProperty('display');
    }
    var oldLog = $('#pm-proto-changes', root);
    if (oldLog && oldLog.parentNode) oldLog.parentNode.removeChild(oldLog);
    var body = $('body', root);
    if (body) {
      var log = document.createElement('script');
      log.type = 'application/json';
      log.id = 'pm-proto-changes';
      log.textContent = JSON.stringify({
        generator: 'pm-proto-edit',
        savedAt: new Date().toISOString(),
        file: fileBase() + '.html',
        screens: diff.screens
      }, null, 2).replace(/</g, '\\u003c');
      body.appendChild(log);
    }
    return '<!DOCTYPE html>\n' + root.outerHTML;
  }

  function save() {
    var current = snapshot();
    var diff = diffScreens(baseline || current, current);
    if (!diff.changed) {
      showToast('没有检测到改动，未生成新文件');
      return;
    }
    download(fileBase() + '.html', buildSavedHtml(diff));
    exitEdit();
    baseline = snapshot();
    showToast('已下载更新后的原型 HTML（内置改动清单）。用它覆盖项目里的同名原型文件，再让我同步 PRD。', 6800);
  }

  function download(filename, content) {
    var blob = new Blob([content], { type: 'text/html;charset=utf-8' });
    var url = URL.createObjectURL(blob);
    var anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = filename;
    document.body.appendChild(anchor);
    anchor.click();
    setTimeout(function () {
      URL.revokeObjectURL(url);
      if (anchor.parentNode) anchor.parentNode.removeChild(anchor);
    }, 500);
  }

  function fileBase() {
    var name = window.location.pathname.split('/').pop() || 'prototype.html';
    return decodeURIComponent(name).replace(/\.html?$/i, '');
  }

  function showToast(message, duration) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'pm-edit-toast';
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = message;
    toastEl.classList.add('show');
    clearTimeout(showToast.timer);
    showToast.timer = setTimeout(function () { toastEl.classList.remove('show'); }, duration || 2600);
  }

  function injectStyle() {
    var style = document.createElement('style');
    style.className = 'pm-proto-edit-style';
    style.textContent = [
      '.pm-proto-toolbar{position:fixed;left:24px;bottom:24px;z-index:120;display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-family:inherit;}',
      '.pm-proto-toolbar button{border:1px solid #d8d4f0;background:#fff;color:#3b357a;border-radius:12px;padding:12px 18px;font-size:14px;font-weight:700;cursor:pointer;box-shadow:0 4px 16px rgba(91,91,214,.18);font-family:inherit;}',
      '.pm-proto-toolbar button:hover{border-color:#5b5bd6;}',
      '.pm-proto-toolbar .pm-edit-save{background:#5b5bd6;border-color:#5b5bd6;color:#fff;}',
      '.pm-edit-hint{background:rgba(33,33,45,.92);color:#fff;border-radius:10px;padding:8px 12px;font-size:12.5px;}',
      'body.pm-editing .device{outline:2px dashed #b9b4ea;outline-offset:4px;}',
      'body.pm-editing .device-card{position:relative;padding-top:44px;}',
      '.pm-card-ctl{position:absolute;top:10px;right:10px;display:flex;gap:4px;z-index:5;}',
      '.pm-card-ctl button{width:26px;height:26px;padding:0;border:1px solid #d8d4f0;background:#fff;border-radius:8px;font-size:13px;line-height:24px;cursor:pointer;color:#4b4a63;font-family:inherit;}',
      '.pm-card-ctl button[data-act="del"]{color:#e02424;border-color:#f3c6c6;}',
      '.pm-add-card{display:block;width:100%;border:1px dashed #b9b4ea;border-radius:12px;background:#fbfaff;color:#5b5bd6;font-size:13.5px;font-weight:600;padding:11px 0;margin:2px 0 8px;cursor:pointer;font-family:inherit;}',
      '.pm-overlay-toggle{position:absolute;right:12px;bottom:12px;z-index:35;border:1px solid #d8d4f0;border-radius:999px;background:#fff;color:#5b5bd6;font-size:12.5px;font-weight:600;padding:8px 14px;cursor:pointer;font-family:inherit;box-shadow:0 4px 14px rgba(91,91,214,.18);}',
      'body.pm-editing [contenteditable]{outline:none;border-radius:4px;cursor:text;}',
      'body.pm-editing [contenteditable]:focus{background:#f4f2ff;box-shadow:0 0 0 2px #cfc9f5;}',
      '.pm-edit-toast{position:fixed;left:50%;bottom:110px;transform:translateX(-50%);background:rgba(33,33,45,.92);color:#fff;font-size:13px;padding:10px 18px;border-radius:10px;z-index:130;max-width:620px;text-align:center;opacity:0;transition:opacity .2s;pointer-events:none;}',
      '.pm-edit-toast.show{opacity:1;}'
    ].join('\n');
    document.head.appendChild(style);
  }

  document.addEventListener('paste', function (event) {
    if (!editing) return;
    var target = event.target;
    var host = target.closest ? target.closest('[contenteditable]') : null;
    if (!host || !host.isContentEditable) return;
    event.preventDefault();
    var text = (event.clipboardData || window.clipboardData).getData('text/plain');
    document.execCommand('insertText', false, text);
  }, true);

  document.addEventListener('click', function (event) {
    if (!editing) return;
    var target = event.target;
    if (target.closest && target.closest('#exportFab')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      showToast('编辑中不能导出截图：请先「保存修改」或「放弃修改」');
      return;
    }
    var host = target.closest ? target.closest('[contenteditable]') : null;
    if (host && host.isContentEditable && host.tagName === 'BUTTON') {
      event.preventDefault();
      event.stopPropagation();
    }
  }, true);

  function init() {
    if (!devices().length) return;
    ensureNameWraps();
    injectStyle();
    buildToolbar();
    updateToolbar();
    window.addEventListener('hashchange', function () {
      setTimeout(function () {
        if (!isTiled() && editing) exitEdit();
        updateToolbar();
      }, 0);
    });
    window.PMProtoEdit = {
      snapshot: snapshot,
      isEditing: function () { return editing; }
    };
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
