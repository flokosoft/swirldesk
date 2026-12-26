#!/usr/bin/env python3
"""Original procedural public-edition artwork. Build only: Pillow and NumPy."""
from pathlib import Path
import math, hashlib, wave
import numpy as np
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[2]
def output(p,im,size):
    dst=ROOT/p;dst.parent.mkdir(parents=True,exist_ok=True)
    im=im.resize(size,Image.Resampling.LANCZOS)
    if dst.suffix=='.jpg':im.save(dst,quality=91,subsampling=0,optimize=True)
    else:im.save(dst,optimize=True)
def canvas(w,h,kind,variant):
    y,x=np.mgrid[0:h,0:w];x=x/w;y=y/h
    seed=int.from_bytes(hashlib.sha256(variant.encode()).digest()[:4],'big')
    rng=np.random.default_rng(seed)
    grain=rng.normal(0,.60,(h,w))
    if kind=='field':
        colors={'minimal':(21,27,22),'aor1':(45,42,30),'multicam':(31,40,29)}
        c=np.array(colors[variant])
        z=3*np.sin(x*5.8+y*2.9)+1.8*np.cos(y*7-x*4)+.7*np.sin(x*17+y*11)
        lines=np.exp(-((np.sin(z*4.8))/.095)**2)
        l=3*np.sin(z)+lines*10+grain-6*((x-.5)**2+(y-.5)**2)
        arr=c+l[...,None]
    elif kind=='code':
        arr=np.zeros((h,w,3))+[4,10,7]+grain[...,None]
        im=Image.fromarray(np.uint8(np.clip(arr,0,255)));draw=ImageDraw.Draw(im)
        for cx in range(13,w,23):
            start=rng.integers(-20,h); n=rng.integers(6,23)
            for i in range(n):
                yy=start+i*17
                if 0<=yy<h:
                    g=int(25+45*(i+1)/n)
                    draw.text((cx,yy),str(rng.integers(0,10)),fill=(g//5,g,g//2))
        return im
    else:
        light='Light' in variant; nord='nord' in variant
        colors=([(214,225,230),(173,194,207),(140,167,184),(97,132,153)] if light else [(21,26,34),(32,43,55),(45,60,74),(57,74,89)]) if nord else ([(229,225,223),(204,195,198),(173,159,168),(145,130,148)] if light else [(22,18,26),(39,29,43),(58,38,53),(79,49,66)])
        if 'color' in variant: colors=[(18,30,40),(33,75,82),(61,105,107),(142,133,100)]
        phase=(seed%53)/100
        waves=y+.09*np.sin(x*5.6+phase*6)+.025*np.sin(x*10+phase)
        arr=np.zeros((h,w,3))+colors[0]
        for i,col in enumerate(colors[1:]):
            line=.32+i*.20+phase*.10
            a=np.clip((waves-line)*200,0,1)
            arr=arr*(1-a[...,None])+np.array(col)*a[...,None]
        arr+=grain[...,None]-8*((x-.5)**2+(y-.5)**2)[...,None]
    return Image.fromarray(np.uint8(np.clip(arr,0,255)))
def emblem(n,tseries=False):
    im=Image.new('RGBA',(n,n));d=ImageDraw.Draw(im);c=n/2
    # Bespoke three swept arcs, distinct from any manufacturer wordmark.
    for j in range(3):
        pts=[]; a0=j*2*math.pi/3
        for i in range(121):
            t=i/120;a=a0+t*1.65;r=n*(.13+.28*t)
            pts.append((c+math.cos(a)*r,c+math.sin(a)*r))
        color=([(210,216,220,255),(150,156,161,255),(216,58,61,255)] if tseries else [(115,155,182,255),(185,192,201,255),(218,137,123,255)])[j]
        d.line(pts,fill=color,width=round(n*.052),joint='curve')
        for px,py in (pts[0],pts[-1]):
            r=n*.026;d.ellipse((px-r,py-r,px+r,py+r),fill=color)
    return im
for variant in ('minimal','aor1','multicam'):
    im=canvas(1280,800,'field',variant)
    for w,h in ((1920,1200),(2560,1600)):
        name=f'field-topo-{variant}'+('-ghost' if variant!='minimal' else '')+f'-{w}x{h}.png'
        output(Path('wallpapers/SwirlDeskFIELD')/name,im,(w,h))
output(Path('themes/swirldesk-field/hyprlock/field-background.png'),canvas(1280,800,'field','aor1'),(1920,1200))
for folder in ('WaveWNord','WaveWoNord'):
    for path in sorted((ROOT/'wallpapers'/folder).glob('*.jpg')):
        output(path.relative_to(ROOT),canvas(1280,720,'wave',path.stem),(1920,1080) if 'HD' in path.stem else (3840,2160))
output(Path('themes/swirldesk-matrix/wallpapers/matrix-code.png'),canvas(1280,800,'code','code'),(2560,1600))
output(Path('assets/swirldesk.png'),emblem(1254),(1254,1254))
output(Path('themes/swirldesk-tseries/fastfetch/industrial.png'),emblem(1120,True),(1120,1120))
# One short non-musical notification pulse; no recording or external material.
rate=24000;t=np.arange(int(rate*.24))/rate; env=np.minimum(t/.015,1)*np.exp(-t*18)*np.clip((.24-t)/.03,0,1)
samples=np.int16(np.sin(2*np.pi*580*t)*env*5500)
with wave.open(str(ROOT/'themes/swirldesk-matrix/session/digital/connect.wav'),'wb') as f:
    f.setnchannels(1);f.setsampwidth(2);f.setframerate(rate);f.writeframes(samples.astype('<i2').tobytes())
