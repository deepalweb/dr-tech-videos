#!/usr/bin/env bash
# Measure a finished video against the retention rules.
# Usage: bash audit.sh video.mp4 [voice.wav]
# Prints: length, first speech, long pauses, visual-change times and the longest stretch without one.
set -u
export PATH="$PATH:$LOCALAPPDATA/Microsoft/WinGet/Links"
v="$1"; voice="${2:-$1}"

len=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
printf 'Length: %.1f s  (target 30-45 s)\n' "$len"

# Pauses in the voice (silence >= 0.4 s)
sil=$(ffmpeg -hide_banner -nostats -i "$voice" -af silencedetect=n=-35dB:d=0.4 -f null - 2>&1 |
  grep -oE 'silence_(start|end): [0-9.]+' | awk '{print $2}')
first=$(echo "$sil" | head -2 | awk 'NR==1{s=$1} NR==2{e=$1} END{ if (s+0 < 0.05) print e; else print 0 }')
printf 'First speech at: %.2f s  (target < 0.3 s)\n' "$first"
echo "Pauses >= 0.4 s (start-end, length):"
echo "$sil" | paste - - | awk -v L="$len" '$1>0.05 && $1<L-1.5 {printf "  %.2f-%.2f  %.2f s\n",$1,$2,$2-$1; n++} END{if(!n) print "  none"}'

# Visual changes: scene score sampled at 2 fps; drawn styles change softly, so > 0.025 counts as a change
cuts=$(ffmpeg -hide_banner -nostats -i "$v" -vf "fps=2,scale=270:480,select='gte(scene,0)',metadata=print:key=lavfi.scene_score" -an -f null - 2>&1 |
  grep -oE 'pts_time:[0-9.]+|scene_score=[0-9.]+' | paste - - | awk -F'[:=	]' '$4>0.025 {print $2}')
echo "Visual changes at: $(echo $cuts | awk '{for(i=1;i<=NF;i++) printf "%.1f ", $i}')"
echo "$cuts" | awk -v L="$len" 'BEGIN{p=0; m=0} {if($1-p>m){m=$1-p; a=p; b=$1} p=$1}
  END{ if(L-p>m){m=L-p; a=p; b=L} printf "Longest stretch without a visual change: %.1f s (%.1f-%.1f)  (target <= 4 s)\n", m, a, b }'
