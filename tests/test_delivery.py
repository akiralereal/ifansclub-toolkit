import hashlib
import sys
import unittest
from pathlib import Path
from unittest.mock import call, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_cdn
import refresh_mirror as mirror


class DeliveryTests(unittest.TestCase):
    first = "dist/shadowrocket/adblock.module"
    second = "dist/loon/spotify.plugin"

    def test_cache_policy_and_release_digest(self):
        body = b"current rule"
        headers = {"X-Toolkit-Source": "pages", "X-Toolkit-Version": hashlib.sha256(body).hexdigest(),
                   "Cache-Control": "public, no-transform, max-age=120"}
        check_cdn.validate_response(headers, body, False)
        with self.assertRaisesRegex(ValueError, "version"):
            check_cdn.validate_response(headers, b"new rule", False)
        headers["Cache-Control"] = "public, no-transform, max-age=14400"
        with self.assertRaisesRegex(ValueError, "policy"):
            check_cdn.validate_response(headers, body, False)
        headers["X-Toolkit-Source"] = "jsdelivr"
        headers["Cache-Control"] = "public, no-transform, max-age=30"
        check_cdn.validate_response(headers, body, False)
        del headers["X-Toolkit-Version"]
        headers["Cache-Control"] = "public, no-transform, max-age=31536000, immutable"
        check_cdn.validate_response(headers, body, True)

    def test_only_pending_public_files_are_retried(self):
        files = [Path(self.first), Path(self.second)]
        with patch.object(check_cdn, "public_files", return_value=files), \
             patch.object(check_cdn.time, "sleep"), \
             patch.object(check_cdn, "check") as check:
            check.side_effect = lambda path, root: path == files[0] or check.call_count > 2
            self.assertTrue(check_cdn.verify(Path(".")))
            self.assertEqual(check.call_args_list.count(call(files[0], Path("."))), 1)
            self.assertEqual(check.call_args_list.count(call(files[1], Path("."))), 2)

    def test_selective_refresh_and_repair_of_old_mirrors(self):
        attempts = []
        def matches(path):
            attempts.append(path)
            return path == self.first or attempts.count(path) > 1
        with patch.object(mirror.time, "sleep"), patch.object(mirror, "matches", matches), \
             patch.object(mirror, "changed_rules", return_value={self.first, "docs/index.html"}), \
             patch.object(mirror, "purge") as purge:
            self.assertTrue(mirror.refresh([self.first, self.second], "previous"))
            self.assertEqual(purge.call_args_list, [call(self.first), call(self.second)])
            self.assertEqual(attempts.count(self.first), 1)

    def test_stale_mirror_fails_after_bounded_retries_even_when_purge_reports_success(self):
        with patch.object(mirror.time, "sleep"), patch.object(mirror, "matches", return_value=False), \
             patch.object(mirror, "purge") as purge:
            self.assertFalse(mirror.refresh([self.first], ""))
            self.assertEqual(purge.call_count, 3)

    def test_purge_errors_do_not_skip_byte_verification(self):
        with patch.object(mirror.time, "sleep"), patch.object(mirror, "download", side_effect=OSError("offline")), \
             patch.object(mirror, "changed_rules", return_value={self.first}), \
             patch.object(mirror, "matches", return_value=True) as matches:
            self.assertTrue(mirror.refresh([self.first], "previous"))
            matches.assert_called_once_with(self.first)

    def test_no_purges_for_arbitrary_paths_or_immutable_scripts(self):
        for path in ["dist/../secret.txt", "dist/loon/foo.plugin?x", "pinned/a/scripts/test.js", "docs/index.html"]:
            with self.assertRaises(ValueError):
                mirror.refresh([path], "")
