from __future__ import annotations

import re
import sys
import unittest
from collections import Counter
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from modulelib import ModuleError, all_profiles, collect, parse_script, render
from targets import artifacts


def sections(content):
    result = {}
    title = None
    for line in content.splitlines():
        if line.startswith("["):
            title = line[1:-1]
            if title in result:
                raise AssertionError(f"duplicate section: {line}")
            result[title] = []
        elif line and not line.startswith("#"):
            result[title].append(line)
    return result


class TargetTests(unittest.TestCase):
    def setUp(self):
        self.profiles = {p.path.stem: p for p in all_profiles()}

    def test_legacy_renderer_and_distribution_inventory(self):
        expected = set()
        for profile in self.profiles.values():
            outputs = artifacts(profile, collect(profile))
            self.assertEqual(outputs[profile.output], render(profile))
            existing = [p for p in outputs if p.suffix in {".module", ".sgmodule", ".plugin"}]
            self.assertEqual(len(existing), 1 if profile.path.stem == "weibo" else 3)
            for path, content in outputs.items():
                expected.add(path)
                self.assertEqual(path.read_bytes(), content.encode())
                if path != profile.output and path.suffix != ".json":
                    self.assertIn("(Beta)", content.splitlines()[0])
        for folder in ("shadowrocket", "loon", "surge", "quantumultx", "mihomo", "singbox", "adguardhome"):
            found = {p for p in (ROOT / "dist" / folder).iterdir()
                     if p.is_file() and not p.name.startswith(".")}
            self.assertEqual(found, {p for p in expected if p.parent.name == folder})

    def test_preserve_rules_scope_and_script_inputs(self):
        for profile in self.profiles.values():
            data = collect(profile)
            for path, content in artifacts(profile, data).items():
                if path.suffix not in {".plugin", ".sgmodule"}:
                    continue
                with self.subTest(path=path):
                    parts = sections(content)
                    loon = path.suffix == ".plugin"
                    rules = [r.removesuffix(",extended-matching") if loon else r
                             for r in data.rules]
                    self.assertEqual(parts.get("Rule", []), rules)
                    prefix = "" if loon else "%APPEND% "
                    hosts = ["hostname = " + prefix + ",".join(data.hostnames)] if data.hostnames else []
                    self.assertEqual(parts.get("MitM" if loon else "MITM", []), hosts)
                    scripts = parts.get("Script", [])
                    self.assertEqual(len(scripts), len(data.scripts))
                    for source, actual in zip(data.scripts, scripts):
                        name, original = parse_script(source)
                        if loon:
                            kind, pattern, options = actual.split()
                            fields = dict(pair.split("=", 1) for pair in options.split(","))
                            self.assertEqual(fields.pop("tag"), name)
                            fields.update(type=kind, pattern=pattern)
                            self.assertNotIn("max-size", fields)
                        else:
                            actual_name, fields = parse_script(actual)
                            self.assertEqual(actual_name, name)
                            if "max-size" in original:
                                self.assertEqual(fields["max-size"], "-1")
                        for key in ("type", "pattern", "script-path"):
                            self.assertEqual(fields[key], original[key])
                        for key in ("requires-body", "binary-body-mode"):
                            self.assertEqual(fields.get(key, "false"), "true" if original.get(key) == "1" else "false")
                        self.assertEqual(fields.get("argument", "").strip('"'), original.get("argument", "").strip('"'))

    def test_rewrite_actions_and_captures(self):
        for profile in self.profiles.values():
            data = collect(profile)
            if not data.rewrites and not data.header_rewrites:
                continue
            outputs = artifacts(profile, data)
            surge = sections(outputs[ROOT / "dist/surge" / (profile.path.stem + ".sgmodule")])
            loon = sections(outputs[ROOT / "dist/loon" / (profile.path.stem + ".plugin")])
            self.assertEqual(surge.get("Header Rewrite", []), list(data.header_rewrites))
            loon_lines = [h.split(" ", 1)[1] for h in data.header_rewrites]
            surge_lines = []
            mapped = {}
            for source in data.rewrites:
                fields = source.split()
                pattern, action = fields[0], fields[-1]
                re.compile(pattern)
                if action in ("302", "307"):
                    surge_lines.append(source)
                    loon_lines.append(f"{pattern} {action} {fields[1]}")
                else:
                    loon_lines.append(f"{pattern} {action}")
                    if action == "reject":
                        surge_lines.append(pattern + " _ reject")
                    else:
                        mapped[pattern] = action
            self.assertEqual(loon["Rewrite"], loon_lines)
            self.assertEqual(surge.get("URL Rewrite", []), surge_lines)
            rows = surge.get("Map Local", [])
            self.assertEqual(Counter(row.split()[0] for row in rows), Counter(mapped.keys()))
            for row in rows:
                pattern, options = row.split(" ", 1)
                self.assertIn("status-code=200", options)
                signature = {"reject-200": 'data=""', "reject-dict": 'data="{}"',
                             "reject-array": 'data="[]"', "reject-img": "data-type=tiny-gif"}
                self.assertIn(signature[mapped[pattern]], options)

    def test_unknown_features_fail_closed(self):
        profile = self.profiles["adblock"]
        data = collect(profile)
        for change in (dict(rewrites=("^https://test.example/ unknown",)),
                       dict(scripts=(data.scripts[0] + ",unknown=value",)),
                       dict(scripts=(data.scripts[0] + ",requires-body=0",))):
            with self.subTest(change=change), self.assertRaises(ModuleError):
                artifacts(profile, replace(data, **change))
