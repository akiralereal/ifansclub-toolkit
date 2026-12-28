"""Compare the live CDN with an independently staged release and its cache policy."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
from http.client import HTTPException
from pathlib import Path
from tempfile import TemporaryDirectory
import time
from urllib.request import Request, urlopen

from modulelib import PUBLIC_BASE
from stage_pages import public_files, stage


def validate_response(headers, expected: bytes, pinned: bool) -> None:
    source = headers.get("X-Toolkit-Source")
    if source not in {"pages", "jsdelivr"}:
        raise ValueError("missing Toolkit origin header")
    if not pinned and headers.get("X-Toolkit-Version") != hashlib.sha256(expected).hexdigest():
        raise ValueError("release version missing or outdated")
    ttl = 31536000 if pinned else (30 if source == "jsdelivr" else 120)
    directives = {part.strip().lower() for part in headers.get("Cache-Control", "").split(",")}
    if (f"max-age={ttl}" not in directives or "no-transform" not in directives
            or ("immutable" in directives) != pinned):
        raise ValueError(f"unexpected cache policy: {directives}")


def check(path: Path, root: Path) -> bool:
    relative = path.relative_to(root).as_posix()
    url = PUBLIC_BASE + ("" if relative == "index.html" else relative)
    try:
        with urlopen(Request(url, headers={"User-Agent": "iFansClub-CDN-check"}), timeout=15) as response:
            if response.status != 200 or response.url != url:
                raise ValueError("unexpected HTTP status or redirect")
            expected = path.read_bytes()
            if response.read() != expected:
                raise ValueError("contents differ from this release")
            validate_response(response.headers, expected, relative.startswith("pinned/"))
            return True
    except (HTTPException, OSError, ValueError) as exc:
        print(f"Pending {relative}: {exc}")
        return False


def verify(root: Path) -> bool:
    paths = public_files(root)
    pending = paths
    with ThreadPoolExecutor(max_workers=5) as pool:
        for delay in (0, 25, 45, 65):
            if delay:
                time.sleep(delay)
            results = pool.map(lambda p: check(p, root), pending)
            pending = [p for p, ok in zip(pending, results) if not ok]
            if not pending:
                break
    print(f"Verified {len(paths) - len(pending)}/{len(paths)} public files and cache policies")
    return bool(paths) and not pending


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        root = Path(folder) / "site"
        stage(root)
        raise SystemExit(0 if verify(root) else 1)
