"""Reel "Curiosidades no Direito": figurinha P&B falando, balões sincronizados com a voz.
Uso: python render.py episodio.json [t1 t2 ... para quadros de conferência]
Ver README.md desta pasta."""
import sys, math, random, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
AB='/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
PB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
import json
CFG=json.load(open(sys.argv[1],encoding='utf-8'))
sticker=Image.open(CFG.get('figurinha',__import__('os').path.join(__import__('os').path.dirname(__file__),'figurinha.png'))).convert('RGBA')
OUT=CFG['saida_sem_audio']
import numpy as np, soundfile as sf
_a,_sr=sf.read(CFG['audio'],dtype='float32')
_hop=_sr//30
ENV=np.array([np.sqrt(np.mean(_a[i*_hop:(i+1)*_hop]**2)) if i*_hop<len(_a) else 0 for i in range(int(len(_a)/_hop)+40)])
ENV=np.convolve(ENV,np.ones(3)/3,'same'); ENV=ENV/ENV.max()
sw=1000; sticker=sticker.resize((sw,int(sticker.height*sw/sticker.width)),Image.LANCZOS)
SCENES=[(c['inicio'],c['fim'],[(l['texto'],1 if l.get('destaque') else 0) for l in c['linhas']]) for c in CFG['cenas']]
def ease_back(x):
    x=max(0,min(1,x)); c1=1.9; c3=c1+1
    return 1+c3*(x-1)**3+c1*(x-1)**2
# background
random.seed(4)
bg=Image.new('RGB',(W,H),(238,238,236)); d=ImageDraw.Draw(bg)
for y in range(0,H,36):
    for x in range(0,W,36):
        r=1.6+1.4*(y/H)
        d.ellipse((x+(18 if (y//36)%2 else 0)-r,y-r,x+(18 if (y//36)%2 else 0)+r,y+r),fill=(214,214,212))
def star(d,cx,cy,s,w=6):
    pts=[]
    for i in range(8):
        ang=i*math.pi/4; rr=s if i%2==0 else s*0.28
        pts.append((cx+rr*math.cos(ang),cy+rr*math.sin(ang)))
    d.polygon(pts,fill=(20,20,20))
for (cx,cy,s) in [(110,1010,34),(980,930,26),(70,1320,18),(1010,1240,40),(160,760,20)]:
    star(d,cx,cy,s)
# squiggle
d.line([(40+i*14,1720+12*math.sin(i/1.6)) for i in range(18)],fill=(20,20,20),width=7,joint='curve')
d.line([(820+i*14,215+12*math.sin(i/1.6)) for i in range(18)],fill=(20,20,20),width=7,joint='curve')
# top tag (static)
def pill(text,font,pad=(30,14),fill=(15,15,15),tc=(255,255,255),rot=0,outline=None):
    f=ImageFont.truetype(font[0],font[1]); b=f.getbbox(text)
    w=b[2]-b[0]+2*pad[0]; h=b[3]-b[1]+2*pad[1]
    im=Image.new('RGBA',(w+20,h+20),(0,0,0,0)); dd=ImageDraw.Draw(im)
    dd.rounded_rectangle((10,10,10+w,10+h),radius=h//2,fill=fill,outline=outline,width=5 if outline else 0)
    dd.text((10+pad[0]-b[0],10+pad[1]-b[1]),text,font=f,fill=tc)
    return im.rotate(rot,resample=Image.BICUBIC,expand=True)
tag=pill(CFG["etiqueta"],(AB,34),rot=2.5)
handle=pill("@thiago.massicano",(PB,34),fill=(255,255,255),tc=(15,15,15),outline=(15,15,15))
# bubbles
def bubble(lines):
    fN=ImageFont.truetype(PB,60); fH=ImageFont.truetype(AB,66)
    rows=[]
    for t,hl in lines:
        f=fH if hl else fN; b=f.getbbox(t); rows.append((t,hl,f,b,b[2]-b[0],b[3]-b[1]))
    bw=max(r[4]+(60 if r[1] else 0) for r in rows)+110
    gap=22; bh=sum(r[5]+(34 if r[1] else 0) for r in rows)+gap*(len(rows)-1)+100
    tail=90
    im=Image.new('RGBA',(bw+40,bh+tail+40),(0,0,0,0)); dd=ImageDraw.Draw(im)
    ox,oy=20,20
    # shadow
    sh=Image.new('RGBA',im.size,(0,0,0,0)); sd=ImageDraw.Draw(sh)
    sd.rounded_rectangle((ox+12,oy+14,ox+bw+12,oy+bh+14),radius=60,fill=(0,0,0,255))
    sd.polygon([(ox+bw*0.42+12,oy+bh-5+14),(ox+bw*0.58+12,oy+bh-5+14),(ox+bw*0.47+12,oy+bh+tail+14)],fill=(0,0,0,255))
    im.alpha_composite(sh)
    dd.rounded_rectangle((ox,oy,ox+bw,oy+bh),radius=60,fill=(255,255,255),outline=(15,15,15),width=9)
    dd.polygon([(ox+bw*0.42,oy+bh-5),(ox+bw*0.58,oy+bh-5),(ox+bw*0.47,oy+bh+tail)],fill=(255,255,255),outline=None)
    dd.line([(ox+bw*0.42,oy+bh-2),(ox+bw*0.47,oy+bh+tail),(ox+bw*0.58,oy+bh-2)],fill=(15,15,15),width=9,joint='curve')
    y=oy+50
    for t,hl,f,b,w,h in rows:
        if hl:
            x0=ox+(bw-w-60)/2
            dd.rounded_rectangle((x0,y,x0+w+60,y+h+34),radius=18,fill=(15,15,15))
            dd.text((x0+30-b[0],y+17-b[1]),t,font=f,fill=(255,255,255)); y+=h+34+gap
        else:
            dd.text((ox+(bw-w)/2-b[0],y-b[1]),t,font=f,fill=(15,15,15)); y+=h+gap
    if im.width>1000:
        r=1000/im.width; im=im.resize((1000,int(im.height*r)),Image.LANCZOS)
    return im
# legendas (texto falado), embaixo, acima da faixa coberta pela interface do Instagram
def legenda_img(texto, maxw=860):
    f = ImageFont.truetype(PB, 52); ws = texto.split(); linhas = ['']
    for w in ws:
        c = (linhas[-1] + ' ' + w).strip()
        if linhas[-1] and f.getbbox(c)[2] > maxw: linhas.append(w)
        else: linhas[-1] = c
    if len(linhas) == 2 and len(linhas[1].split()) == 1 and len(linhas[0].split()) > 2:   # equilibra as linhas
        p0 = linhas[0].split(); linhas = [' '.join(p0[:-1]), p0[-1] + ' ' + linhas[1]]
    lh = 66; larg = max(f.getbbox(l)[2] - f.getbbox(l)[0] for l in linhas)
    bw, bh = larg + 64, lh * len(linhas) + 30
    im = Image.new('RGBA', (bw + 20, bh + 20), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle((10, 10, 10 + bw, 10 + bh), radius=26, fill=(12, 12, 12), outline=(255, 255, 255), width=5)
    for i, l in enumerate(linhas):
        bb = f.getbbox(l); x = 10 + (bw - (bb[2] - bb[0])) / 2 - bb[0]
        dd.text((x, 10 + 15 + i * lh + (lh - 52) / 2 - bb[1] + 4), l, font=f, fill=(255, 255, 255))
    return im
LEG = [(l['inicio'], l['fim'], legenda_img(l['texto'])) for l in CFG.get('legendas', [])]
LEG_Y = CFG.get('legenda_y', 1530)
BUB=[bubble(s[2]) for s in SCENES]
ROT=[-2.5,2.5,-2,2]
def bookmark(t):
    im=Image.new('RGBA',(150,190),(0,0,0,0)); dd=ImageDraw.Draw(im)
    dd.polygon([(20,15),(130,15),(130,175),(75,130),(20,175)],fill=(15,15,15))
    dd.polygon([(36,30),(114,30),(114,145),(75,112),(36,145)],fill=(255,255,255))
    return im
BM=bookmark(0)
def frame(t):
    fr=bg.copy().convert('RGBA')
    # tag
    fr.alpha_composite(tag,((W-tag.width)//2,70))
    # sticker
    e=ease_back(t/0.5)
    talk=0.03*ENV[min(len(ENV)-1,int(t*30))]
    sc=(0.6+0.4*e)*(1+talk)
    rot=1.6*math.sin(t*1.7)+(1-min(1,t/0.5))*-8
    s=sticker.resize((max(1,int(sticker.width*sc)),max(1,int(sticker.height*sc))),Image.BILINEAR).rotate(rot,resample=Image.BICUBIC,expand=True)
    by=6*math.sin(t*2.3)
    cx,bottom=W//2,1800
    fr.alpha_composite(s,(int(cx-s.width/2),int(bottom-s.height+by+ (s.height-sticker.height*sc)/2)))
    # bubble
    for i,(a,b,_) in enumerate(SCENES):
        if a<=t<b:
            k=ease_back((t-a)/0.38)
            out=max(0,min(1,(b-t)/0.18)) if i<len(SCENES)-1 else 1
            k=k*out
            if k<=0.02: break
            bb=BUB[i]; wob=1.5*math.sin((t-a)*3.2)
            bs=bb.resize((max(1,int(bb.width*k)),max(1,int(bb.height*k))),Image.BILINEAR).rotate(ROT[i]+wob,resample=Image.BICUBIC,expand=True)
            fr.alpha_composite(bs,(int(W/2-bs.width/2),int(560-bs.height/2)))
            if i==3 and t>a+0.5:
                kb=ease_back((t-a-0.5)/0.35); bj=10*abs(math.sin((t-a)*5))
                bm=BM.resize((max(1,int(BM.width*kb)),max(1,int(BM.height*kb)))).rotate(-12,expand=True,resample=Image.BICUBIC)
                fr.alpha_composite(bm,(880,int(760-bj)))
    for a, b, im in LEG:
        if a <= t < b:
            k = min(1, 0.85 + 0.15 * (t - a) / 0.12)
            li = im if k >= 1 else im.resize((int(im.width * k), int(im.height * k)), Image.BILINEAR)
            fr.alpha_composite(li, (int(W / 2 - li.width / 2), int(LEG_Y - li.height / 2)))
            break
    fr.alpha_composite(handle,((W-handle.width)//2,1815))
    return fr.convert('RGB')
if len(sys.argv)>2:
    for tt in sys.argv[2:]:
        frame(float(tt)).save(f'{os.path.dirname(OUT)}/check_{tt}.jpg',quality=88)
    sys.exit()
dur=SCENES[-1][1]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',OUT+'.tmp.mp4'],stdin=subprocess.PIPE)
for n in range(int(dur*FPS)):
    p.stdin.write(frame(n/FPS).tobytes())
p.stdin.close(); p.wait()
if p.returncode==0: os.replace(OUT+'.tmp.mp4',OUT)
print('rc',p.returncode)
