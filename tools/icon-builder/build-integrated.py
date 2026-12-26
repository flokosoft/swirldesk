#!/usr/bin/env python3
"""Generate the unified icon trees with standard SwirlDesk theme names.
Never regenerate a live installation directly: use an empty staging directory.
"""
import argparse
import json
from pathlib import Path
from build import PALETTES,CONTEXT,registry,svg,index
# Original MATRIX applications lookup paths remain available, with identical
# content to their new Status aliases. No historical icon name is removed.
MATRIX_DUPLICATES=("signal-tray","signal-tray-icon","bitwarden-tray")

def standard_index(theme):
    return (index(theme)
            .replace("Name=SwirlDesk Icons Pilot ", "Name=SwirlDesk ")
            .replace("Comment=SwirlDesk 1.6.0 test.1, private local pilot",
                     "Comment=SwirlDesk Unified Icons 1.6.0")
            .replace(f"Inherits=SwirlDesk-{theme},", "Inherits=")
            .replace("MinSize=16", "MinSize=8"))

def build(dest):
    if dest.exists():raise FileExistsError(dest)
    dest.mkdir(parents=True)
    names=registry()
    overlays=json.loads(Path(__file__).with_name("status-overlays.json").read_text())
    accents={'FIELD': '#b3a06d', 'MATRIX': '#42ff88', 'DEBIAN': '#d70a53', 'GRAPHITE': '#aab2c0', 'SANDLINE': '#d2b48c', 'T-SERIES': '#d32f2f'}
    for theme in PALETTES:
        folder="tseries" if theme=="T-SERIES" else theme.lower()
        root=dest/f"swirldesk-{folder}"/"icons"/f"SwirlDesk-{theme}"
        root.mkdir(parents=True)
        (root/"index.theme").write_text(standard_index(theme))
        for ctx in CONTEXT:(root/"scalable"/ctx).mkdir(parents=True)
        for name,(ctx,glyph) in names.items():
            (root/"scalable"/ctx/(name+".svg")).write_text(svg(theme,name,glyph))
        if theme=="MATRIX":
            for name in MATRIX_DUPLICATES:
                ctx,glyph=names[name]
                (root/"scalable"/"apps"/(name+".svg")).write_text(svg(theme,name,glyph))
        for name, template in overlays.items():
            (root/"scalable"/"status"/name).write_text(template.replace("@ACCENT@",accents[theme]))
    print(f"{len(names)} names x {len(PALETTES)} themes, plus {len(MATRIX_DUPLICATES)} legacy path aliases")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("destination",type=Path)
    build(p.parse_args().destination)
