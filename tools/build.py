#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

from modulelib import ROOT, ModuleError, Profile, all_profiles, collect, render
from targets import artifacts
from catalog import public_files


def update_profile_dates(
    profiles: list[Profile], requested: list[str], today: str
) -> list[Path]:
    try:
        parsed_today = date.fromisoformat(today)
    except ValueError as error:
        raise ModuleError("update date must use YYYY-MM-DD") from error
    if parsed_today.isoformat() != today:
        raise ModuleError("update date must use YYYY-MM-DD")

    by_name = {profile.path.stem: profile for profile in profiles}
    unknown = set(requested).difference({*by_name, "all"})
    if unknown:
        raise ModuleError(
            "unknown profile for --update-date: " + ", ".join(sorted(unknown))
        )

    selected = set(by_name) if "all" in requested else set(requested)
    changed: list[Path] = []
    for name in sorted(selected):
        path = by_name[name].path
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("updated") == today:
            continue
        payload["updated"] = today
        with path.open("w", encoding="utf-8", newline="\n") as output_file:
            output_file.write(
                json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
            )
        changed.append(path)
    return changed


def generate(profiles: list[Profile]) -> dict[Path, str]:
    outputs = {}
    builds = []
    for profile in profiles:
        if (profile.output.parent != ROOT / "dist/shadowrocket"
                or not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", profile.output.stem)
                or profile.output.name != profile.path.stem + ".module"):
            raise ModuleError(f"{profile.path}: expected dist/shadowrocket/<profile>.module")
        data = collect(profile)
        generated = artifacts(profile, data)
        overlap = outputs.keys() & generated.keys()
        if overlap:
            raise ModuleError(f"duplicate subscription output: {sorted(overlap)}")
        outputs.update(generated)
        builds.append((profile, data, generated))
    outputs.update(public_files(builds))
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description="Build modules, plugins and routing rule sets")
    parser.add_argument(
        "--check",
        action="store_true",
        help="check generated subscriptions, README and Pages catalog",
    )
    parser.add_argument(
        "--update-date",
        action="append",
        metavar="PROFILE",
        help="stamp a profile name or all with today's local date; repeatable",
    )
    parser.add_argument(
        "--update-changed", action="store_true",
        help="stamp only profiles whose generated module changed since the last build",
    )
    args = parser.parse_args()
    if args.update_changed:
        if args.check or args.update_date:
            parser.error("--update-changed cannot be combined with --check or --update-date")
    if args.check and args.update_date:
        parser.error("--check cannot be combined with --update-date")

    try:
        profiles = all_profiles()
        if not profiles:
            raise ModuleError("no profiles found")

        if args.update_changed:
            args.update_date = [
                profile.path.stem for profile in profiles
                if not profile.output.is_file()
                or profile.output.read_bytes() != render(profile).encode("utf-8")
            ]

        if args.update_date:
            changed = update_profile_dates(
                profiles,
                args.update_date,
                date.today().isoformat(),
            )
            for path in changed:
                print(f"dated {path}")
            profiles = all_profiles()

        stale: list[str] = []
        for path, content in generate(profiles).items():
            encoded = content.encode("utf-8")
            if path.is_file() and path.read_bytes() == encoded:
                continue
            if args.check:
                stale.append(str(path.relative_to(ROOT)))
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(encoded)
            print(f"built {path}")

        if stale:
            print("stale generated files:", file=sys.stderr)
            for path in stale:
                print(f"  {path}", file=sys.stderr)
            return 1
    except (ModuleError, OSError, ValueError) as error:
        print(f"build failed: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
