"""Domain and transport matchers shared by the routing-only targets."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from modulelib import ROOT, ModuleData, ModuleError, Profile


_DOMAIN = r"(?:[a-z0-9-]+\.)+[a-z0-9-]+"
_EXACT = re.compile(rf"DOMAIN,({_DOMAIN}),REJECT,extended-matching")
_UDP = re.compile(
    rf"AND,\(\((DOMAIN|DOMAIN-SUFFIX),({_DOMAIN})\),"
    r"\(PROTOCOL,UDP\)\),(REJECT|REJECT-NO-DROP)"
)


@dataclass(frozen=True)
class Route:
    domain: str
    suffix: bool = False
    udp: bool = False
    action: str = "REJECT"


def parse_route(line: str) -> Route:
    match = _EXACT.fullmatch(line)
    if match:
        return Route(match[1])
    match = _UDP.fullmatch(line)
    if match:
        return Route(match[2], suffix=match[1] == "DOMAIN-SUFFIX", udp=True, action=match[3])
    raise ModuleError(f"unsupported or unscoped Rule entry: {line}")


def _mihomo(stem: str, routes: list[Route]) -> str:
    lines = [f"# iFansClub Toolkit · {stem} (Beta) · classical", "payload:"]
    for route in routes:
        kind = "DOMAIN-SUFFIX" if route.suffix else "DOMAIN"
        matcher = f"{kind},{route.domain}"
        if route.udp:
            matcher = f"AND,(({matcher}),(NETWORK,UDP))"
        lines.append(f"  - {matcher}")
    return "\n".join(lines) + "\n"


def _singbox(routes: list[Route]) -> str:
    # Each headless rule is an alternative. A network constraint must only
    # qualify its own domains, never the unconditional rejects in another group.
    groups: dict[tuple[bool, bool], list[str]] = {}
    for route in routes:
        groups.setdefault((route.suffix, route.udp), []).append(route.domain)
    rules = []
    for (suffix, udp), domains in groups.items():
        rule = {"domain_suffix" if suffix else "domain": domains}
        if udp:
            rule["network"] = ["udp"]
        rules.append(rule)
    # Keep a strict JSON source file. The Beta label belongs in the client tag.
    return json.dumps({"version": 3, "rules": rules}, indent=2) + "\n"


def resources(profile: Profile, data: ModuleData) -> dict[Path, str]:
    # Never infer domain blocks from URL paths, MITM scopes or scripts.
    routes = [parse_route(line) for line in data.rules]
    if not routes:
        return {}
    if any(route.action != "REJECT" for route in routes):
        raise ModuleError(f"{profile.path}: unsupported rule-set action")
    stem = profile.output.stem
    if all(route.udp for route in routes):
        stem += "-udp"
    outputs = {
        ROOT / "dist/mihomo" / f"{stem}.yaml": _mihomo(stem, routes),
        ROOT / "dist/singbox" / f"{stem}.json": _singbox(routes),
    }
    # DNS has no access to the destination transport. Bare domain names
    # preserve exact matches, whereas ||example.org^ would include children.
    domains = [route.domain for route in routes if not route.udp and not route.suffix]
    if domains:
        lines = [
            f"! Title: iFansClub Toolkit · {stem} (Beta)",
            f"! Version: {profile.updated}",
            "! AdGuard Home · 精确域名",
            "",
            *domains,
        ]
        outputs[ROOT / "dist/adguardhome" / f"{stem}.txt"] = "\n".join(lines) + "\n"
    return outputs
