#!/usr/bin/env python3
"""Create Feishu Docx blocks from the structured content supplied by a PRD page."""

import base64
import json
import mimetypes
import os
import threading
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

API_BASE = "https://open.feishu.cn/open-apis"
MAX_IMAGE_BYTES = 12 * 1024 * 1024
SYNC_LOCK = threading.RLock()
_TOKEN_CACHE = {"value": "", "expires_at": 0}


class FeishuError(RuntimeError):
    def __init__(self, message, document_id=None):
        super().__init__(message)
        self.document_id = document_id


def _request(path, payload=None, token=None, method=None, headers=None, timeout=60, raw=False):
    request_headers = dict(headers or {})
    data = None
    if payload is not None:
        if isinstance(payload, bytes):
            data = payload
        else:
            data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            request_headers.setdefault("Content-Type", "application/json")
    if token:
        request_headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(
        API_BASE + path, data=data, headers=request_headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            result = json.loads(response.read())
    except urllib.error.HTTPError as error:
        try:
            detail = json.loads(error.read()).get("msg", "")
        except (ValueError, AttributeError):
            detail = ""
        raise FeishuError(f"飞书接口 {path.split('?', 1)[0]} HTTP {error.code}：{detail or error.reason}") from error
    except urllib.error.URLError as error:
        raise FeishuError(f"无法连接飞书：{error.reason}") from error
    if result.get("code") != 0:
        raise FeishuError(f"飞书接口 {path.split('?', 1)[0]} 返回 {result.get('code')}：{result.get('msg') or '请求失败'}")
    return result if raw else (result.get("data") or {})


def _credentials(project_dir):
    path = Path(os.environ.get("PM_FEISHU_CREDENTIALS") or
                (Path(project_dir) / ".handoff/feishu-credentials.json"))
    if not path.is_file():
        raise FeishuError("尚未配置飞书应用凭证")
    if os.name == "posix" and path.stat().st_mode & 0o077:
        raise FeishuError("飞书凭证权限过宽，请将文件权限设为 600")
    try:
        credentials = json.loads(path.read_text(encoding="utf-8"))
        app_id = credentials["app_id"]
        app_secret = credentials["app_secret"]
    except (OSError, ValueError, KeyError) as error:
        raise FeishuError("飞书凭证文件无效") from error
    if not isinstance(app_id, str) or not isinstance(app_secret, str) or not app_id or not app_secret:
        raise FeishuError("飞书凭证文件缺少 app_id 或 app_secret")
    return {"app_id": app_id, "app_secret": app_secret}


def _tenant_token(credentials):
    with SYNC_LOCK:
        if _TOKEN_CACHE["value"] and time.time() < _TOKEN_CACHE["expires_at"]:
            return _TOKEN_CACHE["value"]
        data = _request("/auth/v3/tenant_access_token/internal", credentials, timeout=30, raw=True)
        token = data.get("tenant_access_token")
        if not token:
            raise FeishuError("飞书未返回应用访问令牌")
        _TOKEN_CACHE.update(value=token, expires_at=time.time() + int(data.get("expire", 7200)) - 120)
        return token


def _text_run(content, bold=False):
    url = content.get("url") if isinstance(content, dict) else None
    text = content.get("text", "") if isinstance(content, dict) else content
    run = {"content": str(text or "")[:4000]}
    style = {}
    if bold:
        style["bold"] = True
    if isinstance(url, str) and url.startswith(("https://", "http://")):
        style["link"] = {"url": url}
    if style:
        run["text_element_style"] = style
    return {"text_run": run}


def _text_block(content, block_type=2, bold=False):
    text = content.get("text", "") if isinstance(content, dict) else content
    text = str(text or "")
    chunks = [text[i:i + 4000] for i in range(0, len(text), 4000)] or [""]
    fields = {2: "text", 3: "heading1", 4: "heading2", 5: "heading3", 6: "heading4",
              7: "heading5", 8: "heading6", 9: "heading7", 10: "heading8", 11: "heading9",
              12: "bullet", 13: "ordered", 15: "quote"}
    return {
        "block_type": block_type,
        fields.get(block_type, "text"): {"elements": [_text_run(chunk, bold) for chunk in chunks]},
    }


def _decode_image(image):
    data_url = (image or {}).get("dataUrl", "")
    if not isinstance(data_url, str) or not data_url.startswith("data:image/"):
        raise FeishuError("原型图片尚未准备好，请重新同步")
    header, encoded = data_url.split(",", 1)
    mime = header[5:].split(";", 1)[0].lower()
    if mime not in {"image/png", "image/jpeg", "image/gif", "image/webp"}:
        raise FeishuError(f"飞书不支持该图片格式：{mime}")
    try:
        raw = base64.b64decode(encoded, validate=True)
    except ValueError as error:
        raise FeishuError("原型图片数据无效") from error
    if not raw or len(raw) > MAX_IMAGE_BYTES:
        raise FeishuError("原型图片为空或超过 12 MB")
    return raw, mime


def _upload_image(raw, mime, filename, image_id, token):
    extension = mimetypes.guess_extension(mime) or ".png"
    filename = Path(filename or "prototype").stem[:80] + extension
    boundary = "----FeishuBoundary" + uuid.uuid4().hex
    parts = []

    def field(name, value):
        parts.append((f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n'
                      f'{value}\r\n').encode("utf-8"))

    field("file_name", filename)
    field("parent_type", "docx_image")
    field("parent_node", image_id)
    field("size", str(len(raw)))
    parts.append((f'--{boundary}\r\nContent-Disposition: form-data; name="file"; '
                  f'filename="{filename}"\r\nContent-Type: {mime}\r\n\r\n').encode("utf-8"))
    parts.extend([raw, b"\r\n", f"--{boundary}--\r\n".encode("ascii")])
    data = _request("/drive/v1/medias/upload_all", b"".join(parts), token,
                    headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
                    timeout=120)
    file_token = data.get("file_token")
    if not file_token:
        raise FeishuError("飞书未返回图片令牌")
    return file_token


def _create_image(document_id, parent_id, token, image, index=None):
    payload = {"children": [{"block_type": 27, "image": {}}], "index": -1 if index is None else index}
    data = _request(f"/docx/v1/documents/{document_id}/blocks/{parent_id}/children"
                    "?document_revision_id=-1", payload, token)
    children = data.get("children") or []
    if not children:
        raise FeishuError("飞书未创建图片块")
    image_id = children[0]["block_id"]
    raw, mime = _decode_image(image)
    file_token = _upload_image(raw, mime, image.get("name"), image_id, token)
    _request(f"/docx/v1/documents/{document_id}/blocks/{image_id}?document_revision_id=-1",
             {"replace_image": {"token": file_token}}, token, method="PATCH")
    return image_id, file_token


def _table_rows(table):
    rows = table.get("rows") or []
    headers = table.get("headers") or []
    if not rows:
        raise FeishuError("表格缺少数据行")
    has_header = bool(table.get("hasHeader", any(headers)))
    if has_header:
        if not headers:
            raise FeishuError("表格声明有表头但表头为空")
        data_rows = rows[1:] if rows[0] == headers else rows
        return has_header, [headers] + data_rows
    return False, rows


def _table_descendants(table, prefix):
    has_header, all_rows = _table_rows(table)
    headers = table.get("headers") or []
    width = max(len(headers), max(len(row) for row in all_rows))
    if width < 1 or width > 20:
        raise FeishuError(f"表格列数不受支持：{width}")
    descendants = []
    text_descendants = []
    cell_ids = []
    for row_index in range(len(all_rows)):
        for column_index in range(width):
            cell_id = f"{prefix}-c{row_index + 1}-{column_index + 1}"
            text_id = cell_id + "-t"
            cell_ids.append(cell_id)
            descendants.append({
                "block_id": cell_id, "block_type": 32, "table_cell": {}, "children": [text_id]
            })
            row = all_rows[row_index]
            content = row[column_index] if column_index < len(row) else ""
            text_descendants.append(_text_block(content, bold=has_header and row_index == 0) |
                                    {"block_id": text_id, "children": []})
    column_widths = [600 // width] * width
    column_widths[-1] += 600 - sum(column_widths)
    table_block = {
        "block_id": prefix + "-table",
        "block_type": 31,
        "table": {"property": {"row_size": len(all_rows), "column_size": width,
                               "column_width": column_widths}},
        "children": cell_ids,
    }
    return [table_block] + descendants + text_descendants


def _set_link(document_id, block_id, token, content):
    _request(f"/docx/v1/documents/{document_id}/blocks/{block_id}?document_revision_id=-1",
             {"update_text_elements": {"elements": [_text_run(content)]}}, token, method="PATCH")


def _create_table(document_id, parent_id, token, table, prefix):
    descendants = _table_descendants(table, prefix)
    table_block = descendants[0]
    try:
        data = _request(f"/docx/v1/documents/{document_id}/blocks/{parent_id}/descendant"
                        "?document_revision_id=-1",
                        {"children_id": [table_block["block_id"]], "descendants": descendants}, token)
    except FeishuError as error:
        raise FeishuError(f"表格 {prefix} 创建失败：{error}") from error
    relations = {item["temporary_block_id"]: item["block_id"]
                 for item in data.get("block_id_relations", [])}
    table_id = relations[table_block["block_id"]]
    _, rows = _table_rows(table)
    width = table_block["table"]["property"]["column_size"]
    links = []
    remote_cells = _request(f"/docx/v1/documents/{document_id}/blocks/{table_id}"
                            "?document_revision_id=-1", token=token)["block"]["table"]["cells"]
    for index, cell_id in enumerate(remote_cells):
        row = rows[index // width]
        content = row[index % width] if index % width < len(row) else ""
        if isinstance(content, dict) and content.get("url"):
            text_id = _request(f"/docx/v1/documents/{document_id}/blocks/{cell_id}"
                               "?document_revision_id=-1", token=token)["block"]["children"][0]
            _set_link(document_id, text_id, token, content)
            links.append({"block_id": text_id, **content})
    return table_id, links


def _create_grid(document_id, parent_id, token, grid, prefix):
    desc = [
        {"block_id": prefix + "-g", "block_type": 24, "grid": {"column_size": 2},
         "children": [prefix + "-left", prefix + "-right"]},
        {"block_id": prefix + "-left", "block_type": 25,
         "grid_column": {"width_ratio": 33}, "children": [prefix + "-lt"]},
        {"block_id": prefix + "-right", "block_type": 25,
         "grid_column": {"width_ratio": 67}, "children": [prefix + "-rt"]},
        _text_block("界面原型", block_type=2, bold=True) |
        {"block_id": prefix + "-lt", "children": []},
        _text_block("页面元素", block_type=2, bold=True) |
        {"block_id": prefix + "-rt", "children": []},
    ]
    data = _request(f"/docx/v1/documents/{document_id}/blocks/{parent_id}/descendant"
                    "?document_revision_id=-1",
                    {"children_id": [prefix + "-g"], "descendants": desc}, token)
    relations = {item["temporary_block_id"]: item["block_id"]
                 for item in data.get("block_id_relations", [])}
    left_id = relations[prefix + "-left"]
    right_id = relations[prefix + "-right"]
    image_id, file_token = _create_image(document_id, left_id, token, grid.get("image"), index=1)
    table_id, table_links = _create_table(document_id, right_id, token, grid["table"], prefix + "-elements")
    return {"grid": relations[prefix + "-g"], "left": left_id, "right": right_id,
            "image": image_id, "image_file_token": file_token, "table": table_id,
            "links": table_links}


def _create_text(document_id, parent_id, token, content, block_type=2, bold=False):
    data = _request(f"/docx/v1/documents/{document_id}/blocks/{parent_id}/children"
                    "?document_revision_id=-1",
                    {"children": [_text_block(content, block_type, bold)], "index": -1}, token)
    return data["children"][0]["block_id"]


def sync_document(project_dir, model, make_public=False):
    if not isinstance(model, dict) or not isinstance(model.get("title"), str) or not model["title"].strip():
        raise FeishuError("PRD 标题为空")
    blocks = model.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        raise FeishuError("PRD 正文为空")
    credentials = _credentials(project_dir)
    token = _tenant_token(credentials)
    data = _request("/docx/v1/documents", {"title": model["title"].strip()[:200]}, token)
    document_id = data.get("document", {}).get("document_id")
    if not document_id:
        raise FeishuError("飞书未创建文档")
    result = {"document_id": document_id, "url": f"https://feishu.cn/docx/{document_id}",
              "title": model["title"], "blocks": len(blocks), "grids": 0, "images": 0,
              "access": "tenant"}
    state_path = Path(project_dir) / ".handoff" / f"feishu-sync-{document_id}.json"
    state_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    try:
        if model.get("subtitle"):
            _create_text(document_id, document_id, token, model["subtitle"])
        for index, node in enumerate(blocks):
            kind = node.get("type")
            if kind in {"heading", "paragraph", "list", "quote"}:
                block_type = {"heading": min(11, max(3, int(node.get("level", 2)) + 1)),
                              "paragraph": 2, "list": 13 if node.get("ordered") else 12,
                              "quote": 15}[kind]
                if kind == "list":
                    for item in node.get("items") or []:
                        _create_text(document_id, document_id, token, item, block_type)
                else:
                    _create_text(document_id, document_id, token, node.get("text", ""), block_type,
                                 bold=node.get("bold", False))
            elif kind == "table":
                table_id, links = _create_table(document_id, document_id, token, node, f"block-{index}")
                result.setdefault("link_blocks", []).extend(links)
            elif kind == "grid":
                grid_result = _create_grid(document_id, document_id, token, node, f"grid-{index}")
                result["grids"] += 1
                result["images"] += 1
                result.setdefault("link_blocks", []).extend(grid_result.pop("links", []))
                result.setdefault("grid_relations", []).append(grid_result)
            elif kind == "image":
                image_id, _ = _create_image(document_id, document_id, token, node)
                result["images"] += 1
                result.setdefault("image_blocks", []).append(image_id)
            elif kind == "divider":
                _request(f"/docx/v1/documents/{document_id}/blocks/{document_id}/children"
                         "?document_revision_id=-1", {"children": [{"block_type": 22, "divider": {}}]}, token)
            else:
                raise FeishuError(f"不支持的 PRD 内容块：{kind}")

        if make_public:
            _request(f"/drive/v2/permissions/{document_id}/public?type=docx", {
                "external_access_entity": "open", "security_entity": "anyone_can_view",
                "link_share_entity": "anyone_readable",
            }, token, method="PATCH")
            result["access"] = "anyone_readable"
    except Exception as error:
        if not isinstance(error, FeishuError):
            error = FeishuError(f"同步失败：{error}")
        error.document_id = document_id
        result["status"] = "partial"
        result["error"] = str(error)
        state_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        raise
    result["status"] = "synced"
    result["synced_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    state_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result
