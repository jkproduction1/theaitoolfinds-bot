#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
python3 build_stills_v2.py
cd v2
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_BROWSER_PATH=$(ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome|head -1)
timeout 110 npx -y hyperframes@0.8.192 snapshot --at 0.5,1.5,2.5,3.5,4.5,5.5,6.5,7.5,8.5 > snap.log 2>&1 || tail -5 snap.log
cd .. && python3 sheet_v2.py
