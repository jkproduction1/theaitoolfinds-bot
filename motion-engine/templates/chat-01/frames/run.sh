#!/usr/bin/env bash
# usage: run.sh /path/to/esbuild
set -e
cd "$(dirname "$0")"
python3 build_stills.py "${1:-esbuild}"
cd s && rm -rf .hyperframes/artifacts/snapshots
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_BROWSER_PATH=$(ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome|head -1)
timeout 115 npx -y hyperframes@0.8.192 snapshot --at 0.5,1.5,2.5 > snap.log 2>&1 || tail -5 snap.log
cd .. && python3 sheet.py
