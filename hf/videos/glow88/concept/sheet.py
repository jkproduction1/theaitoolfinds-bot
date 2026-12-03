import sys
from PIL import Image
name,out=sys.argv[1],sys.argv[2]; ts=sys.argv[3:]
ims=[Image.open(f'{name}_t{float(t):.2f}.jpg') for t in ts]
s=Image.new('RGB',(len(ims)*550-10,960),'white')
for i,im in enumerate(ims): s.paste(im.resize((540,960)),(i*550,0))
s.save(out,quality=88)
