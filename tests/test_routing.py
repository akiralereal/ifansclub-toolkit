from __future__ import annotations

import json
import sys
import unittest
from collections import Counter
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from modulelib import ModuleError, all_profiles, collect
from routing import resources


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.profiles = {p.path.stem: p for p in all_profiles()}

    def test_every_published_matcher_round_trips_to_its_source_rule(self):
        for name, profile in self.profiles.items():
            data = collect(profile)
            with self.subTest(profile=name):
                outputs = resources(profile, data)
                if not data.rules:
                    self.assertFalse(outputs)
                    continue
                stem = name + ("-udp" if all(line.startswith("AND,") for line in data.rules) else "")
                yaml = outputs[ROOT / "dist/mihomo" / f"{stem}.yaml"]
                self.assertEqual(yaml.splitlines()[1], "payload:")
                matches = []
                for row in yaml.splitlines()[2:]:
                    self.assertTrue(row.startswith("  - "))
                    value = row[4:]
                    if value.startswith("AND,"):
                        matches.append(value.replace("(NETWORK,UDP)", "(PROTOCOL,UDP)") + ",REJECT")
                    else:
                        matches.append(value + ",REJECT,extended-matching")
                self.assertEqual(matches, list(data.rules))

                box = json.loads(outputs[ROOT / "dist/singbox" / f"{stem}.json"])
                self.assertEqual(set(box), {"version", "rules"})
                self.assertEqual(box["version"], 3)
                matches = []
                for rule in box["rules"]:
                    if "network" in rule:
                        self.assertEqual(rule.pop("network"), ["udp"])
                        self.assertEqual(len(rule), 1)
                        key, domains = next(iter(rule.items()))
                        kind = {"domain": "DOMAIN", "domain_suffix": "DOMAIN-SUFFIX"}[key]
                        matches.extend(f"AND,(({kind},{d}),(PROTOCOL,UDP)),REJECT" for d in domains)
                    else:
                        self.assertEqual(set(rule), {"domain"})
                        matches.extend(f"DOMAIN,{d},REJECT,extended-matching" for d in rule["domain"])
                self.assertEqual(Counter(matches), Counter(data.rules))

    def test_udp_constraints_do_not_apply_to_other_domains(self):
        def matches(stem, domain, network):
            rules = json.loads((ROOT / f"dist/singbox/{stem}.json").read_text())["rules"]
            return any(
                ("network" not in rule or network in rule["network"]) and
                (domain in rule.get("domain", []) or any(
                    domain == suffix or domain.endswith("." + suffix)
                    for suffix in rule.get("domain_suffix", [])
                )) for rule in rules
            )

        for host in ("googlevideo.com", "r1.googlevideo.com", "youtubei.googleapis.com"):
            self.assertTrue(matches("youtube-udp", host, "udp"))
            self.assertFalse(matches("youtube-udp", host, "tcp"))
        for host in ("badgooglevideo.com", "www.youtube.com", "sub.youtubei.googleapis.com"):
            self.assertFalse(matches("youtube-udp", host, "udp"))
        for host in ("ads3-normal-lf.zijieapi.com", "ads5-normal-lf.zijieapi.com"):
            self.assertTrue(matches("hongguo-experimental", host, "tcp"))
            self.assertFalse(matches("hongguo-loading-experimental", host, "tcp"))
            self.assertTrue(matches("hongguo-loading-experimental", host, "udp"))
        self.assertTrue(matches("hongguo-loading-experimental", "ads5-normal.zijieapi.com", "tcp"))
        self.assertTrue(matches("adblock", "ad-scope.com", "tcp"))
        self.assertFalse(matches("adblock", "cdn.ad-scope.com", "tcp"))
        self.assertFalse(matches("adblock", "m5.amap.com", "tcp"))

    def test_adguard_home_preserves_only_exact_unconditional_rejects(self):
        for name, profile in self.profiles.items():
            with self.subTest(profile=name):
                data = collect(profile)
                path = ROOT / "dist/adguardhome" / f"{name}.txt"
                domains = [line.split(",")[1] for line in data.rules if line.startswith("DOMAIN,")]
                if not domains:
                    self.assertNotIn(path, resources(profile, data))
                    self.assertFalse(path.exists())
                    continue
                rows = resources(profile, data)[path].splitlines()
                self.assertTrue(rows[0].startswith("! Title: "))
                self.assertIn("(Beta)", rows[0])
                self.assertIn(f"! Version: {profile.updated}", rows)
                entries = [row for row in rows if row and not row.startswith("!")]
                self.assertEqual(entries, domains)
                self.assertEqual(len(entries), len(set(entries)))

    def test_adguard_home_does_not_promote_scoped_rules_or_mitm(self):
        profile = self.profiles["adblock"]
        data = replace(collect(profile), rules=(
            "DOMAIN,ads.example.com,REJECT,extended-matching",
            "AND,((DOMAIN,api.example.com),(PROTOCOL,UDP)),REJECT",
            "AND,((DOMAIN-SUFFIX,video.example.com),(PROTOCOL,UDP)),REJECT",
        ), hostnames=("*.example.com",))
        path = ROOT / "dist/adguardhome/adblock.txt"
        text = resources(profile, data)[path]
        self.assertEqual(text.split("\n\n", 1)[1], "ads.example.com\n")
        self.assertNotIn(path, resources(profile, replace(data, rules=data.rules[1:])))

    def test_adguard_home_hongguo_variants(self):
        folder = ROOT / "dist/adguardhome"
        def domains(stem):
            lines = (folder / (stem + ".txt")).read_text().splitlines()
            return {line for line in lines if line and not line.startswith("!")}

        lite = domains("hongguo-loading-experimental")
        full = domains("hongguo-experimental")
        self.assertTrue(lite < full)
        self.assertEqual(full - lite, {"ads3-normal-lf.zijieapi.com", "ads5-normal-lf.zijieapi.com"})

    def test_unsupported_rules_and_empty_sets(self):
        profile = self.profiles["adblock"]
        data = collect(profile)
        self.assertFalse(resources(profile, replace(data, rules=())))
        for line in ("DOMAIN-SUFFIX,example.org,REJECT", "DOMAIN,example.org,DIRECT",
                     "AND,((PROTOCOL,UDP),(DEST-PORT,443)),REJECT",
                     "AND,((DOMAIN,example.org),(PROTOCOL,UDP)),REJECT-NO-DROP"):
            with self.subTest(line=line), self.assertRaises(ModuleError):
                resources(profile, replace(data, rules=(line,)))

    def test_readme_links_and_remote_config(self):
        readme = (ROOT / "README.md").read_text()
        for profile in self.profiles.values():
            for path in resources(profile, collect(profile)):
                if "only" in profile.catalog and path.parent.name not in profile.catalog["only"]:
                    continue
                self.assertIn(f"https://toolkit.ifansclub.com/{path.relative_to(ROOT)})", readme)
        box = json.loads(readme.split("```json\n")[1].split("```")[0])
        config = box["route"]
        self.assertEqual(config["rule_set"][0]["format"], "source")
        self.assertEqual(config["rules"][0], {"rule_set": config["rule_set"][0]["tag"], "action": "reject"})
        self.assertIn("behavior: classical", readme)
