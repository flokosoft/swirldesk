#!/usr/bin/env python3
"""Native GTK3 parser for all actual Music and Notes palettes (headless capable)."""
import importlib.util
import gi
from pathlib import Path
gi.require_version('Gtk','3.0')
from gi.repository import Gtk
ROOT=Path(__file__).resolve().parents[1]
Gtk.init_check()
for app in ('music','notes'):
    spec=importlib.util.spec_from_file_location(app,ROOT/'scripts'/f'sandline-{app}.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    for name,p in mod.PROFILES.items():
        provider=Gtk.CssProvider()
        provider.load_from_data(p['css'].encode())
        print('PASS',app,name)
