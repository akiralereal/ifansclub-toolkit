"""Convert shared module entries to Surge modules and Loon plugins."""
from __future__ import annotations

from pathlib import Path

from quantumultx import resources as qx_resources
from routing import resources as routing_resources
from modulelib import ROOT, ModuleData, ModuleError, Profile, parse_script, render


# Surge's URL Rewrite reject does not synthesize a successful HTTP response.
MAP_LOCAL = {
    "reject-200": 'data-type=text data=""',
    "reject-dict": 'data-type=text data="{}" header="Content-Type:application/json"',
    "reject-array": 'data-type=text data="[]" header="Content-Type:application/json"',
    "reject-img": "data-type=tiny-gif",
}


def _rewrite(line: str, loon: bool) -> tuple[str, str]:
    fields = line.split()
    pattern, action = fields[0], fields[-1].lower()
    if len(fields) == 3 and action in {"302", "307"}:
        if loon:
            return "Rewrite", f"{pattern} {action} {fields[1]}"
        return "URL Rewrite", line
    if len(fields) != 2 and not (len(fields) == 3 and fields[1] in {"_", "-"}):
        raise ModuleError(f"cannot translate rewrite: {line}")
    if action != "reject" and action not in MAP_LOCAL:
        raise ModuleError(f"unsupported rewrite action: {line}")
    if loon:
        return "Rewrite", f"{pattern} {action}"
    if action == "reject":
        return "URL Rewrite", f"{pattern} _ reject"
    return "Map Local", f"{pattern} {MAP_LOCAL[action]} status-code=200"


def _script(line: str, loon: bool) -> str:
    name, fields = parse_script(line)
    required = {"type", "pattern", "script-path"}
    allowed = required | {"requires-body", "binary-body-mode", "max-size", "argument"}
    if not required <= fields.keys() <= allowed:
        raise ModuleError(f"missing or unsupported script option for {name}")
    kind = fields.pop("type")
    pattern = fields.pop("pattern")
    if kind not in {"http-request", "http-response"}:
        raise ModuleError(f"unsupported script type: {kind}")
    for key in ("requires-body", "binary-body-mode"):
        if key in fields:
            value = fields[key].lower()
            if value not in {"1", "0", "true", "false"}:
                raise ModuleError(f"invalid {key} for {name}")
            fields[key] = "true" if value in {"1", "true"} else "false"

    # The shared sources use 0 and -1 for uncapped response bodies.
    # Loon's legacy script format has no per-script max-size field.
    size = fields.pop("max-size", None)
    if size is not None:
        if size not in {"0", "-1"}:
            raise ModuleError(f"unsupported body limit for {name}: {size}")
        if not loon:
            fields["max-size"] = "-1"
    if "argument" in fields:
        argument = fields["argument"].removeprefix('"').removesuffix('"')
        fields["argument"] = f'"{argument}"'
    if loon:
        prefix = f"{kind} {pattern} script-path={fields.pop('script-path')},tag={name}"
    else:
        prefix = f"{name} = type={kind},pattern={pattern}"
    return ",".join([prefix, *(f"{k}={v}" for k, v in fields.items())])


def _render(profile: Profile, data: ModuleData, *, loon: bool) -> str:
    if profile.mitm_h2:
        raise ModuleError(f"cannot translate explicit mitm_h2: {profile.path}")
    lines = [
        f"#!name={profile.name} (Beta)",
        f"#!desc=更新时间：{profile.updated} | {profile.description}",
    ]
    sections: dict[str, list[str]] = {}
    for rule in data.rules:
        # Keep scoped UDP rules intact. Loon accepts plain DOMAIN rules.
        sections.setdefault("Rule", []).append(
            rule.removesuffix(",extended-matching") if loon else rule
        )
    for header in data.header_rewrites:
        parts = header.split()
        if len(parts) != 4 or parts[0] != "http-request" or parts[2] != "header-del":
            raise ModuleError(f"unsupported header rewrite: {header}")
        if loon:
            sections.setdefault("Rewrite", []).append(" ".join(parts[1:]))
        else:
            sections.setdefault("Header Rewrite", []).append(header)
    for rewrite in data.rewrites:
        section, entry = _rewrite(rewrite, loon)
        sections.setdefault(section, []).append(entry)
    if data.scripts:
        sections["Script"] = [_script(line, loon) for line in data.scripts]
    if data.hostnames:
        prefix = "" if loon else "%APPEND% "
        sections["MitM" if loon else "MITM"] = [
            f"hostname = {prefix}{','.join(data.hostnames)}"
        ]
    for title, entries in sections.items():
        lines.extend(("", f"[{title}]", *entries))
    return "\n".join(lines) + "\n"


def artifacts(profile: Profile, data: ModuleData) -> dict[Path, str]:
    outputs = {profile.output: render(profile, data)}
    # Retain existing Shadowrocket retirement notices without publishing empty plugins.
    if not any((data.rules, data.rewrites, data.header_rewrites, data.scripts, data.hostnames)):
        return outputs
    stem = profile.output.stem
    outputs[ROOT / "dist/surge" / f"{stem}.sgmodule"] = _render(profile, data, loon=False)
    outputs[ROOT / "dist/loon" / f"{stem}.plugin"] = _render(profile, data, loon=True)
    outputs.update(qx_resources(profile, data))
    outputs.update(routing_resources(profile, data))
    return outputs
