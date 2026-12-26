#!/usr/bin/env python3
"""On-demand GTK3 MPRIS controller; no audio pipeline or persistent service."""
import math
import os
import json
import re
import stat
import sys
import threading
from pathlib import Path
from urllib.parse import urlsplit, unquote
from urllib.request import build_opener, HTTPRedirectHandler, Request

ROOT = Path.home()/'.config/swirldesk'
PREFIX = 'org.mpris.MediaPlayer2.'
PATH = '/org/mpris/MediaPlayer2'
PLAYER = 'org.mpris.MediaPlayer2.Player'
PROPS = 'org.freedesktop.DBus.Properties'
MAX_ART = 4*1024*1024
TIDAL_HOSTS = {'resources.tidal.com', 'images.tidal.com'}


def active_theme():
    try: return (ROOT/'state/current_theme_name').read_text().strip()
    except OSError: return None


def clean(v, default=''):
    return ' '.join(v.split())[:300] if isinstance(v,str) and v.strip() else default


def finite(v, default=None):
    return v if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) else default


def snapshot(name,p):
    m=p.get('Metadata',{}); m=m if isinstance(m,dict) else {}
    artists=m.get('xesam:artist',[])
    artists=', '.join(clean(x) for x in artists if isinstance(x,str)) if isinstance(artists,(list,tuple)) else clean(artists)
    track=m.get('mpris:trackid'); track=track if isinstance(track,str) and re.fullmatch(r'/(?:[A-Za-z0-9_]+/)*[A-Za-z0-9_]+',track) and track!='/org/mpris/MediaPlayer2/TrackList/NoTrack' else None
    length=finite(m.get('mpris:length')); length=int(length) if length and 0<length<2**63 else None
    pos=finite(p.get('Position')); pos=max(0,min(int(pos),length)) if pos is not None and length else None
    volume=finite(p.get('Volume')); volume=volume if volume is not None and 0<=volume<=1 else None
    ctl=p.get('CanControl') is True
    return dict(name=name,title=clean(m.get('xesam:title'),'Kein Titel'),artist=clean(artists,'Unbekannter Interpret'),album=clean(m.get('xesam:album')),art=m.get('mpris:artUrl') if isinstance(m.get('mpris:artUrl'),str) else '',track=track,length=length,position=pos,volume=volume,status=clean(p.get('PlaybackStatus'),'Unknown'),play=ctl and p.get('CanPlay') is True,pause=ctl and p.get('CanPause') is True,next=ctl and p.get('CanGoNext') is True,previous=ctl and p.get('CanGoPrevious') is True,seek=ctl and p.get('CanSeek') is True and bool(track and length and pos is not None),control=ctl,shuffle=p.get('Shuffle') if isinstance(p.get('Shuffle'),bool) else None,loop=p.get('LoopStatus') if p.get('LoopStatus') in ('None','Track','Playlist') else None)


def choose(players,manual=None):
    if manual in players: return manual
    return min(players,key=lambda n:(players[n]['status']!='Playing','sone' not in n.lower(),players[n]['status']!='Paused',n)) if players else None


def same_target(old,new,action):
    return old['owner']==new['owner'] and old['name']==new['name'] and (action!='seek' or old['track']==new['track'])


def duration(us):
    if us is None: return '–:––'
    s=max(0,int(us)//1000000);return f'{s//60}:{s%60:02}'


def command(s,action,value=None):
    """Produce a typed D-Bus operation only for a currently supported action."""
    if not s or not s['control']:return None
    if action=='toggle':
        if s['status']=='Playing':return ('Pause',None,None) if s['pause'] else None
        return ('Play',None,None) if s['play'] else None
    if action in ('next','previous'):return (action.title(),None,None) if s[action] else None
    if action=='seek' and s['seek'] and finite(value) is not None:
        return ('SetPosition','(ox)',(s['track'],int(s['length']*max(0,min(1,value)))))
    if action=='volume' and s['volume'] is not None and finite(value) is not None:return ('Volume','d',max(0.,min(1.,float(value))))
    if action=='shuffle' and s['shuffle'] is not None:return ('Shuffle','b',not s['shuffle'])
    if action=='loop' and s['loop'] is not None:return ('LoopStatus','s',{'None':'Playlist','Playlist':'Track','Track':'None'}[s['loop']])
    return None


def cover_kind(url):
    try:
        u=urlsplit(url)
        if u.scheme=='file' and u.netloc in ('','localhost') and u.path.startswith('/') and not u.query and not u.fragment:return 'local'
        if u.scheme=='https' and u.hostname in TIDAL_HOSTS and u.port in (None,443) and not u.username and not u.password and not u.query and not u.fragment and u.path.startswith('/images/'):return 'tidal'
    except ValueError:pass
    return None


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None


def cover_bytes(url,remote=False):
    kind=cover_kind(url)
    try:
        if kind=='local':
            path=unquote(urlsplit(url).path)
            fd=os.open(path,os.O_RDONLY|os.O_NONBLOCK|os.O_CLOEXEC)
            with os.fdopen(fd,'rb') as f:
                info=os.fstat(f.fileno())
                if not stat.S_ISREG(info.st_mode) or info.st_size>MAX_ART:return None
                data=f.read(MAX_ART+1)
        elif kind=='tidal' and remote:
            with build_opener(NoRedirect()).open(Request(url,headers={'Accept':'image/png,image/jpeg,image/webp'}),timeout=4) as f:
                data=f.read(MAX_ART+1)
        else:return None
        if len(data)>MAX_ART or not (data.startswith(b'\x89PNG\r\n\x1a\n') or data.startswith(b'\xff\xd8\xff') or (data.startswith(b'RIFF') and data[8:12]==b'WEBP')):return None
        return data
    except (OSError,ValueError):return None


class Bus:
    def __init__(self,Gio,GLib): self.Gio,self.GLib=Gio,GLib;self.conn=Gio.bus_get_sync(Gio.BusType.SESSION,None)
    def call(self,name,path,iface,method,sig=None,args=None):
        return self.conn.call_sync(name,path,iface,method,self.GLib.Variant(sig,args) if sig else None,None,self.Gio.DBusCallFlags.NO_AUTO_START,700,None).unpack()
    def players(self):
        names=self.call('org.freedesktop.DBus','/org/freedesktop/DBus','org.freedesktop.DBus','ListNames')[0]
        result={}
        for n in sorted(x for x in names if x.startswith(PREFIX))[:32]:
            try:
                # Bind to the unique owner so queued actions cannot hit a replacement player.
                owner=self.call('org.freedesktop.DBus','/org/freedesktop/DBus','org.freedesktop.DBus','GetNameOwner','(s)',(n,))[0]
                p=self.call(owner,PATH,PROPS,'GetAll','(s)',(PLAYER,))[0];s=snapshot(n,p);s['owner']=owner;result[n]=s
            except self.GLib.Error:continue
        return result
    def perform(self,s,action,value):
        op=command(s,action,value)
        if not op:return
        method,sig,args=op
        if action in ('volume','shuffle','loop'):
            self.call(s['owner'],PATH,PROPS,'Set','(ssv)',(PLAYER,method,self.GLib.Variant(sig,args)))
        else:self.call(s['owner'],PATH,PLAYER,method,sig,args)

CSS='''window.sand-music {background:#272825;color:#e8e4da;}
.sand-music label {color:#e8e4da;}
.sand-music .brand {color:#d2b48c;font-size:19px;font-weight:bold;}
.sand-music .title {font-size:19px;font-weight:bold;}
.sand-music .muted {color:#b1a99a;font-size:11px;}
.sand-music .accent {color:#d2b48c;}
.sand-music .tile {background:#30312e;border:1px solid #625747;border-radius:10px;padding:12px;}
.sand-music button {background:#35342e;color:#e8e4da;border:1px solid #625747;border-radius:7px;padding:6px;}
.sand-music button:hover {background:#514638;}
.sand-music button:disabled {opacity:.4;}
.sand-music button.primary {background:#a68a64;color:#222321;font-weight:bold;}
.sand-music button.primary label {color:#222321;}
.sand-music scale trough {background:#49443a;min-height:5px;border-radius:5px;}
.sand-music scale highlight {background:#c4a47c;border-radius:5px;}
.sand-music scale slider {background:#d2b48c;border-color:#625747;}

.sand-music checkbutton check {background-image:none;background-color:#30312e;color:#d2b48c;border:1px solid #a68a64;border-radius:4px;box-shadow:none;}
.sand-music checkbutton check:checked,.sand-music checkbutton check:indeterminate {background-image:none;background-color:#d2b48c;color:#222321;border-color:#d2b48c;}
.sand-music checkbutton:hover check {border-color:#d2b48c;}
.sand-music checkbutton:disabled check {border-color:#71675b;opacity:.65;}
.sand-music checkbutton:disabled check:checked {background-color:#71675b;color:#e8e4da;}
.sand-music button:focus,.sand-music checkbutton:focus check,.sand-music scale:focus slider {outline-color:#d2b48c;}
'''


TSERIES_CSS = '''window.tseries-music {background:#141516;color:#e6e6e6;}
.tseries-music label {color:#e6e6e6;}
.tseries-music .brand {color:#ff7777;font-size:19px;font-weight:bold;}
.tseries-music .title {font-size:19px;font-weight:bold;}
.tseries-music .muted {color:#b7b7ba;font-size:11px;}
.tseries-music .accent {color:#ff7777;}
.tseries-music .tile {background:#1b1d20;border:1px solid #414348;border-radius:2px;padding:12px;}
.tseries-music button {background-image:none;box-shadow:none;background-color:#2b2d31;color:#e6e6e6;border:1px solid #414348;border-radius:2px;padding:6px;}
.tseries-music button:hover {background:#602529;}
.tseries-music button:disabled {opacity:.4;}
.tseries-music button.primary {background:#8c252c;color:#ffffff;font-weight:bold;}
.tseries-music button.primary label {color:#ffffff;}
.tseries-music scale trough {background:#35373b;min-height:5px;border-radius:2px;}
.tseries-music scale highlight {background:#d32f2f;border-radius:2px;}
.tseries-music scale slider {background:#ff7777;border-color:#414348;}

.tseries-music checkbutton check {background-image:none;background-color:#1b1d20;color:#ff7777;border:1px solid #8c252c;border-radius:2px;box-shadow:none;}
.tseries-music checkbutton check:checked,.tseries-music checkbutton check:indeterminate {background-image:none;background-color:#8c252c;color:#ffffff;border-color:#ff7777;}
.tseries-music checkbutton:hover check {border-color:#ff7777;}
.tseries-music checkbutton:disabled check {border-color:#55575b;opacity:.65;}
.tseries-music checkbutton:disabled check:checked {background-color:#55575b;color:#e6e6e6;}
.tseries-music button:focus,.tseries-music checkbutton:focus check,.tseries-music scale:focus slider {outline-color:#ff7777;}

.tseries-music checkbutton check:checked,.tseries-music checkbutton check:indeterminate {-gtk-icon-source:builtin;-gtk-icon-shadow:none;}
.tseries-music button:focus,.tseries-music combobox button:focus {border-color:#ff7777;}
'''

# Keep a single application ID across themes: one editor/controller per session.
PROFILES = {
    'swirldesk-sandline': dict(name='SANDLINE', css=CSS, style='sand-music', brand='N O W  P L A Y I N G'),
    'swirldesk-tseries': dict(name='T-SERIES', css=TSERIES_CSS, style='tseries-music', brand='MUSIC'),
}

# Additional built-in palettes use the same scoped widget CSS structure.
# One palette registry keeps Music and Notes visually consistent; the reviewed
# SANDLINE and T-SERIES styles above remain independent and unchanged.
for key, palette in json.loads(Path(__file__).with_name('widget-palettes.json').read_text()).items():
    style = key + '-music'
    css = TSERIES_CSS.replace('tseries-music', style)
    css = re.sub(r'#[0-9a-f]{6}\b', lambda m: palette['colors'][m.group(0)], css)
    css = css.replace('border-radius:2px', f"border-radius:{palette['radius']}px")
    PROFILES['swirldesk-' + key] = dict(name=palette['name'], css=css, style=style, brand='MUSIC')

def music_profile(theme):
    return PROFILES.get(theme)

def main():
    theme=active_theme();profile=music_profile(theme)
    if profile is None: print('Ein unterstütztes SwirlDesk-Theme aktivieren.',file=sys.stderr);return 1
    try:
        import gi
        gi.require_version('Gtk','3.0')
        from gi.repository import Gtk,Gdk,Gio,GLib,GdkPixbuf,Pango
    except (ImportError,ValueError) as e:print(f'GTK3 fehlt: {e}',file=sys.stderr);return 1
    class Music(Gtk.Application):
        def __init__(self):
            super().__init__(application_id='org.swirldesk.SandlineMusic');self.win=None;self.timer=0;self.busy=False;self.art_busy=False;self.manual=None;self.selected=None;self.updating=False;self.names=None;self.pending=None;self.art_key=None;self.want_art=None;self.remote=False
        def label(self,parent,text='',style=None):
            l=Gtk.Label(label=text,xalign=0);l.set_ellipsize(Pango.EllipsizeMode.END);l.set_max_width_chars(40)
            if style:l.get_style_context().add_class(style)
            parent.pack_start(l,False,False,0);return l
        def button(self,parent,text,callback,style=None):
            b=Gtk.Button(label=text);b.connect('clicked',callback)
            if style:b.get_style_context().add_class(style)
            parent.pack_start(b,True,True,0);return b
        def scale(self,parent,callback):
            s=Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL,0,100,1);s.set_draw_value(False);parent.pack_start(s,True,True,0)
            # Commit once on release; keyboard actions commit on key release.
            s.drag_target=None
            def press(w,e):
                w.drag_target=self.selected;return False
            def release(w,e):
                old=w.drag_target;w.drag_target=None
                if old and self.selected and same_target(old,self.selected,'seek'):callback(w.get_value()/100)
                return False
            s.connect('button-press-event',press);s.connect('button-release-event',release);s.connect('key-release-event',lambda w,e:(callback(w.get_value()/100),False)[1] if e.keyval in (Gdk.KEY_Left,Gdk.KEY_Right,Gdk.KEY_Up,Gdk.KEY_Down,Gdk.KEY_Home,Gdk.KEY_End,Gdk.KEY_Page_Up,Gdk.KEY_Page_Down) else False);return s
        def do_activate(self):
            if active_theme()!=theme:
                if self.win:self.win.close()
                else:self.quit()
                return
            if self.win:self.win.present();return
            w=Gtk.ApplicationWindow(application=self,title=profile['name']+' MUSIC');self.win=w;w.set_default_size(440,360);w.get_style_context().add_class(profile['style']);w.connect('destroy',self.closed);w.connect('key-press-event',lambda win,event:(win.close() or True) if event.keyval==Gdk.KEY_Escape else False)
            css=Gtk.CssProvider();css.load_from_data(profile['css'].encode());Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(),css,Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION+10)
            outer=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=10);outer.set_border_width(14);w.add(outer)
            head=Gtk.Box(spacing=10);outer.pack_start(head,False,False,0);self.label(head,profile['brand'],'brand');close=Gtk.Button(label='×');close.connect('clicked',lambda *_:w.close());head.pack_end(close,False,False,0)
            self.combo=Gtk.ComboBoxText();self.combo.connect('changed',self.pick);outer.pack_start(self.combo,False,False,0)
            card=Gtk.Box(spacing=12);card.get_style_context().add_class('tile');outer.pack_start(card,False,False,0)
            self.image=Gtk.Image.new_from_icon_name('audio-x-generic',Gtk.IconSize.DIALOG);self.image.set_pixel_size(104);self.image.set_size_request(108,108);card.pack_start(self.image,False,False,0)
            info=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=5);card.pack_start(info,True,True,0);self.title=self.label(info,'Kein Player','title');self.artist=self.label(info,'','accent');self.album=self.label(info,'','muted');self.status=self.label(info,'MPRIS','muted')
            self.art_opt=Gtk.CheckButton(label='TIDAL-Cover online laden (direkter HTTPS-Abruf)');self.art_opt.connect('toggled',self.art_toggle);outer.pack_start(self.art_opt,False,False,0)
            self.seek=self.scale(outer,lambda v:self.act('seek',v));self.times=self.label(outer,'–:–– / –:––','muted')
            row=Gtk.Box(spacing=5);outer.pack_start(row,False,False,0);self.buttons={}
            for k,t in [('shuffle','Shuffle'),('previous','◀◀'),('toggle','▶'),('next','▶▶'),('loop','Repeat')]:self.buttons[k]=self.button(row,t,lambda b,k=k:self.act(k),'primary' if k=='toggle' else None)
            row=Gtk.Box(spacing=8);outer.pack_start(row,False,False,0);self.label(row,'Player-Lautstärke','muted');self.volume=self.scale(row,lambda v:self.act('volume',v));self.vol_text=self.label(row,'N/A','muted')
            self.footer=self.label(outer,'MPRIS · Lokale Sitzung','muted');w.show_all();self.apply({});self.tick();self.timer=GLib.timeout_add_seconds(1,self.tick)
        def closed(self,*_):
            if self.timer:GLib.source_remove(self.timer);self.timer=0
            self.win=None;self.quit()
        def pick(self,combo):
            if not self.updating:self.manual=combo.get_active_id() if combo.get_active_id()!='auto' else None;self.selected=None;self.pending=None;self.tick()
        def art_toggle(self,b):
            self.remote=b.get_active();self.art_key=None
            if self.selected:self.update_art(self.selected['art'])
        def tick(self):
            if not self.win:return False
            if active_theme()!=theme:self.win.close();return False
            if not self.busy:
                self.busy=True
                def work():
                    try:r=Bus(Gio,GLib).players();err=''
                    except Exception:r={};err='MPRIS nicht erreichbar'
                    GLib.idle_add(self.apply,r,err)
                threading.Thread(target=work,daemon=True).start()
            return True
        def apply(self,players,error=''):
            self.busy=False
            if not self.win:return False
            if self.manual not in players:self.manual=None
            selected=choose(players,self.manual);s=players.get(selected);self.selected=s;self.updating=True
            names=sorted(players)
            if names!=self.names:
                self.combo.remove_all();self.combo.append('auto','AUTO · aktiver Player')
                for name in names:self.combo.append(name,name[len(PREFIX):])
                self.names=names
            if self.combo.get_active_id()!=(self.manual or 'auto'):self.combo.set_active_id(self.manual or 'auto')
            self.updating=False
            self.title.set_text(s['title'] if s else 'Kein Player aktiv');self.artist.set_text(s['artist'] if s else 'SONE oder anderen MPRIS-Player öffnen');self.album.set_text(s['album'] if s else '');self.status.set_text((s['name'][len(PREFIX):]+' · '+s['status']) if s else 'MPRIS')
            self.footer.set_text(error or 'MPRIS · Lokale Sitzung · keine Audioausgabe')
            self.update_art(s['art'] if s else '')
            for k,b in self.buttons.items():b.set_sensitive(bool(command(s,k)))
            self.buttons['toggle'].set_label('Ⅱ' if s and s['status']=='Playing' else '▶');self.buttons['shuffle'].set_label('Shuffle ✓' if s and s['shuffle'] else 'Shuffle');self.buttons['loop'].set_label({'Track':'Repeat 1','Playlist':'Repeat ✓'}.get(s['loop'] if s else None,'Repeat'))
            # Do not fight the slider while the user is dragging.
            if not self.seek.drag_target:self.seek.set_value(100*s['position']/s['length'] if s and s['position'] is not None and s['length'] else 0)
            self.seek.set_sensitive(bool(s and s['seek']));self.times.set_text(duration(s['position'] if s else None)+' / '+duration(s['length'] if s else None))
            if not self.volume.drag_target:self.volume.set_value(100*s['volume'] if s and s['volume'] is not None else 0)
            self.volume.set_sensitive(bool(command(s,'volume',.5)));self.vol_text.set_text(f'{s["volume"]*100:.0f}%' if s and s['volume'] is not None else 'N/A')
            if self.pending:
                old,action,value=self.pending;self.pending=None
                if s and same_target(old,s,action):self.act(action,value)
            return False
        def act(self,action,value=None):
            s=self.selected
            if not command(s,action,value):return
            if self.busy:
                self.pending=(s,action,value);return
            self.busy=True
            def work():
                err=''
                try:Bus(Gio,GLib).perform(s,action,value)
                except Exception:err='Player hat Aktion abgelehnt'
                GLib.idle_add(self.after_action,err)
            threading.Thread(target=work,daemon=True).start()
        def after_action(self,err):
            self.busy=False
            if self.win:
                if err:self.footer.set_text(err)
                else:self.tick()
            return False
        def update_art(self,url):
            key=(url,self.remote);self.want_art=key
            if key==self.art_key:return
            self.image.set_from_icon_name('audio-x-generic',Gtk.IconSize.DIALOG);self.image.set_pixel_size(104)
            if self.art_busy:return
            self.art_key=key
            if not cover_kind(url) or (cover_kind(url)=='tidal' and not self.remote):return
            self.art_busy=True
            def work():GLib.idle_add(self.art_done,key,cover_bytes(*key))
            threading.Thread(target=work,daemon=True).start()
        def art_done(self,key,data):
            self.art_busy=False
            if not self.win:return False
            if key!=self.want_art:self.update_art(self.want_art[0]);return False
            if data:
                try:
                    loader=GdkPixbuf.PixbufLoader();loader.connect('size-prepared',lambda l,w,h:l.set_size(max(1,round(w*108/max(w,h))),max(1,round(h*108/max(w,h)))));loader.write(data);loader.close();self.image.set_from_pixbuf(loader.get_pixbuf())
                except (GLib.Error,ValueError):pass
            return False
    return Music().run([])

if __name__=='__main__':raise SystemExit(main())
