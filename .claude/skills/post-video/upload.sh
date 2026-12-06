#!/usr/bin/env bash
# Upload a finished video to Litterbox (72 h) and print the public link.
# Usage: bash upload.sh path/to/video.mp4
set -u
f="${1:?usage: upload.sh video.mp4}"
[ -f "$f" ] || { echo "no such file: $f" >&2; exit 1; }
size=$(wc -c < "$f" | tr -d ' ')
for try in 1 2 3; do
  url=$(curl -s -m 280 -F "reqtype=fileupload" -F "time=72h" -F "fileToUpload=@$f" \
        https://litterbox.catbox.moe/resources/internals/api.php)
  case "$url" in
    https://*)
      got=$(curl -sI "$url" | tr -d '\r' | awk -F': ' 'tolower($1)=="content-length"{print $2}')
      if [ "$got" = "$size" ]; then echo "$url"; exit 0; fi
      echo "try $try: size mismatch ($got vs $size)" >&2 ;;
    *) echo "try $try: upload failed (${url:0:60})" >&2 ;;
  esac
  sleep 5
done
exit 1
