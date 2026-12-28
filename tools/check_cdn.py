"""Compare public CDN downloads with an independently staged release."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
from urllib.error import URLError

from stage_pages import stage

BASE = "https://toolkit.ifansclub.com/"


def check(path: Path, root: Path) -> bool:
    relative = path.relative_to(root).as_posix()
    url = BASE + ("" if relative == "index.html" else relative)
    try:
        with urlopen(Request(url, headers={"User-Agent": "iFansClub-CDN-check"}), timeout=20) as response:
            source = response.headers.get("X-Toolkit-Source")
            if response.url != url or source not in {"pages", "jsdelivr"}:
                raise ValueError("unexpected redirect or missing Toolkit origin header")
            expected = path.read_bytes()
            actual = response.read()
            if actual != expected:
                start = next((i for i, (a, b) in enumerate(zip(actual, expected)) if a != b),
                             min(len(actual), len(expected)))
                raise ValueError(f"expected {len(expected)} bytes, got {len(actual)}. "
                                 f"Difference at {start}: {actual[start:start + 100]!r}")
            print(f"ok {source} {relative}")
            return True
    except (URLError, OSError, ValueError) as exc:
        print(f"failed {relative}: {exc}")
        return False


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        root = Path(folder) / "site"
        stage(root)
        paths = [p for p in root.rglob("*") if p.is_file()
                 and p.name != ".nojekyll" and p.suffix != ".md"
                 and not p.is_relative_to(root / "dist/quantumultx/runtime")]
        with ThreadPoolExecutor(max_workers=5) as pool:
            passed = sum(pool.map(lambda p: check(p, root), sorted(paths)))
        print(f"Verified {passed}/{len(paths)} public files")
        raise SystemExit(0 if passed == len(paths) else 1)
