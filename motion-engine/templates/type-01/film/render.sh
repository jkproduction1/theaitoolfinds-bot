#!/bin/bash
# ./render.sh — build, render renders/raw.mp4 (detached: HyperFrames cancels the render if the parent shell exits)
cd "$(dirname "$0")"; python3 build.py || exit 1; mkdir -p renders; rm -f renders/raw.mp4
CH=$(ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome|head -1)
setsid nohup bash -c "HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_BROWSER_PATH='$CH' npx -y hyperframes@0.8.192 render -q delivery -o renders/raw.mp4 > renders/render.log 2>&1" >/dev/null 2>&1 & disown
echo "rendering… (renders/render.log)"
