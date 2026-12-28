import hashlib
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from modulelib import ROOT
from stage_pages import MANIFEST, public_files, stage, versions


class PagesTests(unittest.TestCase):
    def test_staged_files_match_published_rules_and_locked_scripts(self):
        with tempfile.TemporaryDirectory() as parent:
            site = Path(parent) / "pages"
            stage(site)
            self.assertEqual({p.name for p in site.iterdir()},
                             {p.name for p in (ROOT / "docs").iterdir()} | {"dist", "pinned", MANIFEST})
            paths = {p.relative_to(ROOT) for p in (ROOT / "dist").glob("*/*") if p.is_file()}
            self.assertEqual({p.relative_to(site) for p in (site / "dist").rglob("*") if p.is_file()}, paths)
            for path in paths:
                self.assertEqual((site / path).read_bytes(), (ROOT / path).read_bytes())
            for script in (site / "pinned").rglob("*.js"):
                revision, *parts = script.relative_to(site / "pinned").parts
                self.assertRegex(revision, r"^[0-9a-f]{40}$")
                self.assertEqual(script.read_bytes(), ROOT.joinpath(*parts).read_bytes())
            for path in paths:
                for src in re.findall(r'https://toolkit\.ifansclub\.com/(pinned/[^,\s]+)', (site / path).read_text()):
                    self.assertTrue((site / src).is_file(), src)

    def test_manifest_changes_only_the_modified_cache_keys(self):
        with tempfile.TemporaryDirectory() as parent:
            root = Path(parent) / "site"
            stage(root)
            before = json.loads((root / MANIFEST).read_bytes())
            self.assertEqual(before, versions(root))
            self.assertEqual(before["/"], hashlib.sha256((root / "index.html").read_bytes()).hexdigest())
            self.assertNotIn("/release.json", before)
            self.assertFalse(any(key.startswith("/pinned/") for key in before))
            self.assertEqual(len(public_files(root)), len(before) + len(list((root / "pinned").rglob("*.js"))))
            path = "/dist/shadowrocket/adblock.module"
            (root / path[1:]).write_text("test edit")
            after = versions(root)
            self.assertEqual([key for key in before if before[key] != after[key]], [path])
