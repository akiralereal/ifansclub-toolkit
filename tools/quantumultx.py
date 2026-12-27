"""Render separate Quantumult X filter and rewrite resources."""
from __future__ import annotations

import re
from pathlib import Path

from modulelib import ROOT, ModuleData, ModuleError, Profile, parse_script
from qx_runtime import WRAPPED

DIR = ROOT / "dist/quantumultx"
REPOSITORY = "akiralereal/ifansclub-toolkit"
RUNTIME_COMMIT = "094692e9a01ffd323ffc891914519c40ed24c18a"

# QX rewrite URLs do not set $argument. Only omit known script defaults.
DEFAULT_ARGUMENTS = {"tieba-proto.js": "per_filter_video_thread=0", "youtube-response.js": "{}"}
SCOPED_UDP = re.compile(
    r"AND,\(\((?:DOMAIN|DOMAIN-SUFFIX),([a-z0-9.-]+)\),\(PROTOCOL,UDP\)\),REJECT"
)


def _script(line: str) -> str:
    _, fields = parse_script(line)
    url = fields["script-path"]
    filename = url.rsplit("/", 1)[-1]
    if "argument" in fields and fields["argument"].strip('"') != DEFAULT_ARGUMENTS.get(filename):
        raise ModuleError(f"unsupported Quantumult X argument for {filename}")
    if filename in WRAPPED:
        url = (f"https://raw.githubusercontent.com/{REPOSITORY}/{RUNTIME_COMMIT}/"
               f"dist/quantumultx/runtime/{filename}")
    direction = fields["type"].removeprefix("http-")
    mode = "body" if fields.get("requires-body", "0").lower() in {"true", "1"} else "header"
    return f"{fields['pattern']} url script-{direction}-{mode} {url}"


def _delete_header(line: str) -> str:
    # QX operates on the entire CRLF-separated header block. Preserve the
    # preceding newline and leave similarly named fields and values untouched.
    _, pattern, _, name = line.split()
    field = re.escape(name)
    return rf"{pattern} url request-header (?i)(\r\n){field}:[^\r\n]*(?:\r\n|$) request-header $1"


def resources(profile: Profile, data: ModuleData) -> dict[Path, str]:
    outputs = {}
    stem = profile.output.stem
    title = f"# {profile.name} (Beta) · Quantumult X"
    filters, rewrites, skipped = [], [], []
    for line in data.rules:
        udp = SCOPED_UDP.fullmatch(line)
        if udp:
            # Never turn a scoped UDP restriction into a whole-host rejection.
            skipped.append(udp[1])
            continue
        match = re.fullmatch(r"DOMAIN,([a-z0-9.-]+),REJECT,extended-matching", line)
        if not match:
            raise ModuleError(f"unsupported Quantumult X rule: {line}")
        filters.append(f"host, {match[1]}, reject")
    notes = [f"# {profile.updated} | {profile.description}"]
    if skipped:
        notes.append("# 未转换仅限 UDP 的规则：" + ", ".join(skipped))
    if filters:
        lines = [f"{title} · 分流", *notes, "", *filters]
        outputs[DIR / f"{stem}.list"] = "\n".join(lines) + "\n"

    rewrites.extend(_delete_header(line) for line in data.header_rewrites)
    for line in data.rewrites:
        fields = line.split()
        pattern, action = fields[0], fields[-1].lower()
        if action in {"302", "307"}:
            rewrites.append(f"{pattern} url {action} {fields[1]}")
        elif action in {"reject", "reject-img", "reject-dict", "reject-array", "reject-200"}:
            rewrites.append(f"{pattern} url {action}")
        else:
            raise ModuleError(f"unsupported Quantumult X rewrite: {line}")
    rewrites.extend(_script(line) for line in data.scripts)
    if rewrites:
        lines = [f"{title} · 重写", *notes, ""]
        if data.hostnames:
            lines.extend(["hostname = " + ", ".join(data.hostnames), ""])
        outputs[DIR / f"{stem}.conf"] = "\n".join([*lines, *rewrites]) + "\n"
    if skipped and not outputs:
        raise ModuleError(f"no supported Quantumult X entries for {stem}")
    return outputs
