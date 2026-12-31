import sys
from PIL import Image
S=sys.argv[1];W=Image.new('RGB',(1860,700))
W.paste(Image.open('assets/web/gece.webp').convert('RGB').crop((250,130,750,695)).resize((620,700)),(0,0))
for i in(0,1):W.paste(Image.open(f'{S}/yuz{i}.jpg'),(620*(i+1),0))
W.save(S+'/kars.jpg')
