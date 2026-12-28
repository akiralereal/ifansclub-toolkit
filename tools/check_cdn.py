"""Compare public CDN downloads with an independently staged release."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
from urllib.error import URLError

from modulelib import PUBLIC_BASE
from stage_pages import stage


def check(path: Path, root: Path) -> bool:
    relative = path.relative_to(root).as_posix()
    url = PUBLIC_BASE + ("" if relative == "index.html" else relative)
    try:
        with urlopen(Request(url, headers={"User-Agent": "iFansClub-CDN-check"}), timeout=20) as response:
            source = response.headers.get("X-Toolkit-Source")
            if response.url != url or source not in {"pages", "jsdelivr"}:
                raise ValueError("unexpected redirect or missing Toolkit origin header")
            expected = path.read_bytes()
            actual = response.read()
            if relative == "index.html":
                print("Index Cache-Control:", response.headers.get("Cache-Control"))
                # The zone may append its analytics tag immediately before </body>.
                # Ignore only that tag. Compare the rest, including inline code, byte for byte.
                actual, count = re.subn(
                    rb'<script [^>]*src="https://static\.cloudflareinsights\.com/beacon\.min\.js/[a-zA-Z0-9]+"'
                    rb'[^>]*></script>\n?(?=</body>)', b'', actual, count=1)
                if count:
                    print("Cloudflare Web Analytics tag present")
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
