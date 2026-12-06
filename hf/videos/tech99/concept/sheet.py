import sys,glob
from PIL import Image
n=sys.argv[1];fs=sorted(glob.glob(f'{n}_t*.jpg'))
ims=[Image.open(f).resize((360,640)) for f in fs];s=Image.new('RGB',(370*len(ims),640));[s.paste(im,(i*370,0)) for i,im in enumerate(ims)];s.save(f'{n}_sheet.jpg')
