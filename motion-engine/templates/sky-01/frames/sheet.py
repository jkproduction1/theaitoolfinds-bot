import glob,sys
from PIL import Image
from pathlib import Path
H=Path(__file__).parent/"s"
d=sorted(glob.glob(str(H/".hyperframes/artifacts/snapshots/*")),key=lambda p:Path(p).stat().st_mtime)[-1]
(H/"snaps").mkdir(exist_ok=True)
fr=[Image.open(f"{d}/frame-00-at-0.5s.png"),Image.open(f"{d}/frame-01-at-1.5s.png")]
for i,im in enumerate(fr): im.convert("RGB").save(H/f"snaps/t{i+1}.png")
S=Image.new("RGB",(2*540+10,960),(18,18,18))
for i,im in enumerate(fr): S.paste(im.convert("RGB").resize((540,960)),(i*550,0))
S.save(Path(__file__).parent/"sky_test.jpg",quality=90); print("sheet ok")
