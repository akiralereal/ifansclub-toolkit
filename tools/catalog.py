"""Render both public subscription directories from the current build, never stale dist files."""
from __future__ import annotations

import json
import re
from pathlib import Path
from textwrap import dedent
from urllib.parse import quote

from modulelib import PUBLIC_BASE, ROOT, ModuleData, ModuleError, Profile
from routing import parse_route

# Karing accepts sing-box source rule sets directly. Keep one URL per artifact.
SHARED_TARGETS = {"karing": "singbox"}
ROUTING = {"mihomo", "singbox", "adguardhome", *SHARED_TARGETS}
OPTIONS = {
    "title", "icon", "tag", "order", "only", "experimental",
    "routing_title", "routing_note", "routing_order", "dns_title", "dns_note",
}
LABELS = {".module": "模块", ".sgmodule": "模块", ".plugin": "插件",
          ".yaml": "规则集 · YAML", ".json": "规则集 · JSON", ".txt": "DNS 黑名单 · TXT",
          ".list": "分流", ".conf": "重写"}


def validate_options(profile: Profile, clients: dict) -> None:
    opts = profile.catalog
    if not isinstance(opts, dict) or opts.keys() - OPTIONS:
        raise ModuleError(f"{profile.path}: invalid catalog options")
    for key, value in opts.items():
        if key == "only":
            valid = isinstance(value, list) and all(isinstance(v, str) and v in clients for v in value)
        elif key == "experimental":
            valid = type(value) is bool
        elif key.endswith("order"):
            valid = type(value) is int
        else:
            valid = isinstance(value, str) and bool(value.strip()) and not re.search(r"[\r\n]", value)
        if not valid:
            raise ModuleError(f"{profile.path}: invalid catalog.{key}")
    if "tag" in opts and not re.fullmatch(r"[\w .-]+", opts["tag"]):
        raise ModuleError(f"{profile.path}: invalid Quantumult X tag")


def describe(profile: Profile, data: ModuleData, app: str) -> tuple[str, str, int]:
    opts = profile.catalog
    title = opts.get("title", profile.name.removeprefix("iFansClub - "))
    order = opts.get("order", 100)
    if app not in ROUTING:
        return title, profile.description, order

    # Routing and DNS clients do not get rewrites, scripts or HTTPS features.
    dns = app == "adguardhome"
    udp = sum(parse_route(rule).udp for rule in data.rules)
    exact = len(data.rules) - udp
    parts = []
    if exact:
        parts.append(f"{exact} 个精确域名")
    if udp and not dns:
        parts.append(f"{udp} 条仅匹配 UDP")
    title = opts.get("routing_title", title)
    note = opts.get("routing_note", "")
    if dns:
        title = opts.get("dns_title", title)
        note = opts.get("dns_note", note)
    if note:
        parts.append(note)
    return title, "，".join(parts), opts.get("routing_order", order)


def shortcuts(app: str, client: dict, stem: str, files: list[dict], tag: str) -> tuple[str, str]:
    url = quote(files[0]["url"], safe="")
    if app in {"shadowrocket", "surge"}:
        return client["scheme"] + url, f"{PUBLIC_BASE}?app={app}&module={stem}"
    if app == "loon":
        link = "https://www.nsloon.com/openloon/import?plugin=" + url
    elif app == "quantumultx":
        resources = {}
        for file in files:
            kind = "filter" if file["url"].endswith(".list") else "rewrite"
            resources[kind + "_remote"] = [
                f"{file['url']}, tag=iFansClub {tag} {kind.title()}, enabled=true"
            ]
        payload = json.dumps(resources, ensure_ascii=False, separators=(",", ":"))
        link = "https://quantumult.app/x/open-app/add-resource?remote-resource=" + quote(payload, safe="")
    else:
        return "", ""
    return link, link


def catalog(builds: list) -> dict:
    clients = json.loads((ROOT / "tools/clients.json").read_text(encoding="utf-8"))
    for client in clients.values():
        client["items"] = []
    for profile, data, outputs in builds:
        validate_options(profile, clients)
        opts = profile.catalog
        if not any((data.rules, data.rewrites, data.scripts, data.header_rewrites)):
            continue
        for app in opts.get("only", clients):
            target = SHARED_TARGETS.get(app, app)
            paths = [path for path in outputs if path.parent == ROOT / "dist" / target]
            if not paths:
                continue
            paths.sort(key=lambda path: path.suffix == ".conf")
            client = clients[app]
            stem = paths[0].stem
            files = [{"url": PUBLIC_BASE + path.relative_to(ROOT).as_posix(),
                      "label": LABELS[path.suffix] if app == "quantumultx" else "链接"}
                     for path in paths]
            title, description, order = describe(profile, data, app)
            item = dict(id=stem, title=title, description=description, updated=profile.updated,
                        order=order, icon=opts.get("icon", "shield"),
                        experimental=opts.get("experimental", False), files=files)
            href, ref = shortcuts(app, client, stem, files, opts.get("tag", title if re.fullmatch(r"[A-Za-z0-9 ._-]+", title) else stem))
            if href:
                item.update(href=href, ref=ref)
            client["items"].append(item)
    for client in clients.values():
        client["items"].sort(key=lambda item: (item["order"], item["id"]))
    return clients


def escape(text: str) -> str:
    if not text or "\n" in text or "\r" in text:
        raise ModuleError("catalog text must be a non-empty single line")
    return re.sub(r"([\\|<>\[\]*_\x60])", r"\\\1", text)


def manual(item: dict, quick: bool = False) -> str:
    links = []
    for file in item["files"]:
        url = file["url"]
        ext = Path(url).suffix
        label = LABELS[ext]
        if ext in {".module", ".sgmodule", ".plugin"}:
            label += " · " + ext if quick else "链接"
        links.append(f"[{label}]({url})")
    return " ＋ ".join(links)


def navigation(clients: dict) -> str:
    rows = ["| 软件与使用说明 | 通用去广告 | 手动复制链接 |", "| --- | --- | --- |"]
    for app, client in clients.items():
        name = {"shadowrocket": "Shadowrocket（小火箭）", "mihomo": "Mihomo（Clash Meta）"}.get(app, client["name"])
        item = next((i for i in client["items"] if i["id"] == "adblock"), None)
        action, links = "—", "—"
        if item:
            action = f"[一键导入][{app}-adblock]" if "ref" in item else "手动添加"
            links = manual(item, quick=True)
            if len(item["files"]) > 1:
                links += "（分别添加）"
        rows.append(f"| [{name}](#{client['anchor']}) | {action} | {links} |")
    return "\n".join(rows)


def section(app: str, items: list) -> str:
    if not items:
        return "暂无可用订阅。"
    if app in ROUTING:
        label = LABELS[Path(items[0]["files"][0]["url"]).suffix]
        rows = [f"| {label} | 匹配范围 | 更新日期 |", "| --- | --- | --- |"]
    else:
        rows = ["| 功能 | 一键导入 | 手动复制链接 |", "| --- | --- | --- |"]
    for item in items:
        title, desc = escape(item["title"]), escape(item["description"])
        date = item["updated"]
        if app in ROUTING:
            url = item["files"][0]["url"]
            rows.append(f"| [{title}]({url}) | {desc} | {date} |")
        else:
            key = app + "-" + item["id"]
            rows.append(f"| **{title}** · {desc}<br>{date} | [导入][{key}] | {manual(item)} |")
    if app == "shadowrocket":
        fence = chr(96) * 3
        rows.extend(["", "<details>", "<summary>展开原始地址，使用代码框右上角的复制按钮</summary>"])
        for item in items:
            rows.extend(["", "**" + escape(item["title"]) + "**", "",
                         fence + "text", item["files"][0]["url"], fence])
        rows.extend(["", "</details>"])
    return "\n".join(rows)


def render_readme(text: str, clients: dict) -> str:
    page = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    start, end = "<!-- faq:start -->", "<!-- faq:end -->"
    if page.count(start) != 1 or page.count(end) != 1 or page.index(start) >= page.index(end):
        raise ModuleError("docs/index.html: invalid FAQ markers")
    faq = dedent(page.split(start)[1].split(end)[0]).strip()
    if not faq:
        raise ModuleError("docs/index.html: empty FAQ")
    blocks = {"navigation": navigation(clients), "faq": faq}
    refs = []
    for app, client in clients.items():
        blocks[app] = section(app, client["items"])
        refs.extend(f"[{app}-{item['id']}]: {item['ref']}" for item in client["items"] if "ref" in item)
    blocks["links"] = "\n".join(refs)
    for key, body in blocks.items():
        start, end = f"<!-- catalog:{key} -->", f"<!-- /catalog:{key} -->"
        if text.count(start) != 1 or text.count(end) != 1:
            raise ModuleError(f"README.md: missing or duplicate {key} markers")
        before, _, tail = text.partition(start)
        old, found, after = tail.partition(end)
        if not found or "<!-- catalog:" in old:
            raise ModuleError(f"README.md: invalid {key} markers")
        text = before + start + "\n\n" + body + "\n\n" + end + after
    return text


def public_files(builds: list) -> dict[Path, str]:
    clients = catalog(builds)
    readme = ROOT / "README.md"
    markdown = render_readme(readme.read_text(encoding="utf-8"), clients)
    for client in clients.values():
        for item in client["items"]:
            item.pop("ref", None)
            item.pop("order")
    js = "// Generated by tools/build.py from profiles and tools/clients.json.\n"
    js += "const clients = new Map(Object.entries(" + json.dumps(clients, ensure_ascii=False, indent=2) + "));\n"
    js += """for (const client of clients.values()) {
  client.ids = client.items.map(item => item.id);
}
function subscription(app, id) {
  return clients.get(app)?.items.find(item => item.id === id);
}
"""
    return {readme: markdown, ROOT / "docs/catalog.js": js}
