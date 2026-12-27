#!/usr/bin/env python3
"""Build original SwirlDesk pilot SVGs, preview gallery and digest manifest."""
import argparse
import hashlib
import html
import json
import re
from pathlib import Path
from glyphs import GLYPHS

HERE=Path(__file__).resolve().parent
# bg, surface, edge, accent, foreground, radius, stroke
PALETTES={
 "FIELD": ("#0b0d0a","#1b1e16","#505846","#b3a06d","#d9d3c3",2,1.65),
 "MATRIX": ("#030805","#09140d","#254b33","#42ff88","#b6e4c4",1,1.55),
 "DEBIAN": ("#151116","#30212b","#694054","#ff4f8b","#f4e8ef",7,1.65),
 "GRAPHITE": ("#1f2228","#303946","#495367","#7aa2f7","#dce0e8",6,1.65),
 "SANDLINE": ("#272825","#35352f","#78634b","#d2b48c","#e8e4da",5,1.65),
 "T-SERIES": ("#141516","#25272b","#55575b","#ff7777","#e6e6e6",2,1.65),
 "FLIGHTDECK": ("#161f2a","#263647","#506577","#55dde5","#ecf3f6",4,1.65)
}
CONTEXT={"apps":"Applications","places":"Places","devices":"Devices","mimetypes":"MimeTypes","actions":"Actions","status":"Status"}
SAFE=re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.+@-]{0,179}$")
FOLDER_BADGES={
 "folder-home":"M13 16l3-3 3 3v3h-6z","user-home":"M13 16l3-3 3 3v3h-6z",
 "folder-documents":"M13 13h5v6h-5zm1 2h3m-3 2h3",
 "folder-download":"M16 12v5m-2-2 2 2 2-2m-5 4h6",
 "folder-downloads":"M16 12v5m-2-2 2 2 2-2m-5 4h6",
 "folder-music":"M16 18v-5l3-1v5m-6 2 3-1m0 0v1m0-1h-2",
 "folder-pictures":"M13 13h6v6h-6zm0 5 2-2 1 1 2-2 1 3",
 "folder-videos":"M13 13h6v6h-6zm2 1 3 2-3 2z",
 "folder-desktop":"M13 13h6v4h-6zm3 4v2m-2 0h4","user-desktop":"M13 13h6v4h-6zm3 4v2m-2 0h4",
 "folder-publicshare":"M13 15l3-2 3 2m-3-2v6m-3 0h6",
 "folder-templates":"M13 13h6v6h-6zm2 0v6m-2-3h6",
 "folder-remote":"M13 16h6m-4-2-2 2 2 2m2-4 2 2-2 2",
}
SAMPLES=[
 ("Firefox ESR","firefox-esr"),("Chromium","chromium"),("Bitwarden","bitwarden"),("Signal","signal-desktop"),("SONE","sone"),("TIDAL","com.mastermindzh.tidal-hifi"),("Thunar","org.xfce.thunar"),("Kitty","kitty"),("CLion","jetbrains-clion"),("PhpStorm","jetbrains-phpstorm"),("PyCharm","jetbrains-pycharm"),("Rider","jetbrains-rider"),("Nextcloud","Nextcloud"),("WinBox / RustDesk","network-workgroup"),("Virt Manager","virt-manager"),("Mumble","mumble"),("Office","onlyoffice-desktopeditors"),("Obsidian","obsidian"),("PDF","application-pdf"),("Spreadsheet","x-office-spreadsheet"),("Archive","application-zip"),("Music folder","folder-music"),("Network","network-wireless"),("Screenshot","spectacle")
]
def registry():
    out={}
    for f in ("catalog.json","local-aliases.json"):
        for context, groups in json.loads((HERE/f).read_text()).items():
            if context not in CONTEXT:raise ValueError(context)
            for glyph, names in groups.items():
                if glyph not in GLYPHS:raise ValueError(glyph)
                for name in names:
                    if not SAFE.fullmatch(name):raise ValueError(name)
                    if name in out and out[name]!=(context,glyph):raise ValueError("Duplicate icon: "+name)
                    out[name]=(context,glyph)
    return dict(sorted(out.items()))

def svg(theme,name,glyph):
    bg,surface,edge,accent,fg,radius,width=PALETTES[theme]
    symbolic=name.endswith("-symbolic")
    if symbolic:
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 32 32"><g transform="translate(4 4)" fill="none" stroke="#2e3436" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[glyph]}</g></svg>\n'
    # Transparent outside the plate; no embedded fonts, images, JS or external links.
    plate=f'<rect x="1.5" y="1.5" width="29" height="29" rx="{radius}" fill="{surface}" stroke="{edge}" stroke-width="1"/>'
    if theme=="MATRIX":
        plate=f'<rect x="1.5" y="1.5" width="29" height="29" rx="1" fill="{surface}" stroke="{edge}" stroke-width=".7"/>'
    if theme=="T-SERIES":mark=f'<circle cx="27" cy="5" r="1.3" fill="{accent}"/>'
    elif theme in ("FIELD","MATRIX"):mark=f'<path d="M3 7V3h5m21 22v4h-5" fill="none" stroke="{accent}" stroke-width=".9"/>'
    else:mark=f'<path d="M11 29h10" stroke="{accent}" stroke-width="1.1" stroke-linecap="round"/>'
    detail=""
    if name in FOLDER_BADGES:
        detail=f'<g transform="translate(4 4)" stroke="{fg}" stroke-width="1.15" fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{FOLDER_BADGES[name]}"/></g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 32 32">{plate}{mark}<g transform="translate(4 4)" fill="none" stroke="{accent}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[glyph]}</g>{detail}</svg>\n'

def index(theme):
    dirs=",".join("scalable/"+c for c in CONTEXT)
    s=f"[Icon Theme]\nName=SwirlDesk Icons Pilot {theme}\nComment=SwirlDesk 1.6.0 test.1, private local pilot\nInherits=SwirlDesk-{theme},Papirus-Dark,Papirus,Adwaita,hicolor\nDirectories={dirs}\n"
    for context,label in CONTEXT.items():
        s+=f"\n[scalable/{context}]\nSize=48\nMinSize=16\nMaxSize=512\nType=Scalable\nContext={label}\n"
    return s

def build(dest):
    if dest.exists():raise FileExistsError(dest)
    dest.mkdir(parents=True)
    names=registry()
    for theme in PALETTES:
        root=dest/("SwirlDesk-IconsPilot-"+theme);root.mkdir()
        (root/"index.theme").write_text(index(theme))
        for context in CONTEXT:(root/"scalable"/context).mkdir(parents=True)
        for name,(context,glyph) in names.items():
            (root/"scalable"/context/(name+".svg")).write_text(svg(theme,name,glyph))
    return names

def make_gallery(path,names):
    # All actual SVGs rendered as inline artwork; no internet or active scripts.
    rows=[]
    for theme,(bg,surface,edge,accent,fg,*_) in PALETTES.items():
        items=[]
        ordered=SAMPLES + [(n,n) for n in names if n not in {k for _,k in SAMPLES}]
        for label,name in ordered:
            context,glyph=names[name]
            items.append(f'<figure>{svg(theme,name,glyph)}<figcaption>{html.escape(label)}</figcaption></figure>')
        rows.append(f'<section id="{theme}" style="--bg:{bg};--fg:{fg};--accent:{accent}"><h2>{theme}</h2><div class="grid">'+"".join(items)+"</div></section>")
    nav=" ".join(f'<a href="#{t}">{t}</a>' for t in PALETTES)
    path.write_text('<!DOCTYPE html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>SwirlDesk Icon Pilot</title><style>body{margin:0;background:#111;color:#ddd;font:14px system-ui}header{padding:24px}nav{display:flex;gap:12px;flex-wrap:wrap}a{color:#ddd}section{margin:12px;padding:20px;background:var(--bg);color:var(--fg);border:1px solid var(--accent);border-radius:8px}h2{color:var(--accent);margin-top:0}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(116px,1fr));gap:10px}figure{padding:10px 4px;margin:0;text-align:center;min-height:84px}svg{width:48px;height:48px}figcaption{overflow-wrap:anywhere;font-size:12px;line-height:1.4}</style><header><h1>SwirlDesk · Icon Pilot</h1><p>1.7.0 · generierte SVG-Vorschau · sieben Farbprofile</p><nav>'+nav+'</nav></header>'+"".join(rows)+'</html>',encoding="utf-8")

def main():
    p=argparse.ArgumentParser();p.add_argument("--dest",type=Path,default=HERE/"themes");p.add_argument("--gallery",type=Path,default=HERE/"preview.html")
    args=p.parse_args()
    if args.gallery.exists():raise FileExistsError(args.gallery)
    names=build(args.dest);make_gallery(args.gallery,names)
    print(f"Built {len(names)} icon names x {len(PALETTES)} themes = {len(names)*len(PALETTES)} SVG files")
if __name__=="__main__":main()
