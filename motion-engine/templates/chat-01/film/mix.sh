#!/bin/bash
# ./mix.sh <out.mp4> — mix renders/raw.mp4 with sound/plan.json, then trim the level to -14.0 LUFS (TP stays <= -1)
cd "$(dirname "$0")"; T=$(mktemp -d)
python3 "$(cd ../../../sound && pwd)/mix_samples.py" sound/plan.json renders/raw.mp4 $T/m.mp4 || exit 1
I=$(ffmpeg -nostats -i $T/m.mp4 -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(min(0.85, -14.0 - ($I)), 2))")
ffmpeg -v error -y -i $T/m.mp4 -c:v copy -af "volume=${G}dB" -c:a aac -b:a 192k -movflags +faststart "$1"
ffmpeg -nostats -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
