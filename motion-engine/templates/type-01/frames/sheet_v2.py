import glob, os
from PIL import Image
d = sorted(glob.glob('k2/.hyperframes/artifacts/snapshots/*/'), key=os.path.getmtime)[-1]
fs = sorted(glob.glob(d + 'frame-*.png'))[:7]
os.makedirs('k2/snaps', exist_ok=True)
ims = []
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB'); im.save(f'k2/snaps/k{i+1}.png'); ims.append(im)
B = Image.new('RGB', (7 * 314 + 6 * 8, 558), (20, 20, 20))
for i, im in enumerate(ims): B.paste(im.resize((314, 558), Image.LANCZOS), (i * 322, 0))
B.save('spotify_v2_sheet.jpg', quality=90)
print(len(fs))
