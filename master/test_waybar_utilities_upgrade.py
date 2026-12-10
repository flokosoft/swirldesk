#!/usr/bin/env python3
"""Exact 1.4.0 FINAL, 1.4.1-test.1 TEST 2 or 1.4.1 upgrade, preserving private profiles and SSC binding."""
import os, subprocess, sys, tempfile, sqlite3, importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BASE=Path(sys.argv[1]).resolve();assert (BASE/'VERSION').read_text().strip() in ('1.4.0','1.4.1-test.1','1.4.1-test.2','1.4.1','1.4.2-test.1')
def run(root,home,*args):
    p=subprocess.run([sys.executable,str(root/'master/install.py'),*args],env={**os.environ,'HOME':str(home),'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True,timeout=60);assert p.returncode==0,p.stdout+p.stderr;return p.stdout
with tempfile.TemporaryDirectory() as d:
    h=Path(d);r=h/'.config/swirldesk';run(BASE,h,'--fresh','--no-packages')
    active=r/'state/current_theme';active.unlink();active.symlink_to(r/'themes/swirldesk-sandline');(r/'state/current_theme_name').write_text('swirldesk-sandline\n');
    env=r/'hypr/conf/environment.conf';env.write_bytes(env.read_bytes()+b'\n# private env\n');saved=env.read_bytes()
    binding=r/'hypr/conf/keybinds.conf';binding.write_bytes(binding.read_bytes().replace(b'$browser = firefox\n',b'$browser = /usr/local/bin/ssc-firefox\n',1));custom=binding.read_bytes()
    dock=h/'.config/hypr/swirldesk-dock.conf';dock.write_text('# private monitor\n')
    profile=h/'.mozilla/firefox/test.default';(profile/'chrome').mkdir(parents=True);files={'prefs.js':'private prefs','user.js':'private hardening','chrome/userChrome.css':'private CSS'}
    for rel,value in files.items():(profile/rel).write_text(value)
    art=['themes/swirldesk-sandline/fastfetch/desert.png','wallpapers/Sandline/dune-horizon.jpg']; originals={x:(r/x).read_bytes() for x in art}
    for theme in ('field','matrix','debian','graphite'):
        for p in (r/'themes'/('swirldesk-'+theme)).rglob('*'):
            if p.is_file(): originals[str(p.relative_to(r))]=p.read_bytes()
    spec=importlib.util.spec_from_file_location('notes',ROOT/'scripts/sandline-notes.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    db=h/'.local/share/swirldesk-notes/notes.sqlite3';store=mod.Store(db);note=store.create('note');store.save(note,'Private','Secret local note','',True,False);task=store.create('task');store.save(task,'Private task','Keep this','Personal',False,True);store.close();data=db.read_bytes()
    assert 'DRY RUN' in run(ROOT,h,'--upgrade','--no-packages','--dry-run');assert (r/'VERSION').read_text().strip()==(BASE/'VERSION').read_text().strip()
    for _ in range(2):
        run(ROOT,h,'--upgrade','--no-packages');assert env.read_bytes()==saved and binding.read_bytes()==custom and dock.read_text()=='# private monitor\n';assert (r/'VERSION').read_text().strip()==(ROOT/'VERSION').read_text().strip();assert (h/'.local/bin/swirl-system').resolve()==r/'bin/swirl-system'
        assert db.read_bytes()==data
        assert active.resolve()==r/'themes/swirldesk-sandline' and (r/'state/current_theme_name').read_text().strip()=='swirldesk-sandline'
        for rel,value in files.items():assert (profile/rel).read_text()==value
        for rel,value in originals.items():assert (r/rel).read_bytes()==value
    assert (r/'scripts/sandline-system.py').read_bytes()==(BASE/'scripts/sandline-system.py').read_bytes()
    assert (r/'scripts/sandline-music.py').read_bytes()==(BASE/'scripts/sandline-music.py').read_bytes()
    assert (r/'scripts/sandline-notes.py').read_bytes()==(BASE/'scripts/sandline-notes.py').read_bytes()
    assert (r/'themes/swirldesk-sandline/waybar/config').read_bytes()==(ROOT/'themes/swirldesk-sandline/waybar/config').read_bytes()
    assert (r/'themes/swirldesk-sandline/waybar/style.css').read_bytes()==(ROOT/'themes/swirldesk-sandline/waybar/style.css').read_bytes()
    assert (r/'themes/swirldesk-sandline/hypr/appearance.conf').read_bytes()==(ROOT/'themes/swirldesk-sandline/hypr/appearance.conf').read_bytes()
    assert (r/'themes/swirldesk-sandline/gtk/gtk-3.css').read_bytes()==(ROOT/'themes/swirldesk-sandline/gtk/gtk-3.css').read_bytes()
    assert (h/'.local/bin/swirl-music').resolve()==r/'bin/swirl-music'
    assert (h/'.local/bin/swirl-notes').resolve()==r/'bin/swirl-notes'
    store=mod.Store(db);assert store.get(note)['body']=='Secret local note';assert store.get(task)['done']==1;store.close()
print('PASS: '+(BASE/'VERSION').read_text().strip()+' dry-run, upgrade, repeat, SSC and private files, wallpaper and Fastfetch, all widget launchers and existing SQLite data')
