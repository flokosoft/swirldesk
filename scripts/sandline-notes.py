#!/usr/bin/env python3
"""On-demand GTK3 notes and tasks. Local SQLite, no service or network."""
import os
import json
import re
import sqlite3
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path.home()/'.config/swirldesk'

def active_theme():
    try: return (ROOT/'state/current_theme_name').read_text().strip()
    except OSError: return None

def data_path():
    base = Path(os.environ.get('XDG_DATA_HOME') or Path.home()/'.local/share')
    if not base.is_absolute(): base = Path.home()/'.local/share'
    return base/'swirldesk-notes'/'notes.sqlite3'

def now(): return datetime.now(timezone.utc).isoformat(timespec='microseconds')

class Store:
    def __init__(self,path):
        path=Path(path); path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
        if path.parent.is_symlink() or path.is_symlink() or (path.exists() and not path.is_file()):
            raise OSError('Notizspeicher ist kein regulärer lokaler Pfad')
        old=os.umask(0o077)
        try:
            self.db=sqlite3.connect(path,timeout=2)
            self.db.row_factory=sqlite3.Row
            version=self.db.execute('PRAGMA user_version').fetchone()[0]
            if version==0:
                # Refuse unknown existing schemas rather than take them over.
                if self.db.execute("SELECT 1 FROM sqlite_master WHERE type='table'").fetchone():
                    raise ValueError('Unbekannte Datenbankstruktur')
                with self.db:
                    self.db.execute('BEGIN IMMEDIATE')
                    self.db.execute('CREATE TABLE entries (id INTEGER PRIMARY KEY, kind TEXT NOT NULL CHECK(kind IN (\'note\',\'task\')), title TEXT NOT NULL, body TEXT NOT NULL, category TEXT NOT NULL, pinned INTEGER NOT NULL CHECK(pinned IN (0,1)), done INTEGER NOT NULL CHECK(done IN (0,1)), updated TEXT NOT NULL)')
                    self.db.execute('PRAGMA user_version=1')
            elif version!=1: raise ValueError('Nicht unterstützte Datenbankversion')
            self.db.execute('SELECT id,kind,title,body,category,pinned,done,updated FROM entries LIMIT 0')
        except Exception:
            if hasattr(self,'db'): self.db.close()
            raise
        finally: os.umask(old)
    def close(self): self.db.close()
    def create(self,kind):
        if kind not in ('note','task'): raise ValueError('Unbekannter Typ')
        with self.db:
            return self.db.execute('INSERT INTO entries(kind,title,body,category,pinned,done,updated) VALUES(?,?,?,?,?,?,?)',(kind,'Neue Notiz' if kind=='note' else 'Neue Aufgabe','','',0,0,now())).lastrowid
    def get(self,id):
        row=self.db.execute('SELECT * FROM entries WHERE id=?',(id,)).fetchone()
        return dict(row) if row else None
    def save(self,id,title,body,category,pinned,done):
        with self.db:
            cur=self.db.execute('UPDATE entries SET title=?,body=?,category=?,pinned=?,done=CASE WHEN kind=\'task\' THEN ? ELSE 0 END,updated=? WHERE id=?',(title,body,category,int(bool(pinned)),int(bool(done)),now(),id))
            if cur.rowcount!=1: raise ValueError('Eintrag nicht mehr vorhanden')
    def delete(self,id):
        with self.db: self.db.execute('DELETE FROM entries WHERE id=?',(id,))
    def list(self,kind=None,query='',hide_done=False):
        rows=self.db.execute('SELECT * FROM entries ORDER BY pinned DESC, done ASC, updated DESC, id DESC')
        q=query.casefold().strip()
        return [dict(r) for r in rows if (kind is None or r['kind']==kind) and (not hide_done or not r['done']) and (not q or q in '\n'.join((r['title'],r['body'],r['category'])).casefold())]

def markdown(rows, name='SANDLINE'):
    parts=[f'# {name} Notes & Tasks\n']
    for r in rows:
        title=' '.join(r['title'].split()) or 'Ohne Titel'
        category=' '.join(r['category'].split())
        if r['kind']=='task': parts.append(f"- [{'x' if r['done'] else ' '}] {title}\n")
        else: parts.append(f'## {title}\n')
        if category: parts.append(f'Kategorie: {category}\n')
        if r['body']: parts.append(r['body']+'\n')
    return '\n'.join(parts)

def export(path,rows,name='SANDLINE'):
    # Never overwrite an existing export or follow a destination symlink.
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f: f.write(markdown(rows,name))
    except BaseException:
        Path(path).unlink(missing_ok=True)
        raise

CSS='''window.sand-notes {background:#272825;color:#e8e4da;}
.sand-notes label {color:#e8e4da;}
.sand-notes .brand {color:#d2b48c;font-size:19px;font-weight:bold;}
.sand-notes .muted {color:#b7b0a3;font-size:11px;}
.sand-notes button,.sand-notes entry {background-image:none;background-color:#30312e;color:#e8e4da;border:1px solid #625747;border-radius:6px;padding:5px;box-shadow:none;}
.sand-notes button:hover,.sand-notes button:checked,.sand-notes button.view-active {background:#514638;color:#d2b48c;}
.sand-notes button:disabled {opacity:.45;}
.sand-notes list,.sand-notes textview,.sand-notes textview text {background:#30312e;color:#e8e4da;}
.sand-notes row:selected {background:#514638;color:#e8e4da;}
.sand-notes textview text selection,.sand-notes entry selection {background:#a68a64;color:#222321;}
/* GTK draws check indicators in their own CSS nodes, not as ordinary buttons. */
.sand-notes checkbutton check {
  min-width:16px;min-height:16px;margin-right:5px;
  background-image:none;background-color:#30312e;color:#d2b48c;
  border:1px solid #a68a64;border-radius:4px;box-shadow:none;
  -gtk-icon-shadow:none;
}
.sand-notes checkbutton:hover check {background-color:#45443d;border-color:#d2b48c;}
.sand-notes checkbutton:focus check {outline:1px solid #d2b48c;outline-offset:2px;}
.sand-notes checkbutton check:checked,.sand-notes checkbutton check:indeterminate {
  background-image:none;background-color:#d2b48c;color:#222321;
  border-color:#d2b48c;box-shadow:none;
  -gtk-icon-source:builtin;
}
.sand-notes checkbutton:hover check:checked,.sand-notes checkbutton:hover check:indeterminate {
  background-color:#c4a47c;border-color:#d2b48c;color:#222321;
}
.sand-notes checkbutton:disabled check {background-color:#30312e;border-color:#71675b;color:#b1a99a;opacity:.65;}
.sand-notes checkbutton:disabled check:checked,.sand-notes checkbutton:disabled check:indeterminate {background-color:#71675b;border-color:#71675b;color:#e8e4da;}

'''

TSERIES_CSS = '''window.tseries-notes {background:#141516;color:#e6e6e6;}
.tseries-notes label {color:#e6e6e6;}
.tseries-notes .brand {color:#ff7777;font-size:19px;font-weight:bold;}
.tseries-notes .muted {color:#b7b7ba;font-size:11px;}
.tseries-notes button,.tseries-notes entry {background-image:none;background-color:#1b1d20;color:#e6e6e6;border:1px solid #414348;border-radius:2px;padding:5px;box-shadow:none;}
.tseries-notes button:hover,.tseries-notes button:checked,.tseries-notes button.view-active {background:#602529;color:#ff7777;}
.tseries-notes button:disabled {opacity:.45;}
.tseries-notes list,.tseries-notes textview,.tseries-notes textview text {background:#1b1d20;color:#e6e6e6;}
.tseries-notes row:selected {background:#602529;color:#e6e6e6;}
.tseries-notes textview text selection,.tseries-notes entry selection {background:#8c252c;color:#ffffff;}
/* GTK draws check indicators in their own CSS nodes, not as ordinary buttons. */
.tseries-notes checkbutton check {
  min-width:16px;min-height:16px;margin-right:5px;
  background-image:none;background-color:#1b1d20;color:#ff7777;
  border:1px solid #8c252c;border-radius:2px;box-shadow:none;
  -gtk-icon-shadow:none;
}
.tseries-notes checkbutton:hover check {background-color:#35373b;border-color:#ff7777;}
.tseries-notes checkbutton:focus check {outline:1px solid #ff7777;outline-offset:2px;}
.tseries-notes checkbutton check:checked,.tseries-notes checkbutton check:indeterminate {
  background-image:none;background-color:#8c252c;color:#ffffff;
  border-color:#ff7777;box-shadow:none;
  -gtk-icon-source:builtin;
}
.tseries-notes checkbutton:hover check:checked,.tseries-notes checkbutton:hover check:indeterminate {
  background-color:#a52830;border-color:#ff7777;color:#ffffff;
}
.tseries-notes checkbutton:disabled check {background-color:#1b1d20;border-color:#55575b;color:#b7b7ba;opacity:.65;}
.tseries-notes checkbutton:disabled check:checked,.tseries-notes checkbutton:disabled check:indeterminate {background-color:#55575b;border-color:#55575b;color:#e6e6e6;}


.tseries-notes entry:focus,.tseries-notes button:focus,.tseries-notes textview:focus {outline-color:#ff7777;border-color:#ff7777;}
.tseries-notes searchentry {background-color:#1b1d20;color:#e6e6e6;}
'''

# Keep a single application ID across themes: one editor/controller per session.
PROFILES = {
    'swirldesk-sandline': dict(name='SANDLINE', css=CSS, style='sand-notes', brand='N O T E S  &  T A S K S'),
    'swirldesk-tseries': dict(name='T-SERIES', css=TSERIES_CSS, style='tseries-notes', brand='NOTES & TASKS'),
}

# Additional built-in palettes use the same scoped widget CSS structure.
# One palette registry keeps Music and Notes visually consistent; the reviewed
# SANDLINE and T-SERIES styles above remain independent and unchanged.
for key, palette in json.loads(Path(__file__).with_name('widget-palettes.json').read_text()).items():
    style = key + '-notes'
    css = TSERIES_CSS.replace('tseries-notes', style)
    css = re.sub(r'#[0-9a-f]{6}\b', lambda m: palette['colors'][m.group(0)], css)
    css = css.replace('border-radius:2px', f"border-radius:{palette['radius']}px")
    PROFILES['swirldesk-' + key] = dict(name=palette['name'], css=css, style=style, brand='NOTES & TASKS')

def notes_profile(theme):
    return PROFILES.get(theme)

def main():
    theme=active_theme();profile=notes_profile(theme)
    if os.geteuid()==0 or profile is None: print('Als normaler Benutzer ein unterstütztes SwirlDesk-Theme aktivieren.',file=sys.stderr);return 1
    try:
        import gi
        gi.require_version('Gtk','3.0')
        from gi.repository import Gtk,Gdk,GLib,Pango
    except (ImportError,ValueError) as e: print(f'GTK3 fehlt: {e}',file=sys.stderr);return 1
    class Notes(Gtk.Application):
        def __init__(self):
            super().__init__(application_id='org.swirldesk.SandlineNotes');self.win=None;self.store=None;self.current=None;self.kind='note';self.loading=False;self.dirty=False;self.save_timer=0;self.timer=0
        def label(self,parent,text='',style=None):
            l=Gtk.Label(label=text,xalign=0)
            if style:l.get_style_context().add_class(style)
            parent.pack_start(l,False,False,0);return l
        def button(self,parent,text,callback):
            b=Gtk.Button(label=text);b.connect('clicked',callback);parent.pack_start(b,False,False,0);return b
        def error(self,e):
            self.status.set_text('Nicht gespeichert: '+str(e))
        def do_activate(self):
            if active_theme()!=theme:
                if self.win:self.win.close()
                else:self.quit()
                return
            if self.win:self.win.present();return
            try:self.store=Store(data_path())
            except (OSError,ValueError,sqlite3.Error) as e: print('Notizspeicher: '+str(e),file=sys.stderr);self.quit();return
            w=Gtk.ApplicationWindow(application=self,title=profile['name']+' NOTES');self.win=w;w.set_default_size(710,490);w.get_style_context().add_class(profile['style'])
            w.connect('delete-event',self.before_close);w.connect('destroy',self.closed);w.connect('key-press-event',lambda win,e:(win.close() or True) if e.keyval==Gdk.KEY_Escape else False)
            css=Gtk.CssProvider();css.load_from_data(profile['css'].encode());Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(),css,Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION+10)
            outer=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=9);outer.set_border_width(14);w.add(outer)
            head=Gtk.Box(spacing=8);outer.pack_start(head,False,False,0);self.label(head,profile['brand'],'brand');close=Gtk.Button(label='×');close.connect('clicked',lambda *_:w.close());head.pack_end(close,False,False,0)
            tabs=Gtk.Box(spacing=6);outer.pack_start(tabs,False,False,0);self.notes=Gtk.Button(label='Notizen');self.tasks=Gtk.Button(label='Aufgaben')
            for b,k in ((self.notes,'note'),(self.tasks,'task')):tabs.pack_start(b,True,True,0);b.connect('clicked',lambda _,k=k:self.change_kind(k))
            self.update_view_buttons()
            row=Gtk.Box(spacing=6);outer.pack_start(row,False,False,0);self.search=Gtk.SearchEntry();self.search.set_placeholder_text('Titel, Inhalt, Kategorie …');row.pack_start(self.search,True,True,0);self.search.connect('search-changed',lambda *_:self.filter_changed());self.button(row,'+ Neu',self.new);self.button(row,'Markdown exportieren',self.do_export)
            self.hide=Gtk.CheckButton(label='Erledigte ausblenden');self.hide.connect('toggled',lambda *_:self.filter_changed());outer.pack_start(self.hide,False,False,0)
            pane=Gtk.Paned(orientation=Gtk.Orientation.HORIZONTAL);outer.pack_start(pane,True,True,0);pane.set_position(220)
            scroll=Gtk.ScrolledWindow();scroll.set_policy(Gtk.PolicyType.NEVER,Gtk.PolicyType.AUTOMATIC);scroll.set_size_request(180,-1);pane.pack1(scroll,False,False)
            self.listbox=Gtk.ListBox();self.listbox.set_sort_func(self.sort_rows);self.listbox.connect('row-selected',self.select);scroll.add(self.listbox)
            self.editor=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=6);self.editor.set_margin_start(10);pane.pack2(self.editor,True,False)
            self.label(self.editor,'Titel');self.title=Gtk.Entry();self.editor.pack_start(self.title,False,False,0);self.label(self.editor,'Kategorie / Aufgabenliste');self.category=Gtk.Entry();self.editor.pack_start(self.category,False,False,0)
            flags=Gtk.Box(spacing=12);self.editor.pack_start(flags,False,False,0);self.pin=Gtk.CheckButton(label='Anheften');self.done=Gtk.CheckButton(label='Erledigt');flags.pack_start(self.pin,False,False,0);flags.pack_start(self.done,False,False,0)
            self.label(self.editor,'Markdown-Quelltext / Beschreibung','muted');body=Gtk.ScrolledWindow();self.editor.pack_start(body,True,True,0);self.body=Gtk.TextView();self.body.set_wrap_mode(Gtk.WrapMode.WORD_CHAR);body.add(self.body)
            tools=Gtk.Box(spacing=6);self.editor.pack_start(tools,False,False,0);self.button(tools,'Löschen …',self.remove);self.button(tools,'Eintrag exportieren',lambda *_:self.do_export(None,True))
            self.status=self.label(outer,'Lokaler Speicher · keine Cloud','muted');self.status.set_line_wrap(True)
            for widget,signal in ((self.title,'changed'),(self.category,'changed'),(self.pin,'toggled'),(self.done,'toggled'),(self.body.get_buffer(),'changed')):widget.connect(signal,self.changed)
            w.show_all();self.refresh();self.timer=GLib.timeout_add_seconds(1,self.tick)
        def tick(self):
            if not self.win:return False
            if active_theme()!=theme:self.win.close()
            return bool(self.win)
        def changed(self,*_):
            if self.loading or self.current is None:return
            self.dirty=True;self.status.set_text('Speichert …')
            if self.save_timer:GLib.source_remove(self.save_timer)
            self.save_timer=GLib.timeout_add(350,self.autosave)
        def autosave(self):self.save_timer=0;self.flush();return False
        def flush(self):
            if self.save_timer:GLib.source_remove(self.save_timer);self.save_timer=0
            if not self.dirty:return True
            try:
                b=self.body.get_buffer();self.store.save(self.current,self.title.get_text(),b.get_text(b.get_start_iter(),b.get_end_iter(),True),self.category.get_text(),self.pin.get_active(),self.done.get_active())
            except (sqlite3.Error,ValueError,OSError) as e:self.error(e);return False
            self.dirty=False;self.status.set_text('Gespeichert · lokal')
            # Update visible row without interrupting typing or moving the selection.
            for row in self.listbox.get_children():
                if row.entry_id==self.current:self.row_text(row,self.store.get(self.current));break
            self.listbox.invalidate_sort()
            return True
        def sort_rows(self,a,b,*_):return (a.sort_key>b.sort_key)-(a.sort_key<b.sort_key) if a.sort_key[:2]!=b.sort_key[:2] else (b.sort_key[2:]>a.sort_key[2:])-(b.sort_key[2:]<a.sort_key[2:])
        def row_text(self,row,r):
            row.sort_key=(-r['pinned'],r['done'],r['updated'],r['id'])
            row.title_label.set_text(('✓ ' if r['done'] else '☐ ' if r['kind']=='task' else '')+('◆ ' if r['pinned'] else '')+(r['title'] or 'Ohne Titel'));row.cat_label.set_text(r['category'] or 'Ohne Kategorie')
        def refresh(self,wanted=None):
            self.loading=True
            for child in self.listbox.get_children():self.listbox.remove(child)
            rows=self.store.list(self.kind,self.search.get_text(),self.kind=='task' and self.hide.get_active());selected=None
            for r in rows:
                row=Gtk.ListBoxRow();row.entry_id=r['id'];box=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=2);box.set_border_width(8);row.add(box);row.title_label=self.label(box);row.title_label.set_ellipsize(Pango.EllipsizeMode.END);row.cat_label=self.label(box,'','muted');row.cat_label.set_ellipsize(Pango.EllipsizeMode.END);self.row_text(row,r);self.listbox.add(row)
                if selected is None or r['id']==wanted:selected=row
            self.listbox.show_all();self.hide.set_visible(self.kind=='task');self.done.set_visible(self.kind=='task');self.listbox.select_row(selected);self.loading=False;self.load(selected.entry_id if selected else None)
        def load(self,id):
            self.loading=True;self.current=id;r=self.store.get(id) if id is not None else None;self.editor.set_sensitive(bool(r));self.title.set_text(r['title'] if r else '');self.category.set_text(r['category'] if r else '');self.body.get_buffer().set_text(r['body'] if r else '');self.pin.set_active(bool(r and r['pinned']));self.done.set_active(bool(r and r['done']));self.dirty=False;self.loading=False
        def select(self,_,row):
            if self.loading:return
            if not self.flush():
                self.loading=True;self.listbox.select_row(next((r for r in self.listbox.get_children() if r.entry_id==self.current),None));self.loading=False;return
            self.load(row.entry_id if row else None)
        def filter_changed(self):
            if not self.loading and self.flush():self.refresh(self.current)
        def update_view_buttons(self):
            # Styling normal buttons cannot emit another clicked signal.
            for b,k in ((self.notes,'note'),(self.tasks,'task')):
                ctx=b.get_style_context()
                if self.kind==k:ctx.add_class('view-active')
                else:ctx.remove_class('view-active')
        def change_kind(self,k):
            if k not in ('note','task') or k==self.kind:return
            if not self.flush():return
            self.kind=k;self.refresh();self.update_view_buttons()
        def new(self,*_):
            if not self.flush():return
            try:id=self.store.create(self.kind)
            except (sqlite3.Error,ValueError,OSError) as e:self.error(e);return
            self.loading=True;self.search.set_text('');self.loading=False;self.refresh(id);self.title.grab_focus();self.title.select_region(0,-1)
        def remove(self,*_):
            if self.current is None or not self.flush():return
            d=Gtk.MessageDialog(transient_for=self.win,modal=True,message_type=Gtk.MessageType.QUESTION,buttons=Gtk.ButtonsType.YES_NO,text='Diesen Eintrag endgültig löschen?');ok=d.run()==Gtk.ResponseType.YES;d.destroy()
            if ok:
                try:self.store.delete(self.current);self.refresh();self.status.set_text('Eintrag gelöscht')
                except (sqlite3.Error,OSError) as e:self.error(e)
        def do_export(self,_,single=False):
            if not self.flush():return
            rows=[self.store.get(self.current)] if single and self.current is not None else self.store.list()
            d=Gtk.FileChooserDialog(title='Markdown exportieren',parent=self.win,action=Gtk.FileChooserAction.SAVE);d.add_buttons('Abbrechen',Gtk.ResponseType.CANCEL,'Exportieren',Gtk.ResponseType.OK);d.set_current_name(profile['name'].lower()+'-notizen-'+datetime.now().strftime('%Y%m%d-%H%M%S')+'.md');ok=d.run()==Gtk.ResponseType.OK;path=d.get_filename();d.destroy()
            if ok and path:
                try:export(path,rows,profile['name']);self.status.set_text('Markdown exportiert')
                except OSError as e:self.status.set_text('Export nicht möglich: '+str(e))
        def before_close(self,*_):return not self.flush()
        def closed(self,*_):
            if self.timer:GLib.source_remove(self.timer);self.timer=0
            if self.save_timer:GLib.source_remove(self.save_timer);self.save_timer=0
            self.store.close();self.win=None;self.quit()
    return Notes().run([])

if __name__=='__main__':raise SystemExit(main())
