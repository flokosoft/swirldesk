#!/usr/bin/env python3
"""Original FLIGHTDECK wing. Both outputs derive from the same stroke geometry."""
import math
import argparse
from pathlib import Path
lines=[
    (1,[(12,126),(46,92),(87,49),(139,33),(226,8)]),
    (1,[(47,96),(76,77),(185,49),(170,65),(85,88)]),
    (2,[(9,130),(34,111),(146,83),(129,98),(42,119)])
]
col={1:'#69e2e8',2:'#dcecf2'}

def wing_svg():
    paths=[]
    for color,pts in lines:
        d='M'+' L'.join(f'{x} {y}' for x,y in pts)
        paths.append(f'<path d="{d}" stroke="{col[color]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    result='<svg xmlns="http://www.w3.org/2000/svg" width="240" height="140" viewBox="0 0 240 140">\n  '+'\n  '.join(paths)+'\n</svg>\n'
    return result

def wing_text():
    W,H=56,32
    mat=[[0]*W for _ in range(H)]
    for color,pts in lines:
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            n=max(1,int(math.hypot((x1-x0)*W/240,(y1-y0)*H/140)*5))
            for i in range(n+1):
                t=i/n;x=round((x0+(x1-x0)*t)*(W-1)/240);y=round((y0+(y1-y0)*t)*(H-1)/140)
                mat[y][x]=color
    bits=((1,8),(2,16),(4,32),(64,128))
    out=[]
    for y in range(0,H,4):
        row='';last=None
        for x in range(0,W,2):
            active=[(mat[y+dy][x+dx],bits[dy][dx]) for dy in range(4) for dx in range(2) if mat[y+dy][x+dx]]
            if not active:row+=' ';continue
            color=max(c for c,b in active)
            if color!=last:row+=f'${color}';last=color
            row+=chr(0x2800+sum(b for c,b in active))
        out.append(row.rstrip())
    return '\n'.join(out)+'\n'

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('destination',type=Path);d=a.parse_args().destination
    d.mkdir(parents=True,exist_ok=False)
    (d/'swirldesk-flightdeck.svg').write_text(wing_svg())
    (d/'wing.txt').write_text(wing_text())
