import glob, os
from PIL import Image
d = sorted(glob.glob('v2/.hyperframes/artifacts/snapshots/*/'), key=os.path.getmtime)[-1]
fs = sorted(glob.glob(d + 'frame-*.png'))[:9]
os.makedirs('v2/snaps', exist_ok=True)
names = ['bgA', 'bgB', 'bgC', 'f1', 'f2', 'f3', 'f4', 'f5', 'f6']
ims = []
for n, f in zip(names, fs):
    im = Image.open(f).convert('RGB'); im.save(f'v2/snaps/{n}.png'); ims.append(im)
A = Image.new('RGB', (3 * 540 + 2 * 10, 960), (20, 20, 20))
for i, im in enumerate(ims[:3]): A.paste(im.resize((540, 960)), (i * 550, 0))
A.save('framer_bg_options.jpg', quality=90)
B = Image.new('RGB', (6 * 360 + 5 * 8, 640), (20, 20, 20))
for i, im in enumerate(ims[3:9]): B.paste(im.resize((360, 640)), (i * 368, 0))
B.save('framer_v2_sheet.jpg', quality=90)
print(len(fs))
