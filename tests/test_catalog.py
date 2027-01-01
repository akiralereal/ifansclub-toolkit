from __future__ import annotations

import json
import sys
import unittest
from dataclasses import replace
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build import generate
from catalog import catalog, render_readme
from modulelib import ModuleData, ModuleError, all_profiles, collect
from targets import artifacts


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.profiles = all_profiles()
        self.profile = replace(
            self.profiles[0], name="iFansClub - Example", description="示例 | 规则",
            output=ROOT / "dist/shadowrocket/example.module",
            catalog={}, updated="2026-07-01",
        )
        self.data = ModuleData(("DOMAIN,ads.example.org,REJECT,extended-matching",), (), (), ())

    def clients(self, data, **options):
        profile = replace(self.profile, catalog=options)
        return catalog([(profile, data, artifacts(profile, data))])

    def test_new_domain_profile_needs_no_directory_entry(self):
        clients = self.clients(self.data)
        markdown = render_readme((ROOT / "README.md").read_text(), clients)
        for app, client in clients.items():
            item, = client["items"]
            self.assertEqual(item["title"], "Example")
            self.assertEqual(item["updated"], self.profile.updated)
            self.assertIn(item["files"][0]["url"], markdown)
            self.assertEqual("href" in item, app in {"shadowrocket", "surge", "loon", "quantumultx"})
        self.assertIn(r"示例 \| 规则", markdown)
        qx = clients["quantumultx"]["items"][0]
        payload = json.loads(parse_qs(urlsplit(qx["href"]).query)["remote-resource"][0])
        self.assertEqual(set(payload), {"filter_remote"})
        self.assertIn("1 个精确域名", clients["adguardhome"]["items"][0]["description"])

    def test_target_eligibility_and_domain_counts_follow_source(self):
        data = replace(self.data, rules=("AND,((DOMAIN,udp.example.org),(PROTOCOL,UDP)),REJECT",))
        clients = self.clients(data)
        self.assertEqual(clients["mihomo"]["items"][0]["id"], "example-udp")
        self.assertFalse(clients["adguardhome"]["items"])
        self.assertFalse(clients["quantumultx"]["items"])
        data = replace(self.data, rules=self.data.rules + data.rules)
        clients = self.clients(data)
        self.assertEqual(clients["singbox"]["items"][0]["description"], "1 个精确域名，1 条仅匹配 UDP")
        self.assertEqual(clients["adguardhome"]["items"][0]["description"], "1 个精确域名")

    def test_karing_shares_the_sing_box_source_but_has_its_own_visibility(self):
        clients = self.clients(self.data)
        self.assertEqual(clients["karing"]["items"], clients["singbox"]["items"])
        self.assertNotIn("scheme", clients["karing"])
        only = self.clients(self.data, only=["karing"])
        self.assertFalse(only["singbox"]["items"])
        item, = only["karing"]["items"]
        self.assertTrue(item["files"][0]["url"].endswith("/dist/singbox/example.json"))
        self.assertNotIn("href", item)
        self.assertFalse(self.clients(self.data, only=["singbox"])["karing"]["items"])

    def test_visibility_override_and_empty_profiles(self):
        clients = self.clients(self.data, only=["surge"], title="新规则", experimental=True)
        self.assertTrue(clients["surge"]["items"][0]["experimental"])
        self.assertEqual(clients["surge"]["items"][0]["title"], "新规则")
        self.assertFalse(clients["shadowrocket"]["items"])
        empty = self.clients(replace(self.data, rules=()))
        self.assertFalse(any(client["items"] for client in empty.values()))
        with self.assertRaises(ModuleError):
            self.clients(self.data, only=["typo"])

    def test_faq_is_synced_from_the_subscription_center(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        before, _, tail = readme.partition("<!-- catalog:faq -->")
        faq, _, after = tail.partition("<!-- /catalog:faq -->")
        self.assertIn("证书信任设置", faq)
        stale = before + "<!-- catalog:faq -->过期内容<!-- /catalog:faq -->" + after
        self.assertEqual(render_readme(stale, catalog([])), render_readme(readme, catalog([])))
        self.assertIn(faq.strip(), render_readme(stale, catalog([])))

    def test_markers_protect_handwritten_content(self):
        builds = []
        for profile in self.profiles:
            data = collect(profile)
            builds.append((profile, data, artifacts(profile, data)))
        clients = catalog(builds)
        source = (ROOT / "README.md").read_text()
        edited = "自定义说明\n" + source + "\n更多说明\n"
        self.assertEqual(render_readme(edited, clients), edited)
        with self.assertRaises(ModuleError):
            render_readme(edited.replace("<!-- catalog:links -->", ""), clients)
        with self.assertRaises(ModuleError):
            generate([self.profiles[0], self.profiles[0]])
