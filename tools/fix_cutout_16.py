"""Clean the Premium Thermal Tumbler cutout (16.png): remove dark leftovers right of the white lid and round the cut tab. Writes tools/cutouts/hq/16b.png. Run from repo root."""
from PIL import Image, ImageDraw, ImageFilter; import numpy as np, sys
S='/tmp/'
src='tools/cutouts/hq/16.png'
im=Image.open(src); a=np.asarray(im).copy()
al=a[...,3].astype(int); rgb=a[...,:3].astype(int); lum=rgb.mean(2); sat=rgb.max(2)-rgb.min(2)
H,W=al.shape; yy,xx=np.mgrid[:H,:W]
# dark / pink leftovers right of the tab and in the top step
reg=(xx>=718)&(xx<=745)&(yy>=315)&(yy<=500)&((xx>=727)|(yy>=420)|(yy<338))
al[reg&((lum<125)|(sat>35))]=0
top=(yy>=315)&(yy<=337)&(xx>=668)&(xx<=745)
al[top&(lum<150)]=0
# smooth right boundary: rounded clip mask on the tab
m=Image.new('L',(W,H),255); d=ImageDraw.Draw(m)
d.rectangle((728,300,W,505),fill=0)            # clear the hard cut column strip
d.rounded_rectangle((640,338,733,425),radius=18,fill=255)   # tab, rounded outer corners
d.rectangle((600,425,729,505),fill=255)        # lid rim and body under the tab
m=m.filter(ImageFilter.GaussianBlur(0.8))
al=np.minimum(al,np.asarray(m).astype(int))
# keep the handle (x>740, rows > 505) untouched; restore any rows below 505
al[505:]=a[505:,:,3]
a[...,3]=al.clip(0,255).astype('uint8')
out=Image.fromarray(a)
out.save(sys.argv[1] if len(sys.argv) > 1 else 'tools/cutouts/hq/16b.png')
bg=Image.new('RGBA',out.size,(210,218,242,255)); bg.alpha_composite(out)
bg.crop((560,300,800,560)).resize((720,780)).save(S+'c2.png')
bk=Image.new('RGBA',out.size,(20,20,24,255)); bk.alpha_composite(out); bk.crop((560,300,800,560)).resize((720,780)).save(S+'c3.png')
