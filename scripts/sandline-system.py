#!/usr/bin/env python3
"""On-demand shared SANDLINE / T-SERIES monitor. Local read-only Linux counters, no daemon."""
from collections import deque
from pathlib import Path
import json
import shutil
import socket
import sys
import time

ROOT = Path.home() / '.config/swirldesk'
PROC = Path('/proc')
SYS = Path('/sys')
HISTORY = 60


def read(path):
    try:
        return path.read_text().strip()
    except (OSError, UnicodeError):
        return None


def number(path):
    try:
        return int(read(path))
    except (TypeError, ValueError):
        return None


def cpu_counter(raw):
    try:
        parts = (raw or '').splitlines()[0].split()
        if parts[0] != 'cpu' or len(parts) < 5:
            return None
        values = list(map(int, parts[1:9]))
        if min(values) < 0:
            return None
        return sum(values), sum(values[3:5])
    except (ValueError, IndexError):
        return None


def cpu_load(old, new):
    if old is None or new is None:
        return None
    total, idle = new[0]-old[0], new[1]-old[1]
    return 100*(total-idle)/total if total > 0 and 0 <= idle <= total else None


def memory(raw):
    try:
        fields = {line.split(':', 1)[0]: int(line.split()[1])*1024 for line in (raw or '').splitlines() if line.startswith(('MemTotal:', 'MemAvailable:'))}
        total, available = fields['MemTotal'], fields['MemAvailable']
        return (total-available, total) if 0 <= available <= total and total > 0 else None
    except (ValueError, IndexError, KeyError):
        return None


def network_counters(sysroot):
    """Physical interfaces only, excluding loopback, tunnels and bridges."""
    result = {}
    for p in (sysroot/'class/net').glob('*'):
        if p.name == 'lo' or not (p/'device').exists():
            continue
        rx, tx = (number(p/'statistics'/name) for name in ('rx_bytes','tx_bytes'))
        if rx is not None and tx is not None and min(rx, tx) >= 0:
            result[p.name] = (rx, tx)
    return result


def network_rate(old, new, seconds):
    if not old or not new or old.keys() != new.keys() or seconds <= 0 or seconds > 5:
        return None
    deltas = [(new[k][0]-old[k][0], new[k][1]-old[k][1]) for k in new]
    if any(min(d) < 0 for d in deltas):
        return None
    return tuple(sum(d[i] for d in deltas)/seconds for i in (0,1))


def cpu_temperature(sysroot):
    candidates = []
    for p in sorted((sysroot/'class/hwmon').glob('hwmon*')):
        name = read(p/'name')
        if name not in ('coretemp','k10temp','zenpower','cpu_thermal','x86_pkg_temp'):
            continue
        for f in p.glob('temp*_input'):
            value = number(f)
            if value is None or not -40000 <= value <= 150000:
                continue
            label = read(f.with_name(f.name.replace('_input','_label'))) or name
            priority = 0 if label.startswith('Package') or label == 'Tdie' else 1 if label == 'Tctl' else 2
            candidates.append((priority, -value, label))
    if candidates:
        _, negative, label = min(candidates)
        return -negative/1000, label
    for p in sorted((sysroot/'class/thermal').glob('thermal_zone*')):
        label = read(p/'type')
        value = number(p/'temp')
        if label in ('x86_pkg_temp','cpu-thermal','cpu_thermal') and value is not None and -40000 <= value <= 150000:
            return value/1000, label
    return None


def power(sysroot):
    batteries, supplies = [], []
    for p in sorted((sysroot/'class/power_supply').glob('*')):
        kind = read(p/'type')
        if kind == 'Battery' and read(p/'present') != '0' and read(p/'scope') != 'Device':
            capacity = number(p/'capacity')
            if capacity is not None and 0 <= capacity <= 100:
                batteries.append(f'{p.name} {capacity}% · {read(p/"status") or "N/A"}')
        elif kind in ('Mains','USB','USB_C','USB_PD','USB_PD_DRP','Wireless') and read(p/'scope') != 'Device':
            online = number(p/'online')
            if online in (0,1):
                supplies.append(online)
    return batteries, ('Netzteil verbunden' if any(supplies) else 'Netzteil getrennt' if supplies else 'Netzteilstatus N/A')


def uptime(raw):
    try:
        n = int(float((raw or '').split()[0]))
        if n < 0: return None
        days, rem = divmod(n,86400)
        hours, rem = divmod(rem,3600)
        return f'{days}d {hours:02}:{rem//60:02}' if days else f'{hours:02}:{rem//60:02}'
    except (ValueError, IndexError, OverflowError):
        return None


class Sampler:
    def __init__(self, proc=PROC, sysroot=SYS, clock=time.monotonic, disk=shutil.disk_usage):
        self.proc, self.sysroot, self.clock, self.disk = proc, sysroot, clock, disk
        self.previous = None
        self.hist = {k:deque(maxlen=HISTORY) for k in ('cpu','ram','rx','tx')}

    def sample(self):
        now = self.clock()
        c = cpu_counter(read(self.proc/'stat'))
        n = network_counters(self.sysroot)
        m = memory(read(self.proc/'meminfo'))
        old = self.previous
        elapsed = now-old[0] if old else 0
        cpu = cpu_load(old[1],c) if old and 0 < elapsed <= 5 else None
        net = network_rate(old[2],n,elapsed) if old else None
        self.previous = now,c,n
        ram = 100*m[0]/m[1] if m else None
        try:
            d = self.disk('/'); disk = (d.used,d.total) if d.total > 0 and 0 <= d.used <= d.total else None
        except OSError:
            disk = None
        temp = cpu_temperature(self.sysroot)
        batteries, ac = power(self.sysroot)
        for k,v in zip(self.hist,(cpu,ram,net[0] if net else None,net[1] if net else None)):
            self.hist[k].append(v)
        return dict(cpu=cpu, memory=m, ram=ram, network=net, interfaces=sorted(n), disk=disk, temperature=temp, batteries=batteries, ac=ac, uptime=uptime(read(self.proc/'uptime')))


def gib(n): return f'{n/1024**3:.1f} GiB'
def rate(n):
    if n is None: return 'N/A'
    for scale, unit in ((1024**3,'GiB/s'),(1024**2,'MiB/s'),(1024,'KiB/s')):
        if n >= scale: return f'{n/scale:.1f} {unit}'
    return f'{n:.0f} B/s'


def segments(history, width, height, maximum):
    """Break lines at unavailable samples; right-align the bounded history."""
    result, current = [], []
    for i, v in enumerate(history):
        if v is None:
            if current: result.append(current); current=[]
            continue
        x = (HISTORY-len(history)+i)*width/(HISTORY-1)
        y = height*(1-min(1,max(0,v/maximum)))
        current.append((x,y))
    if current: result.append(current)
    return result


CSS = '''
window.sand-system {background:#272825;color:#e8e4da;}
.sand-system label {color:#e8e4da;font-family:"Noto Sans",sans-serif;font-size:12px;}
.sand-system .brand {color:#d2b48c;font-size:20px;font-weight:bold;letter-spacing:3px;}
.sand-system .muted {color:#b7b0a3;font-size:11px;}
.sand-system .cpu {color:#d2b48c;font-size:23px;font-weight:bold;}
.sand-system .ram {color:#9dbbc3;font-size:23px;font-weight:bold;}
.sand-system .net {color:#b4c39b;font-size:16px;font-weight:bold;}
.sand-system .tile {background:#30312e;border:1px solid #625747;border-radius:9px;padding:10px;}
.sand-system button {background-image:none;background-color:#35342e;color:#e8e4da;border:1px solid #625747;border-radius:7px;padding:6px;box-shadow:none;}
.sand-system button:hover {background:#554839;}
.sand-system progressbar trough {background:#49443a;min-height:6px;border:none;border-radius:4px;}
.sand-system progressbar progress {background:#c4a47c;min-height:6px;border:none;border-radius:4px;}
'''


TSERIES_CSS = '''
window.tseries-system {background:#141516;color:#e6e6e6;}
.tseries-system label {color:#e6e6e6;font-family:"Noto Sans",sans-serif;font-size:12px;}
.tseries-system .brand {color:#ff7777;font-size:20px;font-weight:bold;letter-spacing:2px;}
.tseries-system .muted {color:#b7b7ba;font-size:11px;}
.tseries-system .cpu {color:#ff7777;font-size:23px;font-weight:bold;}
.tseries-system .ram {color:#e6e6e6;font-size:23px;font-weight:bold;}
.tseries-system .net {color:#ff7777;font-size:16px;font-weight:bold;}
.tseries-system .tile {background:#1b1d20;border:1px solid #414348;border-radius:3px;padding:10px;}
.tseries-system button {background-image:none;background-color:#2b2d31;color:#e6e6e6;border:1px solid #414348;border-radius:3px;padding:6px;box-shadow:none;}
.tseries-system button:hover {background:#602529;border-color:#ff7777;}
.tseries-system button:focus {border-color:#ff7777;outline-color:#ff7777;}
.tseries-system progressbar trough {background:#35373b;min-height:6px;border:none;border-radius:1px;}
.tseries-system progressbar progress {background:#d32f2f;min-height:6px;border:none;border-radius:1px;}
'''

# Keep the SANDLINE palette and application ID unchanged. Graph colors are
# explicit rather than derived from GTK so draw() follows the chosen profile.
PROFILES = {
    'swirldesk-sandline': dict(name='SANDLINE', brand='S Y S T E M',
        css=CSS, style='sand-system', app_id='de.swirldesk.SandlineSystem',
        grid=(.29,.27,.23), cpu=(.824,.706,.549), ram=(.616,.733,.765),
        rx=(.706,.765,.608), tx=(.616,.733,.765)),
    'swirldesk-tseries': dict(name='T-SERIES', brand='SYSTEM',
        css=TSERIES_CSS, style='tseries-system', app_id='de.swirldesk.TSeriesSystem',
        grid=(.255,.263,.282), cpu=(1,.467,.467), ram=(.9,.9,.9),
        rx=(1,.467,.467), tx=(.71,.71,.73)),
}


# FLIGHTDECK uses the existing monitor and sampler, with its own scoped palette.
_flightdeck_colors = {'#141516': '#161f2a', '#e6e6e6': '#ecf3f6', '#ff7777': '#8ce8ee', '#b7b7ba': '#a8becd', '#1b1d20': '#202d3b', '#414348': '#506577', '#2b2d31': '#2c3c4c', '#602529': '#274a56', '#8c252c': '#2b6774', '#ffffff': '#f8fcff', '#35373b': '#354756', '#d32f2f': '#55dde5', '#55575b': '#506577', '#a52830': '#327788'}
_flightdeck_css = TSERIES_CSS.replace('tseries-system', 'flightdeck-system')
import re as _flightdeck_re
_flightdeck_css = _flightdeck_re.sub(r'#[0-9a-f]{6}\b', lambda m: _flightdeck_colors.get(m.group(0), m.group(0)), _flightdeck_css)
PROFILES['swirldesk-flightdeck'] = dict(name='FLIGHTDECK', brand='SYSTEM',
    css=_flightdeck_css, style='flightdeck-system', app_id='de.swirldesk.FlightdeckSystem',
    grid=(.31,.40,.47), cpu=(.33,.87,.90), ram=(.57,.87,.47),
    rx=(.55,.72,.88), tx=(.86,.53,.76))

def system_profile(theme):
    return PROFILES.get(theme)


def main():
    if sys.argv[1:] == ['--snapshot']:
        s=Sampler(); s.sample(); time.sleep(1); print(json.dumps(s.sample(),ensure_ascii=False,indent=2)); return 0
    if sys.argv[1:]:
        print('Usage: swirl-system [--snapshot]',file=sys.stderr);return 2
    theme = read(ROOT/'state/current_theme_name')
    profile = system_profile(theme)
    if profile is None:
        print('Systemmonitor ist für dieses Theme nicht verfügbar.',file=sys.stderr);return 1
    try:
        import gi
        gi.require_version('Gtk','3.0')
        gi.require_foreign('cairo')
        from gi.repository import Gtk, Gdk, GLib
    except (ImportError, ValueError) as e:
        print(f'GTK/Cairo fehlt: {e}. sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-3.0',file=sys.stderr);return 1

    class Monitor(Gtk.Application):
        def __init__(self):
            super().__init__(application_id=profile['app_id'])
            self.win=None; self.timer=0; self.s=Sampler(); self.labels={}; self.graphs=[]
        def label(self, parent, text='', style=None, expand=False):
            l=Gtk.Label(label=text,xalign=0);l.set_line_wrap(True)
            if style:l.get_style_context().add_class(style)
            parent.pack_start(l,expand,expand,0);return l
        def box(self,spacing=4):return Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=spacing)
        def tile(self,parent):
            b=self.box(6);b.get_style_context().add_class('tile');parent.pack_start(b,False,False,0);return b
        def metric(self,parent,title,key,style,series):
            card=self.tile(parent); row=Gtk.Box(spacing=10);card.pack_start(row,False,False,0)
            info=self.box();info.set_size_request(135,-1);row.pack_start(info,False,False,0)
            self.label(info,title,'muted');self.labels[key]=self.label(info,'N/A',style);self.labels[key+'_detail']=self.label(info,'','muted')
            area=Gtk.DrawingArea();area.set_size_request(160,72);row.pack_start(area,True,True,0);area.connect('draw',self.draw,series);self.graphs.append(area)
        def draw(self,area,cr,series):
            w,h=max(1,area.get_allocated_width()-4),max(1,area.get_allocated_height()-6)
            cr.save();cr.translate(2,3);cr.set_source_rgb(*profile['grid']);cr.set_line_width(.7);cr.set_dash([3,4])
            for i in range(5):
                y=h*i/4;cr.move_to(0,y);cr.line_to(w,y)
            cr.stroke();cr.set_dash([])
            maximum=100 if series[0][0] in ('cpu','ram') else max([1024]+[v for k,_ in series for v in self.s.hist[k] if v is not None])
            for k,color in series:
                cr.set_source_rgb(*color);cr.set_line_width(1.7)
                for path in segments(list(self.s.hist[k]),w,h,maximum):
                    if len(path)==1:
                        cr.arc(*path[0],1.6,0,6.284);cr.fill();continue
                    cr.move_to(*path[0]);
                    for point in path[1:]:cr.line_to(*point)
                    cr.stroke()
            cr.restore();return False
        def do_activate(self):
            if read(ROOT/'state/current_theme_name') != theme: self.quit();return
            if self.win is not None:self.win.present();return
            self.s=Sampler(); self.labels={}; self.graphs=[]
            w=Gtk.ApplicationWindow(application=self,title=profile['name']+' SYSTEM');self.win=w;w.set_default_size(420,490);w.get_style_context().add_class(profile['style'])
            w.connect('destroy',self.closed);w.connect('key-press-event',lambda win,event:(win.close() or True) if event.keyval==Gdk.KEY_Escape else False)
            provider=Gtk.CssProvider();provider.load_from_data(profile['css'].encode());Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(),provider,Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION+10)
            outer=self.box(10);outer.set_border_width(14);w.add(outer)
            header=Gtk.Box(spacing=6);outer.pack_start(header,False,False,0);brand=self.box(1);header.pack_start(brand,True,True,0)
            self.label(brand,profile['brand'],'brand');self.label(brand,socket.gethostname()+'  /  '+profile['name'],'muted')
            close=Gtk.Button(label='×');close.connect('clicked',lambda *_:w.close());header.pack_end(close,False,False,0)
            self.metric(outer,'PROCESSOR','cpu','cpu',[('cpu',profile['cpu'])]);self.metric(outer,'MEMORY','ram','ram',[('ram',profile['ram'])]);self.metric(outer,'NETWORK ↓ / ↑','net','net',[('rx',profile['rx']),('tx',profile['tx'])])
            d=self.tile(outer);self.label(d,'ROOT /','muted');self.labels['disk']=self.label(d,'N/A');self.bar=Gtk.ProgressBar();d.pack_start(self.bar,False,False,0)
            p=self.tile(outer);self.labels['power']=self.label(p,'N/A');self.labels['uptime']=self.label(p,'N/A','muted');self.footer=self.label(outer,'60 Messpunkte · ca. 1 s · Netzwerk: autoskaliert','muted')
            w.show_all()
            if self.tick(): self.timer=GLib.timeout_add_seconds(1,self.tick)
        def closed(self,*_):
            if self.timer:GLib.source_remove(self.timer);self.timer=0
            self.win=None;self.quit()
        def tick(self):
            if self.win is None:return False
            if read(ROOT/'state/current_theme_name') != theme:self.win.close();return False
            v=self.s.sample(); t=v['temperature'];m=v['memory'];d=v['disk'];n=v['network']
            values={'cpu':f'{v["cpu"]:.0f}%' if v['cpu'] is not None else 'N/A','cpu_detail':f'{t[0]:.0f} °C · {t[1]}' if t else 'Temperatur N/A','ram':f'{v["ram"]:.0f}%' if m else 'N/A','ram_detail':f'{gib(m[0])} / {gib(m[1])}' if m else 'RAM N/A','net':f'↓ {rate(n[0])}\n↑ {rate(n[1])}' if n else 'N/A','net_detail':', '.join(v['interfaces']) or 'Keine physische Schnittstelle','disk':f'{gib(d[0])} / {gib(d[1])} · {d[0]/d[1]*100:.0f}%' if d else 'N/A','power':(' · '.join(v['batteries']) or 'Keine Akkudaten')+'\n'+v['ac'],'uptime':'UPTIME '+(v['uptime'] or 'N/A')}
            for k,l in self.labels.items():l.set_text(values[k])
            self.bar.set_fraction(d[0]/d[1] if d else 0)
            for g in self.graphs:g.queue_draw()
            return True
    return Monitor().run([])

if __name__=='__main__':raise SystemExit(main())
