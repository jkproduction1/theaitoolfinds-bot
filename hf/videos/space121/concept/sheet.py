import sys
from PIL import Image
fs=sys.argv[2:]; ims=[Image.open(f).resize((432,768)) for f in fs]
s=Image.new('RGB',(442*len(ims),768),(20,20,20)); [s.paste(im,(i*442,0)) for i,im in enumerate(ims)]; s.save(sys.argv[1],quality=85)
