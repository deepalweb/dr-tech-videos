#!/usr/bin/env bash
# Attach a finished video to a release of the public repo deepalweb/dr-tech-videos and print its direct link.
# Usage: bash upload.sh path/to/video.mp4      (tag = file name without .mp4; reuses the release if it exists)
set -u
repo=deepalweb/dr-tech-videos
f="${1:?usage: upload.sh video.mp4}"
[ -f "$f" ] || { echo "no such file: $f" >&2; exit 1; }
name=$(basename "$f"); tag="${name%.*}"
size=$(wc -c < "$f" | tr -d ' ')
if gh release view "$tag" --repo "$repo" >/dev/null 2>&1; then
  gh release upload "$tag" "$f" --repo "$repo" --clobber >&2 || exit 1
else
  gh release create "$tag" "$f" --repo "$repo" --title "$tag" --notes "Video file for social posts." >&2 || exit 1
fi
url="https://github.com/$repo/releases/download/$tag/$name"
got=$(curl -sIL "$url" | tr -d '\r' | awk -F': ' 'tolower($1)=="content-length"{v=$2} END{print v}')
[ "$got" = "$size" ] || { echo "link check failed ($got vs $size bytes): $url" >&2; exit 1; }
echo "$url"
