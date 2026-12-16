import sys,glob,os
from PIL import Image
d=sorted(glob.glob('v2/.hyperframes/artifacts/snapshots/*/'),key=os.path.getmtime)[-1]
fs=[d+f'frame-0{k}-at-{k}.5s.png' for k in range(6)]
os.makedirs('v2/snaps',exist_ok=True)
S=Image.new('RGB',(6*360+5*8,640),(0,0,0))
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.save(f'v2/snaps/s{i+1}.png'); S.paste(im.resize((360,640)),(i*368,0))
S.save(sys.argv[1] if len(sys.argv)>1 else 'airbnb_v2_sheet.jpg',quality=90)
