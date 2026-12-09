import sys
from PIL import Image, ImageFilter, ImageOps, ImageChops, ImageDraw, ImageEnhance
cut=Image.open(sys.argv[1]).convert('RGBA')
W,H=cut.size
# crop to bust (down to mid torso), keep full width
cut=cut.crop((0,0,W,int(H*0.74)))
W,H=cut.size
a=cut.split()[3]
# round off the bottom edge so the outline closes around it
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
d.rounded_rectangle((0,-200,W,H-40),radius=260,fill=255)
a=ImageChops.multiply(a,m)
a=a.point(lambda v:255 if v>128 else int(v*1.6))
# black & white with a bit of punch; face pixels untouched geometrically
g=ImageOps.grayscale(cut.convert('RGB'))
g=ImageEnhance.Contrast(g).enhance(1.12)
g=ImageEnhance.Sharpness(g).enhance(1.15)
person=Image.merge('RGBA',(g,g,g,a))
pad=90
C=Image.new('RGBA',(W+2*pad,H+2*pad),(0,0,0,0))
big=Image.new('L',C.size,0); big.paste(a,(pad,pad))
outline=big.filter(ImageFilter.MaxFilter(55)).filter(ImageFilter.GaussianBlur(2)).point(lambda v:255 if v>100 else 0)
outline=outline.filter(ImageFilter.GaussianBlur(1.5))
black_ring=big.filter(ImageFilter.MaxFilter(63)).point(lambda v:255 if v>100 else 0).filter(ImageFilter.GaussianBlur(1.5))
shadow=black_ring.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*0.35))
sh=Image.new('RGBA',C.size,(0,0,0,0)); sh.putalpha(shadow)
C.alpha_composite(sh,(10,18))
ring=Image.new('RGBA',C.size,(20,20,20,255)); ring.putalpha(black_ring)
C.alpha_composite(ring)
wh=Image.new('RGBA',C.size,(255,255,255,255)); wh.putalpha(outline)
C.alpha_composite(wh)
C.alpha_composite(person,(pad,pad))
C=C.crop(C.getbbox())
C.save(sys.argv[2])
print(C.size)
