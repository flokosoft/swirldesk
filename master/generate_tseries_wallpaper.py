#!/usr/bin/env python3
"""Original SwirlDesk matte polymer panel artwork. Optional build tool, not a runtime dependency."""
from pathlib import Path
import numpy as np
from PIL import Image

root = Path(__file__).resolve().parents[1]
w,h=2560,1440
y,x=np.ogrid[:h,:w]
rng=np.random.default_rng(20261210)
# Diagonal panel edges, slightly lit from upper left; no logos or external texture.
u=y+0.57*x
phase=(u+70)%460
edge=5*np.exp(-((phase-10)/11)**2)-11*np.exp(-((phase-448)/12)**2)
ambient=23+4*(1-x/w)-6*(y/h)-4*((x/w-.5)**2+(y/h-.5)**2)
texture=rng.normal(0,1.8,(h,w))+0.55*np.sin(x*1.7+y*2.1)
shade=ambient+edge+texture+3*np.cos(np.floor((u+70)/460)*2.1)
canvas=np.stack([shade*.99,shade,shade*1.035],axis=-1)
# Thin red physical inlay, mostly in the lower-right corner.
line=u-2090
stripe=np.clip(1-np.abs(line-4)/8,0,1)*np.clip((x-1180)/240,0,1)
red=np.stack([154+texture*4,25+texture,28+texture],axis=-1)
canvas=canvas*(1-stripe[...,None])+red*stripe[...,None]
output=root/'wallpapers/TSeries/graphite-inlay.jpg';output.parent.mkdir(parents=True,exist_ok=True)
Image.fromarray(np.uint8(np.clip(canvas,0,255))).save(output,quality=95,subsampling=0,optimize=True)
