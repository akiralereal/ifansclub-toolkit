#!/usr/bin/env bash
# Publish a validated checkout to the legacy main and Hongguo URLs together.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
source_sha=$(git rev-parse HEAD)
mirror=$(mktemp -d)
trap 'rm -rf "$mirror"' EXIT

git clone --quiet --single-branch --branch main \
    git@github.com:akiralereal/shadowrocket-toolkit.git "$mirror"

# Retired URLs should receive a tombstone module instead of disappearing.
for old in "$mirror"/dist/*.module; do
    test -f "dist/shadowrocket/$(basename "$old")" || {
        echo "Missing previously published module: $(basename "$old")" >&2
        exit 1
    }
done
cp dist/shadowrocket/*.module "$mirror/dist/"
cp LICENSE "$mirror/"
for dir in scripts third_party; do
    mkdir -p "$mirror/$dir"
    cp -R "$dir/." "$mirror/$dir/"
done
git -C "$mirror" add dist scripts third_party LICENSE
if ! git -C "$mirror" diff --cached --quiet; then
    git -C "$mirror" -c user.name='github-actions[bot]' \
        -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
        commit -qm "Sync Shadowrocket modules from akiralereal/ifansclub-toolkit@$source_sha"
fi
# Older validation runs may finish after a more recent release.
current=$(git ls-remote --exit-code https://github.com/akiralereal/ifansclub-toolkit.git refs/heads/main | cut -f1)
if [[ "$current" != "$source_sha" ]]; then
    echo "Superseded by a newer commit on main."
    exit 0
fi
git -C "$mirror" push --atomic origin HEAD:refs/heads/main HEAD:refs/heads/codex/hongguo-experimental
