#!/usr/bin/env bash
# Motion · SaaS #1 — build, render and mix one brand.
#   1) python3 template/build.py brands/<slug>.json --script   -> VO text + voice queue entry
#   2) generate the VO (voice-samples.yml), put vo_raw.mp3 + vo_raw.json in brands/<slug>_vo/
#   3) template/run.sh brands/<slug>.json brands/<slug>_vo     -> template/out/<slug>/<slug>.mp4
set -euo pipefail
cd "$(dirname "$0")/.."
BRAND="$1"; VO="$2"; SLUG=$(basename "$BRAND" .json); OUT="template/out/$SLUG"
python3 template/build.py "$BRAND" --vo "$VO"
mkdir -p "$OUT/renders"; rm -f "$OUT/renders/raw.mp4"
CH=$(ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome | head -1)
# detached: HyperFrames cancels the render if the parent shell exits
setsid nohup bash -c "cd '$OUT' && HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_BROWSER_PATH='$CH' npx -y hyperframes@0.8.192 render -q delivery -o renders/raw.mp4 > renders/render.log 2>&1" >/dev/null 2>&1 & disown
echo "rendering… (log: $OUT/renders/render.log)"
for i in $(seq 1 360); do [ -s "$OUT/renders/raw.mp4" ] && ! pgrep -f "render -q delivery -o renders/raw.mp4" >/dev/null && break; sleep 5; done
[ -s "$OUT/renders/raw.mp4" ] || { echo "render failed, see $OUT/renders/render.log"; exit 1; }
python3 ../../sound/mix_samples.py "$OUT/sound/plan.json" "$OUT/renders/raw.mp4" "$OUT/$SLUG.mp4"
echo "done: $OUT/$SLUG.mp4"
