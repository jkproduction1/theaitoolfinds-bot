#!/bin/bash
# ./render.sh  -> renders/raw.mp4 (HyperFrames, software GL). Run detached: setsid nohup ./render.sh &
cd "$(dirname "$0")"
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_BROWSER_PATH=$(ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome|head -1)
npx -y hyperframes@0.8.192 render -o renders/raw.mp4 -f 30 --quiet > render.log 2>&1
echo "exit $?" >> render.log
