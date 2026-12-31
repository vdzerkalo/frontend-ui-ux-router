#!/usr/bin/env bash
# Download the taste-skill sibling (about 122 MB, not stored in this repo) at the commit pinned in UPSTREAMS.md.
# Runs nothing from it, installs no hook, and refuses to touch an existing taste-skill folder.
set -euo pipefail
dir="$(cd "$(dirname "$0")/.." && pwd)"
[[ -e "$dir/taste-skill" ]] && { echo "taste-skill/ is already here. Move it away first to replace it." >&2; exit 1; }

row="$(grep -E '^\| taste-skill \|' "$dir/UPSTREAMS.md")"
field() { printf '%s' "$row" | cut -d'|' -f"$1" | xargs; }
repo="$(field 3)"; path="$(field 4)"; sha="$(field 5)"
[[ "$sha" =~ ^[0-9a-f]{40}$ ]] || { echo "UPSTREAMS.md has no full commit SHA for taste-skill." >&2; exit 1; }

tmp="$(mktemp -d)"
trap 'rm -rf "${tmp:?}"' EXIT
git init -q "$tmp/src"
cd "$tmp/src"
git config core.hooksPath /dev/null
git sparse-checkout set --no-cone "/$path/" /LICENSE /README.md /CHANGELOG.md
git fetch -q --depth 1 --filter=blob:none "https://github.com/$repo.git" "$sha"
git -c advice.detachedHead=false checkout -q FETCH_HEAD
[[ "$(git rev-parse HEAD)" == "$sha" ]] || { echo "Got another commit than the pinned one." >&2; exit 1; }
[[ -f "$path/SKILL.md" ]] || { echo "No SKILL.md at $path." >&2; exit 1; }
cp LICENSE README.md CHANGELOG.md "$path/"
mv "$path" "$dir/taste-skill"
echo "taste-skill ${sha:0:12} is in $dir/taste-skill"
