"""Stage only the subscription site, generated rules and audited script versions."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

from audit_scripts import LOCKFILE, verify_hash
from build import generate
from modulelib import ROOT, all_profiles
from quantumultx import REPOSITORY, RUNTIME_COMMIT
from qx_runtime import WRAPPED, runtime


MANIFEST = "release.json"


def public_files(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*") if p.is_file()
                  and p.name not in {".nojekyll", MANIFEST} and p.suffix != ".md"
                  and not p.is_relative_to(root / "dist/quantumultx/runtime"))


def versions(root: Path) -> dict[str, str]:
    # Keys are normalized Worker paths. Pinned scripts already carry a version.
    return {"/" if p == root / "index.html" else "/" + p.relative_to(root).as_posix():
            hashlib.sha256(p.read_bytes()).hexdigest()
            for p in public_files(root) if not p.is_relative_to(root / "pinned")}


def stage(output: Path) -> None:
    # The publish job checks out the exact revision tested by the modules job.
    shutil.copytree(ROOT / "docs", output)
    for path, text in generate(all_profiles()).items():
        if not path.is_relative_to(ROOT / "dist"):
            continue
        if path.read_bytes() != text.encode("utf-8"):
            raise ValueError(f"stale generated file: {path}")
        target = output / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)

    lock = json.loads(LOCKFILE.read_text(encoding="utf-8"))[REPOSITORY]
    for relative, digest in lock["files"].items():
        if not re.fullmatch(r"scripts/[\w.-]+\.js", relative):
            raise ValueError(f"invalid script path: {relative}")
        verify_hash(relative, (ROOT / relative).read_bytes(), digest)
        publish_script(output, lock["commit"], relative)
    for name in WRAPPED:
        relative = f"dist/quantumultx/runtime/{name}"
        if (ROOT / relative).read_bytes() != runtime(name):
            raise ValueError(f"stale Quantumult X runtime: {name}")
        publish_script(output, RUNTIME_COMMIT, relative)

    (output / MANIFEST).write_text(json.dumps(versions(output), sort_keys=True) + "\n", encoding="utf-8")


def publish_script(output: Path, commit: str, relative: str) -> None:
    if not re.fullmatch(r"[a-f0-9]{40}", commit):
        raise ValueError("expected a pinned script commit")
    target = output / "pinned" / commit / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / relative, target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory outside docs/")
    stage(parser.parse_args().output)
