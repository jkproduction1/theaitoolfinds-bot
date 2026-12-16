#!/bin/bash
# ./snap.sh t1,t2,...  -> snapshots/ (HyperFrames snapshot)
cd "$(dirname "$0")"
HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_BROWSER_PATH=$(ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome|head -1) npx -y hyperframes@0.8.192 snapshot --at "$1" > snap.log 2>&1; tail -3 snap.log
