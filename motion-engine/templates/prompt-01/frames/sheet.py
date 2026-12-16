import sys,glob,os
from PIL import Image
d=sorted(glob.glob('g/.hyperframes/artifacts/snapshots/*/'),key=os.path.getmtime)[-1]
fs=sorted(glob.glob(d+'frame-*.png'))
os.makedirs('g/snaps',exist_ok=True)
S=Image.new('RGB',(6*360+5*8,640),(0,0,0))
for i,f in enumerate(fs[:6]):
    im=Image.open(f).convert('RGB'); im.save(f'g/snaps/g{i+1}.png'); S.paste(im.resize((360,640)),(i*368,0))
S.save(sys.argv[1] if len(sys.argv)>1 else 'gemini_sheet.jpg',quality=90)
print(len(fs))
