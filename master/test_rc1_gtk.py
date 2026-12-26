#!/usr/bin/env python3
"""Parse shipped GTK3 styles with the native GTK parser under Xvfb; no desktop writes."""
import ast, ctypes as C, os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
assert os.environ.get('DISPLAY'), 'run via xvfb-run'
P=C.c_void_p; S=C.c_char_p
k=C.CDLL('libgtk-3.so.0'); g=C.CDLL('libgobject-2.0.so.0')
def bind(lib,n,r,*a):
 f=getattr(lib,n); f.restype=r; f.argtypes=list(a); return f
bind(k,'gtk_init',None,P,P)(None,None)
new=bind(k,'gtk_css_provider_new',P)
load=bind(k,'gtk_css_provider_load_from_data',C.c_int,P,S,C.c_ssize_t,C.POINTER(P))
unref=bind(g,'g_object_unref',None,P)
paths=sorted(ROOT.glob('themes/*/gtk/gtk-3.css'))
for p in paths:
 provider=new(); err=P(); assert load(provider,p.read_bytes(),-1,C.byref(err)) and not err.value,str(p);unref(provider);print('PASS',p.relative_to(ROOT))
for p in sorted(ROOT.glob('scripts/sandline-*.py')):
 tree=ast.parse(p.read_text()); css=[ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id in ('CSS','TSERIES_CSS') for t in n.targets)]
 for value in css:
  provider=new();err=P();assert load(provider,value.encode(),-1,C.byref(err)) and not err.value,str(p);unref(provider);print('PASS',p.relative_to(ROOT))
