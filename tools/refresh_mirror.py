"""Invalidate changed jsDelivr aliases and verify every live backup subscription."""
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
import json
from pathlib import Path
import re
import subprocess
import time
from urllib.request import Request, urlopen

from modulelib import ROOT
from quantumultx import REPOSITORY

PREFIX = f"/gh/{REPOSITORY}@main/"
RULE = re.compile(r"dist/[a-z0-9_-]+/[a-z0-9_-]+\.(module|sgmodule|plugin|conf|list|yaml|json|txt)")


def changed_rules(before: str) -> set[str]:
    if not re.fullmatch(r"[0-9a-f]{40}", before) or before == "0" * 40:
        return set()
    diff = subprocess.run(["git", "diff", "--name-only", before, "HEAD", "--", "dist/"],
                          cwd=ROOT, capture_output=True, text=True)
    # Manual runs and rewritten history still check all bytes below.
    return set(diff.stdout.splitlines()) if diff.returncode == 0 else set()


def download(url: str) -> bytes:
    with urlopen(Request(url, headers={"User-Agent": "iFansClub-release-check"}), timeout=12) as res:
        if res.status != 200 or res.url != url:
            raise ValueError("unexpected response")
        return res.read()


def purge(path: str) -> None:
    try:
        result = json.loads(download("https://purge.jsdelivr.net" + PREFIX + path))
        entry = result["paths"][PREFIX + path]
        providers = entry.get("providers")
        if entry.get("throttled") or not providers or not all(providers.values()):
            print(f"Pending purge for {path}, checking the public bytes")
    except (HTTPException, OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(f"Purge unavailable for {path}: {exc}. Checking the public bytes")


def matches(path: str) -> bool:
    try:
        return download("https://cdn.jsdelivr.net" + PREFIX + path) == (ROOT / path).read_bytes()
    except (HTTPException, OSError, ValueError) as exc:
        print(f"Mirror unavailable for {path}: {exc}")
        return False


def refresh(paths: list[str], before: str) -> bool:
    if not paths or any(not RULE.fullmatch(p) for p in paths):
        raise ValueError("expected staged subscription paths")
    pending = set(paths)
    changed = pending & changed_rules(before)
    with ThreadPoolExecutor(max_workers=3) as pool:
        if changed:
            print(f"Refreshing {len(changed)} changed subscription aliases")
            list(pool.map(purge, sorted(changed)))
            time.sleep(5)
        for delay in (0, 20, 60, 90):
            if delay:
                # Repair already stale mirrors too, even after a skipped release.
                list(pool.map(purge, sorted(pending)))
                time.sleep(delay)
            batch = sorted(pending)
            pending = {p for p, ok in zip(batch, pool.map(matches, batch)) if not ok}
            if not pending:
                break
            print("Still waiting for jsDelivr:", ", ".join(sorted(pending)))
    print(f"Verified {len(paths) - len(pending)}/{len(paths)} backup files")
    return not pending


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--before", default="")
    args = parser.parse_args()
    files = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "dist").glob("*/*") if p.is_file())
    raise SystemExit(0 if refresh(files, args.before) else 1)
