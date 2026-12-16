"""SFX job: generate every sound effect in data/sfx_queue.json with ElevenLabs Sound Effects.

data/sfx_queue.json = [{"name": "notion/whoosh_soft", "text": "soft airy UI whoosh, subtle",
                        "duration": 0.6, "influence": 0.5, "model": "eleven_text_to_sound_v3", "loop": false}, ...]
  name      required, may contain one sub-folder (e.g. "notion/pop_1"); letters, digits, _ - /
  text      required, the sound description
  duration  optional seconds (0.5-30); omitted = the model decides
  influence optional prompt_influence 0-1 (default 0.3)
  model     optional (default eleven_text_to_sound_v3; loop needs eleven_text_to_sound_v2)
  loop      optional bool
Output (pushed to the `videos` branch by the "SFX samples" workflow): sfx/<name>.mp3
API: POST https://api.elevenlabs.io/v1/sound-generation (header xi-api-key).
"""
import json
import os
import re
from pathlib import Path

import requests

from bot import config

out = Path("out/sfx")
queue = json.loads((config.DATA / "sfx_queue.json").read_text())
ok = 0
for job in queue:
    name = job.get("name", "")
    if not re.fullmatch(r"[A-Za-z0-9_\-]+(/[A-Za-z0-9_\-]+)?", name) or not job.get("text"):
        print("SFX SKIPPED (bad name/text)", name)
        continue
    body = {"text": job["text"], "model_id": job.get("model", "eleven_text_to_sound_v3"),
            "prompt_influence": float(job.get("influence", 0.3))}
    if job.get("duration") is not None:
        body["duration_seconds"] = max(0.5, min(30.0, float(job["duration"])))
    if job.get("loop"):
        body["loop"] = True
    dest = out / f"{name}.mp3"
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        r = requests.post("https://api.elevenlabs.io/v1/sound-generation",
                          params={"output_format": "mp3_44100_128"},
                          headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
                          json=body, timeout=180)
        r.raise_for_status()
        dest.write_bytes(r.content)
        ok += 1
        print("SFX OK", name, len(r.content), "bytes")
    except Exception as e:  # keep going; the log says which ones failed
        print("SFX FAILED", name, str(e)[:300])
print(f"SFX done: {ok}/{len(queue)}")
