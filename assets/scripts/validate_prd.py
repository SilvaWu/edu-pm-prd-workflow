#!/usr/bin/env python3
"""PRD 格式校验（v2.10 工作流 §5.2 的第一步）。

用法：
    python3 validate_prd.py [需求名/需求文档/需求名-PRD.html ...]
    py -3 validate_prd.py …            # Windows 上没有 python3 命令

不带参数时，从当前目录向下查找所有 *-PRD.html 逐个校验。
退出码 0 = 全部通过；1 = 有文件未通过；2 = 没找到文件。

校验的是「机械可判定」的部分：章节独立性、固定表头与列数、
埋点命名、详细方案的「h3/h4 + section.fn」分节结构（废弃的四列 scheme-table 直接报错）、
四个必出块（需求描述/流程说明/界面原型/页面元素）齐全、
流程说明为真实嵌入图或分步文字、界面原型有内容、描述列分块与逐条换行、
页面元素五列表（元素名称/类型/长度范围/元素说明/交互说明）与弹层命名、
无像素尺寸、术语/角色表表头、文档级 style 位置、章节编号连续性。
视觉类检查（遮挡、字号、配色统一）仍需人工按 §4.3 / §4.6 核对。
"""
import sys
import re
from pathlib import Path
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}

CORE_SECTIONS = ["项目信息", "版本记录", "需求背景", "需求目标", "详细方案"]

SCHEMAS = {
    "version-table":  ["版本", "日期", "修订人", "修订说明"],
    "overview-table": ["模块", "一级功能", "说明"],
    "tracking-table": ["序号", "埋点名", "埋点中文名", "埋点类型", "埋点参数", "参数值"],
}

FUNCTION_BLOCKS = ["需求描述", "流程说明", "界面原型", "页面元素"]

CN_NUM = "一二三四五六七八九十"


class Node:
    def __init__(self, tag, attrs=(), parent=None):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children = []

    def text(self):
        return "".join(x.text() if isinstance(x, Node) else x for x in self.children)

    def find(self, tag=None, css_class=None):
        result = []
        for child in self.children:
            if not isinstance(child, Node):
                continue
            if (tag is None or child.tag == tag) and (
                css_class is None or css_class in child.attrs.get("class", "").split()
            ):
                result.append(child)
            result.extend(child.find(tag, css_class))
        return result

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()


class Tree(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.current = self.root
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        node = self.current
        while node.parent and node.tag != tag:
            node = node.parent
        if node.parent:
            self.current = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def _section_of(root):
    """Return a function mapping a node to the nearest preceding h2 heading text."""
    order = {id(n): i for i, n in enumerate(root.walk())}
    heads = [(order[id(n)], n.text().strip())
             for n in root.walk() if n.tag == "h2"]

    def lookup(node):
        idx = order.get(id(node), -1)
        found = ""
        for i, txt in heads:
            if i < idx:
                found = txt
            else:
                break
        return found

    return lookup


def _own_rows(table):
    """Only rows of this table — skip rows of tables nested inside desc cells."""
    rows = []

    def walk(node):
        for child in node.children:
            if not isinstance(child, Node):
                continue
            if child.tag == "table":
                continue
            if child.tag == "tr":
                rows.append(child)
            else:
                walk(child)

    walk(table)
    return rows


def _block_title(block):
    for tag in ("h5", "h4", "b"):
        nodes = block.find(tag)
        if nodes:
            return nodes[0].text().strip().strip("【】")
    return ""


def _check_element_table(block, scope, errors):
    """【页面元素】必须是五列表（元素名称/类型/长度范围/元素说明/交互说明）；弹层登记命名且提及带名；不写像素尺寸。"""
    tables = block.find("table", "element-table")
    if not tables:
        errors.append("【页面元素】必须使用固定五列表 element-table（元素名称/类型/长度范围/元素说明/交互说明）")
        return
    popups = []
    heads_ok = ["元素名称", "类型", "长度范围", "元素说明", "交互说明"]
    for table in tables:
        rows = _own_rows(table)
        heads = [c.text().strip() for c in rows[0].children
                 if isinstance(c, Node) and c.tag == "th"] if rows else []
        if heads != heads_ok:
            errors.append("element-table 表头必须为：" + "、".join(heads_ok) + "（实际："
                          + "、".join(heads) + "）")
        for row in rows[1:]:
            cells = [c for c in row.children if isinstance(c, Node) and c.tag == "td"]
            if len(cells) != 5:
                errors.append("element-table 每行必须有五个单元格（元素名称｜类型｜长度范围｜元素说明｜交互说明）")
                continue
            name = cells[0].text().strip()
            kind = cells[1].text().strip()
            if not name or not kind:
                errors.append("element-table 的元素名称和类型不能为空")
            if re.search(r"\d+\s*(?:px|PX)|\d+\s*[×xX]\s*\d+", row.text()):
                errors.append("元素表不写像素尺寸/热区大小（有 UI 以 UI 为准）：" + name)
            if "弹层" in kind:
                if not name.endswith("弹层"):
                    errors.append("弹层元素的名称必须以「弹层」结尾：" + name)
                if name:
                    popups.append(name)
            if name == "页面级交互":
                errors.append("「页面级交互」不要写成元素表行，写在表格下方独立段落（页面级交互：…）")
    for line in scope.find("p") + scope.find("li"):
        text = line.text()
        for name in popups:
            text = text.replace(name, "")
        if "弹层" in text:
            errors.append("交互中提到弹层必须使用登记的弹层名（如「下线确认弹层」），不能裸写“弹层”")
            break


def _check_named_tables(root, errors):
    """需求概述里术语/角色小表的固定表头（按所在 h3 识别）。"""
    last_h3 = ""
    for node in root.walk():
        if node.tag == "h3":
            last_h3 = node.text().strip()
        elif node.tag == "table" and "rule-table" in node.attrs.get("class", "").split():
            rows = node.find("tr")
            heads = [c.text().strip() for c in rows[0].children
                     if isinstance(c, Node) and c.tag == "th"] if rows else []
            if "术语" in last_h3 and heads != ["名词术语", "说明"]:
                errors.append("术语说明表表头必须为：名词术语、说明")
            elif "角色" in last_h3 and heads != ["角色", "说明", "权限差异"]:
                errors.append("角色说明表表头必须为：角色、说明、权限差异")


def _check_scope_headings(root, errors):
    if not root.find("div", "scope-card") and not root.find("div", "risk-card"):
        return
    headings = [n.text().strip() for n in root.find("h3")]
    for expected in ("3.1 本期范围", "3.2 本期不做什么 / 暂不展开"):
        if expected not in headings:
            errors.append("范围块标题必须为独立 h3：" + expected)


def _check_fn_sections(root, section_of, errors):
    """详细方案：h3 一级模块 + h4 二级功能 + section.fn[data-preview]，四个必出块齐全。"""
    sections = [n for n in root.walk()
                if n.tag == "section" and "fn" in n.attrs.get("class", "").split()]
    for table in root.find("table", "scheme-table"):
        errors.append("详细方案已废弃四列 scheme-table：改为 h3 一级模块 + h4 二级功能 + section.fn 分节（见 §2.3）")
    if not sections:
        errors.append("详细方案必须使用 section.fn 分节（至少一个功能节，见 §2.3）")
        return
    if not any(n.tag == "h3" and section_of(n).endswith("详细方案") for n in root.walk()):
        errors.append("详细方案必须至少有一个 h3 一级模块标题")
    for sec in sections:
        chapter = section_of(sec)
        if not chapter.endswith("详细方案"):
            errors.append("section.fn 只能出现在「详细方案」章节内（当前位于：" + (chapter or "未识别章节") + "）")
        if "data-preview" not in sec.attrs:
            errors.append("每个 section.fn 必须带 data-preview（供双栏滚动联动）")
        if not sec.find("h4"):
            errors.append("每个 section.fn 必须有 h4 二级功能标题")
        blocks = {}
        for block in sec.find(css_class="desc-block"):
            title = _block_title(block)
            blocks[title] = block
            if title == "交互说明":
                errors.append("交互说明已并入元素表最后一列，不要单设交互说明块")
            items = [n for n in block.children
                     if isinstance(n, Node) and n.tag in ("p", "ol", "ul")]
            if not items and not block.find("table") and not block.find("iframe") and not block.find("img"):
                errors.append("描述分块需要独立段落或列表：" + (title or "（无标题分块）"))
            if block.find("b") and any(b.text().strip().startswith("【") for b in block.find("b")):
                errors.append("块标题已改为不带【】的 h5 小标题，不要再写" + block.find("b")[0].text().strip())
        for name in FUNCTION_BLOCKS:
            if name in blocks:
                continue
            errors.append("功能节缺少必出块：" + name)
        split = None
        for table in sec.find("table"):
            if "pe-split" in table.attrs.get("class", "").split():
                split = table
                break
        if split is None:
            errors.append("界面原型与页面元素必须并排成一行：用 table.pe-split 两列（原型 1/3、页面元素 2/3）")
        else:
            split_blocks = split.find(css_class="desc-block")
            split_titles = [_block_title(b) for b in split_blocks]
            if split_titles != ["界面原型", "页面元素"]:
                errors.append("pe-split 两列必须依次是「界面原型」「页面元素」（实际："
                              + "、".join(split_titles or ["空"]) + "）")
            for block in sec.find(css_class="desc-block"):
                if _block_title(block) in ("界面原型", "页面元素") and block not in split_blocks:
                    errors.append("界面原型/页面元素必须放进 pe-split 左右两列，不能上下堆叠")
                    break
        flow = blocks.get("流程说明")
        if flow is not None:
            has_media = bool(flow.find("iframe") or flow.find("img"))
            has_text = any(isinstance(n, Node) and n.tag in ("p", "ol", "ul") and n.text().strip()
                           for n in flow.children)
            if has_media and has_text:
                errors.append("流程说明已有流程图，不要再重复写文字步骤")
            elif not has_media and not has_text:
                errors.append("流程说明必须有流程图（iframe/img）；确实画不出图时，用分步文字（进入 → 操作 → 结果）代替")
        proto = blocks.get("界面原型")
        if proto is not None and not (proto.find("img") or proto.find("iframe")):
            errors.append("界面原型必须有内容（img.proto-shot 或可交互 iframe）")
        elem = blocks.get("页面元素")
        if elem is not None:
            _check_element_table(elem, sec, errors)
        for line in sec.find("p") + sec.find("li"):
            if len(re.findall(r"(?:^|\s|[；;])\d+[、．.]", line.text())) > 1:
                errors.append("每条交互必须独立成段（多个编号不能挤在一句里）")
        if sec.find("br"):
            errors.append("功能节不要用 <br> 硬换行，改用独立 <p>")


def validate_prd(content):
    root = Tree(content).root
    h2 = [n.text().strip() for n in root.find("h2")]
    errors = []

    # ---- 1. 核心章节与独立性 ----
    for name in CORE_SECTIONS:
        if not any(h.endswith(name) for h in h2):
            errors.append("缺少独立章节：" + name)
    if any("项目信息" in h and "版本记录" in h for h in h2):
        errors.append("项目信息和版本记录必须分开成两张表/两个章节")
    if any(("边界" in h or "异常处理" in h) for h in h2):
        errors.append("不设独立的异常/边界章节；边界情况写进详细方案对应功能节的【边界说明】")

    # ---- 2. 章节编号连续性 ----
    numbered = []
    for h in h2:
        m = re.match(r"^([一二三四五六七八九十]+)、", h)
        if m:
            numbered.append((m.group(1), h))
    expected = list(CN_NUM[: len(numbered)])
    actual = [n for n, _ in numbered]
    if actual and actual != expected:
        errors.append("章节编号不连续（应从 一 开始顺排）：实际为 " + "、".join(actual))

    # ---- 3. 固定表头与列数 ----
    for css, expect in SCHEMAS.items():
        tables = root.find("table", css)
        required = css == "version-table" or any(
            ("数据埋点" in h if css == "tracking-table"
             else "需求概述" in h if css == "overview-table" else False)
            for h in h2
        )
        if required and not tables:
            errors.append("缺少规范表格：" + css)
        for table in tables:
            rows = _own_rows(table)
            if not rows:
                errors.append(css + " 没有表头行")
                continue
            heads = [c.text().strip() for c in rows[0].children
                     if isinstance(c, Node) and c.tag == "th"]
            if heads != expect:
                errors.append(css + " 表头必须为：" + "、".join(expect) + "（实际：" + "、".join(heads) + "）")

    # ---- 4. 项目信息必须独立双列表 ----
    meta = root.find("table", "meta-table")
    if not meta:
        errors.append("项目信息应使用独立 meta-table")
    else:
        for table in meta:
            for row in table.find("tr"):
                cells = [c for c in row.children if isinstance(c, Node) and c.tag in ("td", "th")]
                if len(cells) != 2:
                    errors.append("项目信息应为双列（字段 | 值）")
                    break

    # ---- 5. 详细方案：分节结构 + 必出块 + 元素表 ----
    _check_fn_sections(root, _section_of(root), errors)

    # ---- 6. 埋点命名与列数 ----
    for table in root.find("table", "tracking-table"):
        rows = _own_rows(table)
        for row in rows[1:]:
            cells = [c for c in row.children if isinstance(c, Node) and c.tag == "td"]
            if not cells:
                continue
            if len(cells) != 6:
                errors.append("埋点表每行必须有六列（缺的格写「待确认（用户提供参考）」，不要留空）")
                continue
            event = cells[1].text().strip()
            if not re.fullmatch(r"[a-z][a-z0-9]*(?:_[a-z0-9]+)+", event) or len(event) > 48:
                errors.append("埋点名需要简短英文 snake_case：" + event)

    # ---- 7. 文档级 style 必须在 #prdContent 内（一键复制全文才带得走样式）----
    # 只做"存在性"判定：<head> 放公共骨架样式、正文样式放 <main> 内是正常分工，
    # 但 #prdContent 内必须至少有一份正文样式，否则复制出去的正文会掉格式。
    main_nodes = [m for m in root.find("main") if m.attrs.get("id") == "prdContent"]
    if not main_nodes:
        errors.append("缺少 <main id=\"prdContent\"> 正文容器")
    elif not any(m.find("style") for m in main_nodes):
        errors.append("#prdContent 内没有正文 <style>；一键复制全文会丢掉正文排版样式")

    # ---- 8. 需求目标不应是任务清单 ----
    goal_tables = root.find("table", "goal-table")
    for tbl in goal_tables:
        rows = _own_rows(tbl)
        heads = [c.text().strip() for c in rows[0].children
                 if isinstance(c, Node) and c.tag == "th"] if rows else []
        if heads != ["用户结果", "衡量指标", "统计口径", "预期方向", "目标值"]:
            errors.append("goal-table 表头必须为：用户结果、衡量指标、统计口径、预期方向、目标值")

    # ---- 9. 需求概述里术语/角色小表的固定表头 ----
    _check_named_tables(root, errors)
    _check_scope_headings(root, errors)

    if errors:
        raise ValueError("PRD 格式检查未通过：\n" + "\n".join(dict.fromkeys(errors)))
    return True


def main(argv):
    if len(argv) > 1:
        files = [Path(p) for p in argv[1:]]
    else:
        # 默认只扫 `[需求名]/需求文档/*-PRD.html`——项目里的历史 PRD / 分享源文件 /
        # 需求挖掘目录下的旧稿不按本规范撰写，扫进来只会制造噪音。
        files = sorted(Path.cwd().glob("*/需求文档/*-PRD.html"))
        if not files:
            files = sorted(Path.cwd().glob("*-PRD.html"))
    if not files:
        print("没有找到 *-PRD.html（可显式传入路径，或在本项目根目录运行）")
        return 2

    failed = 0
    for path in files:
        try:
            validate_prd(path.read_text(encoding="utf-8"))
            print("PASS  " + str(path))
        except ValueError as exc:
            failed += 1
            print("FAIL  " + str(path))
            for line in str(exc).splitlines()[1:]:
                print("      " + line)
        except OSError as exc:
            failed += 1
            print("ERROR " + str(path) + " —— " + str(exc))
    print("\n共 %d 个文件，%d 个未通过。" % (len(files), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
