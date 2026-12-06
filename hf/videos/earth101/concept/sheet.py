import sys
from PIL import Image
name=sys.argv[1];ts=sys.argv[2:]
ims=[Image.open(f'{name}_t{float(x):.2f}.jpg').resize((360,640)) for x in ts]
s=Image.new('RGB',(370*len(ims),640));[s.paste(im,(i*370,0)) for i,im in enumerate(ims)];s.save(f'{name}_sheet.jpg')
