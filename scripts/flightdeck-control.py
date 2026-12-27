#!/usr/bin/env python3
"""Compact native FLIGHTDECK control panel; uses existing telemetry and actions."""
import importlib.util
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import threading
ROOT=Path.home()/'.config/swirldesk'
S=ROOT/'scripts'
spec=importlib.util.spec_from_file_location('shared_control',S/'sandline-control.py')
shared=importlib.util.module_from_spec(spec);spec.loader.exec_module(shared)

CSS=b"""
window.flightdeck {background: #161f2a; color: #ecf3f6; border-color: #506577;}
.flightdeck .panel-header {background: #202d3b; border-bottom: 1px solid #354756; padding: 7px 8px;}
.flightdeck .brand {color: #ecf3f6; font-weight: bold; font-size: 13px;}
.flightdeck button.close {background: transparent; padding: 2px 6px; border-color: transparent; min-height: 22px; min-width: 22px;}
.flightdeck label {color: #ecf3f6; font-family: "JetBrains Mono", "Noto Sans", monospace; font-size: 12px;}
.flightdeck .muted {color: #a8becd; font-size: 11px;}
.flightdeck .readout {color: #91df79; font-weight: bold;}
.flightdeck .readout.unknown {color: #a8becd;}
.flightdeck .readout.caution {color: #e6c17e;}
.flightdeck button {background-image: none; background-color: #2c3c4c; color: #ecf3f6; border: 1px solid #506577; border-radius: 6px; box-shadow: none; padding: 8px; min-height: 0;}
.flightdeck button.action-row {background-color: #263647; border-color: #354756;}
.flightdeck button:hover, .flightdeck button:focus {background-color: #274a56; border-color: #55dde5;}
.flightdeck button:disabled {opacity: .48;}
.flightdeck button image {color: #8ce8ee;}
.flightdeck button.tile {min-height: 48px; padding: 9px 5px;}
.flightdeck button.tile.enabled {background-color: #273f3e; border-color: #56885f;}
.flightdeck button.tile.enabled image {color: #91df79;}
.flightdeck button.tile.lock {background-color: #382f42; border-color: #a46b98;}
.flightdeck button.tile.lock image {color: #dc88c2;}
.flightdeck progressbar trough {min-height: 9px; background: #354756; border: 1px solid #506577; border-radius: 4px; box-shadow: none;}
.flightdeck progressbar progress {min-height: 9px; background: #91df79; border: none; border-radius: 4px;}
.flightdeck separator {background-color: #354756;}
"""

def display_audio(raw):
    if not raw or raw=='N/A':return 'N/A',False
    muted='[MUTED]' in raw or 'Mute: yes' in raw
    m=re.search(r'Volume:\s*(\d+(?:\.\d+)?)\s*(?:\[|$)',raw)
    if m: return ('Muted' if muted else f'{float(m.group(1))*100:.0f}%'),not muted
    m=re.search(r'(\d+)%',raw)
    if not m:return 'N/A',False
    return ('Muted' if muted else m.group(1)+'%'),not muted

def display_network(value):
    if not value or value=='N/A':return 'N/A',False
    return ('Offline',False) if value.startswith('Keine ') else ('Online',True)

def display_power(value):
    if not value or value in ('N/A','Keine Akkudaten'):return 'N/A',False
    # Retain exact reported capacity / status; no assumed AC state.
    m=re.search(r'(\d+)%',value)
    if not m:return 'N/A',False
    percent=int(m.group(1));return f'{percent}%'+(' · CHG' if 'Charging' in value else ''),percent>30

def main():
    if shared.read(ROOT/'state/current_theme_name')!='swirldesk-flightdeck':return 1
    try:
        import gi
        gi.require_version('Gtk','3.0')
        from gi.repository import Gtk,Gdk,GLib,Pango
    except (ImportError,ValueError):
        return subprocess.call([str(S/'control-center-fallback.sh')])
    class Panel(Gtk.Application):
        def __init__(self):
            super().__init__(application_id='de.swirldesk.FlightdeckControl')
            self.win=None;self.timer=None;self.old=None;self.busy=False;self.values={};self.bars={};self.tiles={};self.row_icons={}
        def label(self,text='',style=None):
            l=Gtk.Label(label=text,xalign=0);l.set_ellipsize(Pango.EllipsizeMode.END)
            if style:l.get_style_context().add_class(style)
            return l
        def icon(self,name):
            i=Gtk.Image.new_from_icon_name(name,Gtk.IconSize.BUTTON);i.set_pixel_size(22);return i
        def action(self,btn,argv,close=True):
            btn.set_sensitive(bool(shutil.which(str(argv[0]))))
            if not btn.get_sensitive():btn.set_tooltip_text('Programm nicht verfügbar')
            def launch(*_):
                try:subprocess.Popen(tuple(map(str,argv)),stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
                except OSError:return
                if close and self.win:self.win.close()
            btn.connect('clicked',launch)
        def row(self,parent,key,title,icon,argv):
            btn=Gtk.Button();btn.get_style_context().add_class('action-row');b=Gtk.Box(spacing=10)
            row_icon=self.icon(icon);self.row_icons[key]=row_icon;b.pack_start(row_icon,False,False,0);b.pack_start(self.label(title),True,True,0)
            l=self.label('N/A','readout');l.get_style_context().add_class('unknown');b.pack_end(self.icon('go-next-symbolic'),False,False,0);b.pack_end(l,False,False,0)
            self.values[key]=l;btn.add(b);self.action(btn,argv);parent.pack_start(btn,False,False,0)
        def tile(self,grid,col,row,key,title,icon,argv,tip,close=True):
            btn=Gtk.Button();ctx=btn.get_style_context();ctx.add_class('tile')
            if key=='lock':ctx.add_class('lock')
            b=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=5);b.set_halign(Gtk.Align.CENTER)
            b.pack_start(self.icon(icon),False,False,0);label=self.label(title);label.set_xalign(.5);b.pack_start(label,False,False,0)
            btn.add(b);btn.set_tooltip_text(tip);self.action(btn,argv,close);grid.attach(btn,col,row,1,1);self.tiles[key]=btn
        def do_activate(self):
            if shared.read(ROOT/'state/current_theme_name')!='swirldesk-flightdeck':self.quit();return
            if self.win:self.win.present();return
            w=Gtk.ApplicationWindow(application=self,title='FLIGHTDECK CONTROL');self.win=w
            w.set_default_size(392,-1);w.set_resizable(False);w.set_decorated(False);w.get_style_context().add_class('flightdeck');w.connect('destroy',self.closed)
            w.connect('key-press-event',lambda win,event:(win.close() or True) if event.keyval==Gdk.KEY_Escape else False)
            provider=Gtk.CssProvider();provider.load_from_data(CSS);Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(),provider,Gtk.STYLE_PROVIDER_PRIORITY_USER+1)
            # Original layout matching the approved mock-up, not a fictional avionics panel.
            frame=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=0);w.add(frame)
            header=Gtk.Box(spacing=8);header.get_style_context().add_class('panel-header')
            header.pack_start(self.icon('preferences-system-symbolic'),False,False,0)
            header.pack_start(self.label('SwirlDesk Control Center','brand'),True,True,0)
            close=Gtk.Button();close.get_style_context().add_class('close');close.add(self.icon('window-close-symbolic'));close.connect('clicked',lambda *_:w.close());close.set_tooltip_text('Schließen (Esc)');header.pack_end(close,False,False,0)
            frame.pack_start(header,False,False,0)
            outer=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=8);outer.set_border_width(10);frame.pack_start(outer,False,False,0)
            w.set_title('FLIGHTDECK CONTROL')  # exact windowrule fallback; never a Gtk.HeaderBar title
            self.row(outer,'network','NETWORK','network-offline-symbolic',('nm-connection-editor',))
            self.row(outer,'audio','AUDIO','audio-volume-high-symbolic',('pavucontrol',))
            self.row(outer,'power','POWER','battery-good-symbolic',(S/'power-menu.sh',))
            outer.pack_start(Gtk.Separator(),False,False,0)
            metrics=Gtk.Box(spacing=14,homogeneous=True);outer.pack_start(metrics,False,False,0)
            for key,title in [('cpu','CPU'),('ram','RAM')]:
                b=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=6);l=self.label(title+'  —','muted');self.values[key]=l;b.pack_start(l,False,False,0)
                bar=Gtk.ProgressBar();self.bars[key]=bar;b.pack_start(bar,False,False,0);metrics.pack_start(b,True,True,0)
            grid=Gtk.Grid(column_homogeneous=True,row_homogeneous=True,column_spacing=7,row_spacing=7);outer.pack_start(grid,False,False,0)
            self.tile(grid,0,0,'wifi','Wi-Fi','network-wireless-symbolic',('nm-connection-editor',),'Netzwerkverbindungen verwalten')
            self.tile(grid,1,0,'bluetooth','Bluetooth','bluetooth-symbolic',('blueman-manager',),'Bluetooth-Geräte verwalten')
            self.tile(grid,2,0,'display','Display','video-display-symbolic',(ROOT/'bin/swirl-monitors',),'Vorhandene Monitorverwaltung öffnen')
            self.tile(grid,0,1,'theme','Themes','applications-graphics-symbolic',(S/'theme-switcher.sh',),'Theme auswählen')
            self.tile(grid,1,1,'dnd','Do Not Disturb','notifications-disabled-symbolic',(S/'toggle-notifications.sh',),'Benachrichtigungen pausieren / fortsetzen',False)
            self.tile(grid,2,1,'lock','Lock','system-lock-screen-symbolic',('hyprlock',),'Bildschirm sperren')
            w.show_all()
            self.tick();self.timer=GLib.timeout_add_seconds(3,self.tick)
        def closed(self,*_):
            if self.timer:GLib.source_remove(self.timer);self.timer=None
            self.win=None
        def tick(self):
            if not self.win:return False
            if not self.busy:
                self.busy=True
                def worker():
                    try:
                        new,data=shared.snapshot(self.old)
                        data['wifi']=shared.query('nmcli','-t','-f','TYPE,STATE','device','status')
                        data['dnd']=shared.query('dunstctl','is-paused')
                    except Exception:new,data=None,{}
                    GLib.idle_add(self.apply,new,data)
                threading.Thread(target=worker,daemon=True).start()
            return True
        def apply(self,new,data):
            self.busy=False;self.old=new
            if not self.win:return False
            if data.get('theme') not in (None,'N/A','swirldesk-flightdeck'):self.win.close();return False
            for key,fn in [('network',display_network),('audio',display_audio),('power',display_power)]:
                text,ok=fn(data.get(key));l=self.values[key];l.set_text(text);ctx=l.get_style_context();ctx.remove_class('unknown');ctx.remove_class('caution')
                if not ok:ctx.add_class('unknown' if text=='N/A' else 'caution')
            for key,bar in self.bars.items():
                v=data.get(key);self.values[key].set_text(key.upper()+('  —' if v is None else f'  {v:.0f}%'));bar.set_fraction(0 if v is None else max(0,min(1,v/100)))
            connections=(data.get('wifi') or '').splitlines()
            connected_icon=('network-wired-symbolic' if 'ethernet:connected' in connections else
                            'network-wireless-symbolic' if 'wifi:connected' in connections else
                            'network-offline-symbolic')
            self.row_icons['network'].set_from_icon_name(connected_icon,Gtk.IconSize.BUTTON)
            self.row_icons['network'].set_pixel_size(22)
            flags={'wifi':any(l=='wifi:connected' for l in (data.get('wifi') or '').splitlines()),'bluetooth':data.get('bluetooth')=='Powered: yes','dnd':data.get('dnd')=='true'}
            for key,value in flags.items():
                ctx=self.tiles[key].get_style_context();(ctx.add_class if value else ctx.remove_class)('enabled')
            return False
    return Panel().run([])
if __name__=='__main__':raise SystemExit(main())
