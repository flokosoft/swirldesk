#!/usr/bin/env python3
"""Shared native control center: local telemetry and theme-scoped delegated actions.
Historical filename retained for installed launchers and compatibility.
"""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import threading
import time

ROOT = Path.home()/'.config/swirldesk'
S = ROOT/'scripts'

def query(*args):
    try:
        return subprocess.run(args, capture_output=True, text=True, timeout=1.5, check=True, env={**os.environ, "LC_ALL":"C"}).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None

def read(path):
    try: return Path(path).read_text().strip()
    except OSError: return None

def cpu_sample():
    try:
        values = list(map(int, Path('/proc/stat').read_text().splitlines()[0].split()[1:9]))
        return sum(values), values[3]+values[4]
    except (OSError, ValueError, IndexError): return None

def cpu_percent(old, new):
    if old is None or new is None: return None
    total, idle = new[0]-old[0], new[1]-old[1]
    return 100*(total-idle)/total if total>0 and 0<=idle<=total else None

def ram_percent(raw):
    try:
        vals = dict(re.findall(r'^(MemTotal|MemAvailable):\s+(\d+)\s+kB', raw or '', re.M))
        total, available = int(vals['MemTotal']), int(vals['MemAvailable'])
        return 100*(total-available)/total if total>0 and 0<=available<=total else None
    except (KeyError, ValueError): return None

def monitors(raw):
    try:
        data=json.loads(raw or '')
        if not isinstance(data,list): return None
        return [f"{m['name']}  ·  {m['width']} × {m['height']}  ·  {m['refreshRate']:.1f} Hz" for m in data if not m.get('disabled',False)]
    except (ValueError, KeyError, TypeError, AttributeError): return None

def snapshot(old):
    new=cpu_sample()
    try:
        d=shutil.disk_usage('/'); disk=100*d.used/d.total if d.total else None
    except OSError: disk=None
    network=query('nmcli','-t','-f','DEVICE,TYPE,STATE','device','status')
    connected = None if network is None else [l.split(':')[0] for l in network.splitlines() if len(l.split(':')) >= 3 and l.endswith(':connected') and l.split(':')[1] in ('wifi','ethernet')]
    audio=query('wpctl','get-volume','@DEFAULT_AUDIO_SINK@')
    if audio is None: audio=query('pactl','get-sink-volume','@DEFAULT_SINK@')
    bt=query('bluetoothctl','show')
    displays=monitors(query('hyprctl','-j','monitors'))
    battery=[]
    for p in sorted(Path('/sys/class/power_supply').glob('*')):
        if read(p/'type')=='Battery':
            value=read(p/'capacity'); status=read(p/'status')
            if value is not None: battery.append(f'{p.name}: {value}% · {status or "N/A"}')
    return new, dict(cpu=cpu_percent(old,new),ram=ram_percent(read('/proc/meminfo')),disk=disk,
        network='N/A' if connected is None else ', '.join(connected) or 'Keine aktive LAN/WLAN-Verbindung',
        audio=audio or 'N/A',bluetooth=next((x.strip() for x in (bt or '').splitlines() if x.strip().startswith('Powered:')), 'N/A'),
        displays='\n'.join(displays) if displays else ('Keine aktiven Ausgänge' if displays==[] else 'N/A'),
        display_count='N/A' if displays is None else str(len(displays))+' aktiv',power='\n'.join(battery) or 'Keine Akkudaten',
        theme=read(ROOT/'state/current_theme_name') or 'N/A', login=query('python3',str(S/'greet-theme.py'),'status') or 'N/A')

CSS='''
window.sandline { background: #272825; color: #e8e4da; }
.sandline label { color: #e8e4da; font-family: "Noto Sans", sans-serif; font-size: 13px; }
.sandline .brand { color: #d2b48c; font-size: 22px; font-weight: bold; letter-spacing: 3px; }
.sandline .heading { font-size: 20px; font-weight: bold; }
.sandline .muted { color: #b7b0a3; font-size: 12px; }
.sandline .value { color: #d2b48c; font-size: 24px; font-weight: bold; }
.sandline .tile { background: #30312e; border: 1px solid #625747; border-radius: 9px; padding: 12px; }
.sandline button { background-image: none; background-color: #35342e; color: #e8e4da; border: 1px solid #625747; border-radius: 7px; padding: 9px; box-shadow: none; }
.sandline button:hover, .sandline button:checked { background-color: #554839; border-color: #d2b48c; }
.sandline button:disabled { opacity: .48; }
.sandline progressbar trough { background: #49443a; border: none; min-height: 6px; border-radius: 4px; }
.sandline progressbar progress { background: #c4a47c; border: none; min-height: 6px; border-radius: 4px; }
'''

# Theme profiles share the same telemetry and GTK page implementation.
# The explicit allowlist keeps unfinished widget integrations out of T-SERIES.
TSERIES_CSS = """
window.tseries { background: #141516; color: #e6e6e6; }
.tseries label { color: #e6e6e6; font-family: "Noto Sans", sans-serif; font-size: 13px; }
.tseries .brand { color: #ff7777; font-size: 22px; font-weight: bold; letter-spacing: 2px; }
.tseries .heading { font-size: 20px; font-weight: bold; }
.tseries .muted { color: #b7b7ba; font-size: 12px; }
.tseries .value { color: #ff7777; font-size: 24px; font-weight: bold; }
.tseries .tile { background: #1b1d20; border: 1px solid #414348; border-radius: 3px; padding: 12px; }
.tseries button { background-image: none; background-color: #2b2d31; color: #e6e6e6; border: 1px solid #414348; border-radius: 3px; padding: 9px; box-shadow: none; }
.tseries button:hover, .tseries button:checked { background-color: #602529; border-color: #ff7777; }
.tseries button:focus { border-color: #ff7777; outline-color: #ff7777; }
.tseries button:disabled { opacity: .48; }
.tseries stacksidebar, .tseries stacksidebar list { background-color: #1b1d20; border: none; }
.tseries stacksidebar row { border-left: 3px solid transparent; padding: 7px 8px; border-radius: 0; }
.tseries stacksidebar row:hover { background-color: #2b2d31; }
.tseries stacksidebar row:selected { background-color: #602529; border-left-color: #ff7777; color: #e6e6e6; }
.tseries stacksidebar row:focus { outline-color: #ff7777; }
.tseries separator { background-color: #414348; }
.tseries progressbar trough { background: #35373b; border: none; min-height: 6px; border-radius: 1px; }
.tseries progressbar progress { background: #d32f2f; border: none; min-height: 6px; border-radius: 1px; }
"""
PROFILES = {
    'swirldesk-sandline': dict(name='SANDLINE', brand='S A N D L I N E', css=CSS,
        style='sandline', app_id='de.swirldesk.SandlineControl', widgets=True, system=True, qt=True),
    'swirldesk-tseries': dict(name='T-SERIES', brand='T-SERIES', css=TSERIES_CSS,
        style='tseries', app_id='de.swirldesk.TSeriesControl', widgets=True, system=True, qt=True),
}

def control_profile(theme):
    return PROFILES.get(theme)


def main():
    theme = read(ROOT/'state/current_theme_name')
    profile = control_profile(theme)
    if profile is None: return 0
    import gi
    gi.require_version('Gtk','3.0')
    from gi.repository import Gtk, Gdk, GLib
    class Panel(Gtk.Application):
        def __init__(self):
            super().__init__(application_id=profile['app_id'])
            self.win=None; self.old=None; self.busy=False; self.labels={}; self.bars={}; self.timer=None
        def label(self,text='',style=None):
            l=Gtk.Label(label=text,xalign=0); l.set_line_wrap(True); l.set_selectable(False)
            if style: l.get_style_context().add_class(style)
            return l
        def box(self,spacing=10): return Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=spacing)
        def card(self):
            b=self.box(8); b.get_style_context().add_class('tile'); return b
        def live(self,b,key,style=None):
            l=self.label('N/A',style); b.pack_start(l,False,False,0); self.labels.setdefault(key,[]).append(l); return l
        def action(self,b,title,*argv):
            btn=Gtk.Button(label=title); btn.set_halign(Gtk.Align.FILL)
            available = bool(shutil.which(str(argv[0]))) and (title != 'Systemmonitor öffnen' or bool(shutil.which('btop')))
            if len(argv)>2 and str(argv[0])==str(ROOT/'bin/swirl-qt'):
                available = available and bool(shutil.which('qt'+str(argv[2])+'ct'))
            btn.set_sensitive(available)
            if not available: btn.set_tooltip_text('Benötigtes Programm nicht verfügbar')
            btn.connect('clicked',lambda *_: self.launch(tuple(map(str,argv))))
            b.pack_start(btn,False,False,0)
        def launch(self,args):
            try:
                subprocess.Popen(args,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
            except OSError as e:
                dialog=Gtk.MessageDialog(transient_for=self.win,modal=True,message_type=Gtk.MessageType.ERROR,buttons=Gtk.ButtonsType.CLOSE,text=str(e));dialog.run();dialog.destroy();return
            self.win.close()
        def page(self,stack,key,title,desc):
            b=self.box(12); b.pack_start(self.label(title,'heading'),False,False,0); b.pack_start(self.label(desc,'muted'),False,False,0)
            scroll=Gtk.ScrolledWindow(); scroll.set_policy(Gtk.PolicyType.NEVER,Gtk.PolicyType.AUTOMATIC); scroll.add(b); stack.add_titled(scroll,key,title); return b
        def do_activate(self):
            if read(ROOT/'state/current_theme_name')!=theme: self.quit(); return
            if self.win is not None: self.win.present(); return
            w=Gtk.ApplicationWindow(application=self,title=profile['name']+' CONTROL'); self.win=w
            w.set_default_size(760,550); w.get_style_context().add_class(profile['style']); w.connect('destroy',self.closed)
            w.connect('key-press-event',lambda win,event: (win.close() or True) if event.keyval==Gdk.KEY_Escape else False)
            provider=Gtk.CssProvider(); provider.load_from_data(profile['css'].encode()); Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(),provider,Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION+10)
            outer=self.box(12); outer.set_border_width(16); w.add(outer)
            header=Gtk.Box(spacing=12); brand=self.box(1); brand.pack_start(self.label(profile['brand'],'brand'),False,False,0);brand.pack_start(self.label('SWIRLDESK  /  CONTROL CENTER','muted'),False,False,0); header.pack_start(brand,True,True,0)
            close=Gtk.Button(label='Schließen'); close.connect('clicked',lambda *_:w.close());header.pack_end(close,False,False,0);outer.pack_start(header,False,False,0);outer.pack_start(Gtk.Separator(),False,False,0)
            main=Gtk.Box(spacing=16); outer.pack_start(main,True,True,0)
            stack=Gtk.Stack();stack.set_transition_type(Gtk.StackTransitionType.CROSSFADE);sidebar=Gtk.StackSidebar(stack=stack);sidebar.set_size_request(155,-1);main.pack_start(sidebar,False,False,0);main.pack_start(stack,True,True,0)
            b=self.page(stack,'overview','Übersicht','Live-Werte · lokales System')
            row=Gtk.Box(spacing=8);b.pack_start(row,False,False,0)
            for k,t in [('cpu','CPU'),('ram','RAM'),('disk','ROOT /')]:
                c=self.card();c.pack_start(self.label(t,'muted'),False,False,0);self.live(c,k,'value');bar=Gtk.ProgressBar();c.pack_start(bar,False,False,0);self.bars[k]=bar;row.pack_start(c,True,True,0)
            for k,t in [('network','Netzwerk'),('display_count','Monitore'),('power','Energie')]:
                c=self.card();c.pack_start(self.label(t,'muted'),False,False,0);self.live(c,k);b.pack_start(c,False,False,0)
            if profile['system']: self.action(b,profile['name']+' Systemmonitor öffnen',ROOT/'bin/swirl-system')
            self.action(b,'Systemmonitor öffnen','kitty','--class','btop-floating','-e','btop')
            if profile['widgets']:
                b=self.page(stack,'notes','Notizen','Lokale Notizen und Aufgaben · Markdown');self.action(b,profile['name']+' Notes & Tasks öffnen',ROOT/'bin/swirl-notes')
            b=self.page(stack,'appearance','Darstellung','Theme, Hintergrundbild und Tastaturhilfe');self.live(b,'theme');self.action(b,'Theme wechseln',S/'theme-switcher.sh');self.action(b,'Wallpaper auswählen',S/'wallpaper-select.sh');self.action(b,'Tastaturübersicht',S/'keybinds-help.sh')
            if profile['qt']:
                self.action(b,'Qt 5 Farben einstellen',ROOT/'bin/swirl-qt','configure','5');self.action(b,'Qt 6 Farben einstellen',ROOT/'bin/swirl-qt','configure','6')
            b=self.page(stack,'displays','Monitore','Aktive Ausgänge · vorhandene Hyprland-Regeln bleiben maßgeblich');self.live(b,'displays');self.action(b,'Monitorverwaltung / Hinweise',ROOT/'bin/swirl-monitors')
            b=self.page(stack,'network','Netzwerk','Aktive physische Verbindungen, keine Internet-Erreichbarkeitsprüfung');self.live(b,'network');self.action(b,'Netzwerkverbindungen verwalten','nm-connection-editor')
            if theme=='swirldesk-tseries': self.action(b,'WireGuard umschalten',S/'wireguard-toggle.sh')
            b=self.page(stack,'audio','Audio','Standard-Ausgabegerät');self.live(b,'audio');self.action(b,'Lautstärke und Geräte','pavucontrol')
            if profile['widgets']: self.action(b,profile['name']+' Music öffnen',ROOT/'bin/swirl-music')
            b=self.page(stack,'bluetooth','Bluetooth','Status des Standardcontrollers');self.live(b,'bluetooth');self.action(b,'Bluetooth-Geräte','blueman-manager')
            b=self.page(stack,'power','Energie','Akku und Sitzungsaktionen');self.live(b,'power');self.action(b,'Bildschirm sperren','hyprlock');self.action(b,'Power-Menü öffnen',S/'power-menu.sh')
            b=self.page(stack,'login','Login','Greeter-Einstellung · Änderungen greifen beim nächsten Greeter-Start');self.live(b,'login');self.action(b,'Login-Theme wählen',S/'greet-theme-menu.sh')
            if theme=='swirldesk-tseries':
                b=self.page(stack,'tools','Werkzeuge','Bestehende SwirlDesk-Werkzeuge')
                for title,script in [('Zwischenablage','clipboard.sh'),('Screenshot','screenshot.sh'),('Desktop-Oberfläche neu laden','restart-ui.sh')]: self.action(b,title,S/script)
            b=self.page(stack,'about','Über SwirlDesk',profile['name']+' · Debian / Hyprland');b.pack_start(self.label(read(ROOT/'VERSION') or 'N/A'),False,False,0);self.action(b,'SwirlDesk-Info',S/'about.sh');self.action(b,'Anwendungen öffnen',S/'launcher.sh')
            self.footer=self.label('Messung wird geladen …','muted');outer.pack_end(self.footer,False,False,0);w.show_all();self.tick();self.timer=GLib.timeout_add_seconds(3,self.tick)
        def closed(self,*_):
            if self.timer: GLib.source_remove(self.timer);self.timer=None
            self.win=None
        def tick(self):
            if self.win is None: return False
            if not self.busy:
                self.busy=True
                def worker():
                    try: result=snapshot(self.old)
                    except Exception: result=(None,{})
                    GLib.idle_add(self.apply,result)
                threading.Thread(target=worker,daemon=True).start()
            return True
        def apply(self,result):
            self.busy=False; self.old,values=result
            if self.win is None: return False
            if values.get('theme') not in (theme,None,'N/A'): self.win.close();return False
            for k,labels in self.labels.items():
                v=values.get(k); text=('N/A' if v is None else f'{v:.0f}%' if k in self.bars else str(v))
                for l in labels:l.set_text(text)
                if k in self.bars:self.bars[k].set_fraction(0 if v is None else min(1,max(0,v/100)))
            self.footer.set_text(('Lokale Messung · '+time.strftime('%H:%M:%S')) if values else 'Messung nicht verfügbar')
            return False
    return Panel().run([])

if __name__=='__main__': raise SystemExit(main())
