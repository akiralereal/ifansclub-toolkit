import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from modulelib import ROOT
from stage_pages import stage


class PagesTests(unittest.TestCase):
    def test_staged_files_match_published_rules_and_locked_scripts(self):
        with tempfile.TemporaryDirectory() as parent:
            site = Path(parent) / "pages"
            stage(site)
            self.assertEqual({p.name for p in site.iterdir()},
                             {p.name for p in (ROOT / "docs").iterdir()} | {"dist", "pinned"})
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
