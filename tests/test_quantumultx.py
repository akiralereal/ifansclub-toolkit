from __future__ import annotations

import re
import sys
import unittest
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from modulelib import ModuleError, all_profiles, collect, parse_script, read_entries
from quantumultx import DIR, RUNTIME_COMMIT, resources
from qx_runtime import WRAPPED, runtime


class QuantumultXTests(unittest.TestCase):
    def setUp(self):
        self.profiles = {p.path.stem: p for p in all_profiles()}

    def test_inventory_and_public_links(self):
        original = {
            "adblock.list", "adblock.conf", "youtube.conf", "spotify.conf",
            "hongguo-loading-experimental.list", "hongguo-loading-experimental.conf",
            "hongguo-experimental.list",
        }
        expected = {path.name for profile in self.profiles.values()
                    for path in resources(profile, collect(profile))}
        self.assertTrue(original <= expected)
        self.assertEqual({p.name for p in DIR.iterdir() if p.suffix in {".list", ".conf"}}, expected)
        readme = (ROOT / "README.md").read_text()
        for profile in self.profiles.values():
            if "only" in profile.catalog and "quantumultx" not in profile.catalog["only"]:
                continue
            for path in resources(profile, collect(profile)):
                self.assertIn(f"https://toolkit.ifansclub.com/dist/quantumultx/{path.name})", readme)

    def test_exact_filters_and_no_broader_udp_reject(self):
        for stem, profile in self.profiles.items():
            with self.subTest(profile=stem):
                data = collect(profile)
                filters = read_entries(DIR / (stem + ".list"))
                domains = [line.split(",")[1] for line in data.rules if line.startswith("DOMAIN,")]
                self.assertEqual(filters, [f"host, {domain}, reject" for domain in domains])
                for rule in data.rules:
                    if rule.startswith("AND,"):
                        domain = rule.split(",")[2].split(")")[0]
                        self.assertNotIn(domain, domains)
                        for path in resources(profile, data):
                            self.assertIn(domain, path.read_text().splitlines()[2])
        self.assertFalse((DIR / "youtube.list").exists())

    def test_rewrites_scripts_and_hostname_order(self):
        for stem, profile in self.profiles.items():
            data = collect(profile)
            if not data.hostnames:
                continue
            with self.subTest(profile=stem):
                lines = read_entries(DIR / (stem + ".conf"))
                self.assertEqual(lines.pop(0), "hostname = " + ", ".join(data.hostnames))
                self.assertEqual(len(lines), len(data.rewrites) + len(data.scripts) + len(data.header_rewrites))
                for header in data.header_rewrites:
                    self.assertTrue(lines.pop(0).startswith(header.split()[1] + " url request-header "))
                for rewrite in data.rewrites:
                    fields = rewrite.split()
                    expected = f"{fields[0]} url {fields[-1]}"
                    if fields[-1] in {"302", "307"}:
                        expected += " " + fields[1]
                    self.assertEqual(lines.pop(0), expected)
                for source in data.scripts:
                    _, fields = parse_script(source)
                    pattern, separator, action, url = lines.pop(0).split()
                    self.assertEqual((pattern, separator), (fields["pattern"], "url"))
                    self.assertEqual(action, "script-request-header" if fields["type"] == "http-request"
                                     else "script-response-body")
                    name = fields["script-path"].split("/")[-1]
                    if name in WRAPPED:
                        self.assertTrue(url.endswith(f"/{RUNTIME_COMMIT}/dist/quantumultx/runtime/{name}"))
                        self.assertEqual((DIR / "runtime" / name).read_bytes(), runtime(name))
                    else:
                        self.assertEqual(url, fields["script-path"])

    def test_header_removal_is_case_insensitive_and_scoped(self):
        line = read_entries(DIR / "spotify.conf")[1]
        pattern, spec = line.split(" url request-header ")
        match, replacement = spec.split(" request-header ")
        self.assertEqual(replacement, "$1")
        base = "https://spclient.wg.spotify.com/user-customization-service/v1/customize"
        self.assertRegex(base, pattern)
        self.assertNotRegex(base + "/other", pattern)
        before = "POST / HTTP/1.1\r\nX-If-None-Match: other\r\n"
        after = "Content-Type: audio\r\n\r\n"
        self.assertEqual(re.sub(match, r"\1", before + 'If-None-Match: "test"\r\n' + after),
                         before + after)

    def test_unsupported_options_are_not_silently_dropped(self):
        p = self.profiles["youtube"]
        data = collect(p)
        for change in (dict(rules=("DOMAIN-SUFFIX,example.org,REJECT",)),
                       dict(scripts=(data.scripts[0].replace('argument="{}"', 'argument="other"'),))):
            with self.subTest(change=change), self.assertRaises(ModuleError):
                resources(p, replace(data, **change))
