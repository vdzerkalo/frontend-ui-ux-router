#!/usr/bin/env bash
# Compare each sibling's synced SHA (UPSTREAMS.md) with the latest upstream commit on its path.
# Read-only: prints the status and the upstream commits since the sync; changes nothing.
set -euo pipefail
dir="$(cd "$(dirname "$0")/.." && pwd)"

grep -E '^\| [a-z-]+ \| [A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+ \|' "$dir/UPSTREAMS.md" |
while IFS='|' read -r _ name repo path sha _rest; do
  name="$(echo "$name" | xargs)"; repo="$(echo "$repo" | xargs)"
  path="$(echo "$path" | xargs)"; sha="$(echo "$sha" | xargs)"
  latest="$(gh api "repos/$repo/commits?path=$path&per_page=1" --jq '.[0].sha' 2>/dev/null || echo "?")"
  if [[ "$latest" == "?" || -z "$latest" ]]; then
    printf '%-22s ERROR   could not read %s/%s\n' "$name" "$repo" "$path"
  elif [[ "$latest" == "$sha" ]]; then
    printf '%-22s current %s\n' "$name" "${sha:0:8}"
  else
    printf '%-22s UPDATE  %s -> %s\n' "$name" "${sha:0:8}" "${latest:0:8}"
    since="$(gh api "repos/$repo/commits/$sha" --jq '.commit.committer.date')"
    gh api "repos/$repo/commits?path=$path&since=$since&per_page=15" \
      --jq ".[] | select(.sha != \"$sha\") | \"    \" + .sha[0:8] + \" \" + .commit.committer.date[0:10] + \" \" + (.commit.message | split(\"\n\")[0])" 2>/dev/null || true
  fi
done
