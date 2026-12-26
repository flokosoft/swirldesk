#!/usr/bin/env python3
"""Build original XCursor assets (Pillow needed only for development)."""
from pathlib import Path
import struct, math
from PIL import Image, ImageDraw
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'themes/swirldesk-sandline/cursors/SwirlDesk-Sandline-Cursors/cursors'
SIZES=(24,32,48)
FILL='#d2b48c'; OUTLINE='#292723'; SPINNER_IDLE='#796a57'
# Coordinates are on a 32x32 design grid. Hotspots use the same grid.
ALIASES={
 'left_ptr':('default','arrow','top_left_arrow'),
 'hand2':('pointer','hand1'), 'xterm':('text',),
 'crosshair':('cross','tcross','cell','diamond_cross','cross_reverse'),
 'ew-resize':('col-resize','sb_h_double_arrow','e-resize','w-resize','left_side','right_side'),
 'ns-resize':('row-resize','sb_v_double_arrow','n-resize','s-resize','top_side','bottom_side'),
 'nwse-resize':('nw-resize','se-resize','top_left_corner','bottom_right_corner','fd_double_arrow'),
 'nesw-resize':('ne-resize','sw-resize','top_right_corner','bottom_left_corner','bd_double_arrow'),
 'move':('fleur','all-scroll','all-resize','dnd-move'),
 'wait':('watch',), 'progress':('left_ptr_watch',),
 'not-allowed':('no-drop','dnd-no-drop'),
 'grab':('openhand',), 'grabbing':('closedhand',),
}
HOT={k:(16,16) for k in ALIASES}; HOT.update(left_ptr=(4,3),hand2=(12,3),progress=(4,3))

def draw_cursor(name,size,frame):
    n=256; f=n/32; im=Image.new('RGBA',(n,n)); d=ImageDraw.Draw(im)
    def poly(pts):
        p=[(round(x*f),round(y*f)) for x,y in pts]; d.polygon(p,fill=FILL);d.line(p+[p[0]],fill=OUTLINE,width=round(1.7*f),joint='curve')
    def line(pts,w=2):
        p=[(round(x*f),round(y*f)) for x,y in pts]
        d.line(p,fill=OUTLINE,width=round((w+2)*f),joint='curve');d.line(p,fill=FILL,width=round(w*f),joint='curve')
    def arrow(a):
        ca,sa=math.cos(a),math.sin(a)
        poly([(16+x*ca-y*sa,16+x*sa+y*ca) for x,y in [(-12,0),(-5,-6),(-5,-2),(5,-2),(5,-6),(12,0),(5,6),(5,2),(-5,2),(-5,6)]])
    def spinner(cx,cy,r):
        for i in range(8):
            a=i*math.pi/4; x=cx+r*math.cos(a);y=cy+r*math.sin(a); rr=1.5
            col=FILL if (i-frame)%8<3 else SPINNER_IDLE
            d.ellipse(((x-rr)*f,(y-rr)*f,(x+rr)*f,(y+rr)*f),fill=col,outline=OUTLINE,width=round(.55*f))
    if name in ('left_ptr','progress'):
        poly([(4,3),(4,24),(10,18),(15,29),(19,27),(14,17),(23,17)])
        if name=='progress': spinner(24,25,5)
    elif name=='hand2':
        poly([(12,3),(15,3),(16,15),(18,11),(21,12),(22,15),(25,13),(27,16),(28,22),(24,29),(12,29),(5,18),(7,15),(12,20)])
    elif name=='xterm':
        line([(9,4),(23,4)]);line([(16,4),(16,28)]);line([(9,28),(23,28)])
    elif name=='crosshair':
        for pts in [[(16,3),(16,12)],[(16,20),(16,29)],[(3,16),(12,16)],[(20,16),(29,16)]]:line(pts)
    elif name in ('ew-resize','ns-resize','nwse-resize','nesw-resize'):
        arrow({'ew-resize':0,'ns-resize':math.pi/2,'nwse-resize':math.pi/4,'nesw-resize':-math.pi/4}[name])
    elif name=='move':
        poly([(16,2),(22,9),(18,9),(18,14),(23,14),(23,10),(30,16),(23,22),(23,18),(18,18),(18,23),(22,23),(16,30),(10,23),(14,23),(14,18),(9,18),(9,22),(2,16),(9,10),(9,14),(14,14),(14,9),(10,9)])
    elif name=='wait': spinner(16,16,10)
    elif name=='not-allowed':
        d.ellipse((4*f,4*f,28*f,28*f),outline=OUTLINE,width=round(5*f));d.ellipse((4.8*f,4.8*f,27.2*f,27.2*f),outline=FILL,width=round(2.5*f));line([(9,9),(23,23)])
    elif name in ('grab','grabbing'):
        if name=='grab': poly([(7,12),(10,11),(12,17),(12,5),(15,4),(17,14),(18,5),(21,6),(22,15),(24,9),(27,11),(27,23),(23,29),(12,29),(6,20)])
        else: poly([(7,14),(11,11),(15,13),(16,10),(20,10),(22,13),(25,12),(28,16),(26,24),(22,29),(12,29),(6,21)])
    return im.resize((size,size),Image.Resampling.LANCZOS)

def write_cursor(name):
    frames=range(8) if name in ('wait','progress') else range(1)
    chunks=[]
    for size in SIZES:
        for frame in frames:
            im=draw_cursor(name,size,frame); x,y=HOT[name]
            # Xcursor uses little-endian premultiplied ARGB pixels.
            pixels=b''.join(bytes(((b*a+127)//255,(g*a+127)//255,(r*a+127)//255,a)) for r,g,b,a in im.getdata())
            chunk=struct.pack('<9I',36,0xfffd0002,size,1,size,size,round(x*size/32),round(y*size/32),90 if len(frames)>1 else 0)+pixels
            chunks.append((size,chunk))
    offset=16+12*len(chunks); toc=[]
    for size,chunk in chunks: toc.append(struct.pack('<3I',0xfffd0002,size,offset));offset+=len(chunk)
    (OUT/name).write_bytes(b'Xcur'+struct.pack('<3I',16,0x10000,len(chunks))+b''.join(toc)+b''.join(c for _,c in chunks))

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True)
    for name,aliases in ALIASES.items():
        write_cursor(name)
        for alias in aliases:
            target=OUT/alias;target.unlink(missing_ok=True);target.symlink_to(name)
