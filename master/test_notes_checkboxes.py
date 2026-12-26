#!/usr/bin/env python3
"""Native GTK3 checkbox rendering test. Run with xvfb-run; no PyGObject required."""
import ctypes as C, ast, os, sys
from pathlib import Path
if not os.environ.get("DISPLAY"):
    raise SystemExit("No X display; run under xvfb-run -a")
tseries='--tseries' in sys.argv
css_name='TSERIES_CSS' if tseries else 'CSS'
p=Path(__file__).resolve().parents[1]/"scripts/sandline-notes.py"; tree=ast.parse(p.read_text()); css=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==css_name for t in n.targets))
if '--global' in sys.argv:
    css=(p.parents[1]/'themes/swirldesk-sandline/gtk/gtk-3.css').read_text()
P=C.c_void_p; I=C.c_int; S=C.c_char_p
k=C.CDLL('libgtk-3.so.0'); g=C.CDLL('libgdk-3.so.0'); pix=C.CDLL('libgdk_pixbuf-2.0.so.0'); gl=C.CDLL('libgobject-2.0.so.0')
def bind(lib,n,r,*a):
 f=getattr(lib,n);f.restype=r;f.argtypes=list(a);return f
bind(k,'gtk_init',None,P,P)(None,None)
win=bind(k,'gtk_window_new',P,I)(0); bind(k,'gtk_window_set_default_size',None,P,I,I)(win,320,180)
ctx=bind(k,'gtk_widget_get_style_context',P,P)(win);bind(k,'gtk_style_context_add_class',None,P,S)(ctx,b'tseries-notes' if tseries else b'sand-notes')
provider=bind(k,'gtk_css_provider_new',P)(); err=P(); ret=bind(k,'gtk_css_provider_load_from_data',I,P,S,C.c_ssize_t,C.POINTER(P))(provider,css.encode(),-1,C.byref(err)); assert ret and not err.value, 'GTK CSS parse failed'
sc=bind(g,'gdk_screen_get_default',P)();bind(k,'gtk_style_context_add_provider_for_screen',None,P,P,C.c_uint)(sc,provider,610)
box=bind(k,'gtk_box_new',P,I,I)(1,10);bind(k,'gtk_container_set_border_width',None,P,C.c_uint)(box,16);bind(k,'gtk_container_add',None,P,P)(win,box)
for name,active,sensitive in [(b'Offen',0,1),(b'Erledigt',1,1),(b'Deaktiviert',1,0)]:
 b=bind(k,'gtk_check_button_new_with_label',P,S)(name);bind(k,'gtk_toggle_button_set_active',None,P,I)(b,active);bind(k,'gtk_widget_set_sensitive',None,P,I)(b,sensitive);bind(k,'gtk_box_pack_start',None,P,P,I,I,C.c_uint)(box,b,0,0,0)
bind(k,'gtk_widget_show_all',None,P)(win)
import time
pending=bind(k,'gtk_events_pending',I); iterate=bind(k,'gtk_main_iteration',I)
for _ in range(25):
 while pending(): iterate()
 time.sleep(.025)
w=bind(k,'gtk_widget_get_window',P,P)(win);pb=bind(g,'gdk_pixbuf_get_from_window',P,P,I,I,I,I)(w,0,0,320,180);assert pb
# Inspect actual GTK-rendered pixels in the checkbox column, not merely CSS text.
stride=bind(pix,'gdk_pixbuf_get_rowstride',I,P)(pb)
channels=bind(pix,'gdk_pixbuf_get_n_channels',I,P)(pb)
raw=bind(pix,'gdk_pixbuf_get_pixels',P,P)(pb)
assert channels in (3,4)
buf=C.string_at(raw,stride*179+320*channels)
def color_count(rgb,x0,x1,y0,y1):
 return sum(buf[y*stride+x*channels:y*stride+x*channels+3]==bytes(rgb) for y in range(y0,y1) for x in range(x0,x1))
if tseries:
 assert color_count((140,37,44),0,40,0,45)>10, 'unchecked border not red'
 assert color_count((140,37,44),0,40,40,75)>60, 'checked fill not red'
 assert color_count((255,255,255),0,40,40,75)>3, 'white check mark missing'
 assert color_count((85,87,91),0,40,75,115)>40, 'disabled fill not gray'
 print('PASS: native GTK3 T-SERIES unchecked border, red fill, white check and disabled fill rendered')
else:
 assert color_count((166,138,100),0,40,0,45)>10, 'unchecked border not coyote'
 assert color_count((210,180,140),0,40,40,75)>60, 'checked fill not sand'
 assert color_count((34,35,33),0,40,40,75)>3, 'dark check mark missing'
 assert color_count((113,103,91),0,40,75,115)>40, 'disabled fill not muted'
 print('PASS: native GTK3 checkbox CSS parses; unchecked border, sand fill, dark check and disabled fill rendered')
