#!/usr/bin/env python3
"""Exact PNG2 upgrade, preserving private profiles and SSC binding."""
import os, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BASE=Path(sys.argv[1]).resolve();assert (BASE/'VERSION').read_text().strip()=='1.4.0-test.6-HF2-PNG2'
def run(root,home,*args):
    p=subprocess.run([sys.executable,str(root/'master/install.py'),*args],env={**os.environ,'HOME':str(home),'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True,timeout=60);assert p.returncode==0,p.stdout+p.stderr;return p.stdout
with tempfile.TemporaryDirectory() as d:
    h=Path(d);r=h/'.config/swirldesk';run(BASE,h,'--fresh','--no-packages')
    env=r/'hypr/conf/environment.conf';env.write_bytes(env.read_bytes()+b'\n# private env\n');saved=env.read_bytes()
    binding=r/'hypr/conf/keybinds.conf';binding.write_bytes(binding.read_bytes().replace(b'$browser = firefox\n',b'$browser = /usr/local/bin/ssc-firefox\n',1));custom=binding.read_bytes()
    dock=h/'.config/hypr/swirldesk-dock.conf';dock.write_text('# private monitor\n')
    profile=h/'.mozilla/firefox/test.default';(profile/'chrome').mkdir(parents=True);files={'prefs.js':'private prefs','user.js':'private hardening','chrome/userChrome.css':'private CSS'}
    for rel,value in files.items():(profile/rel).write_text(value)
    art=['themes/swirldesk-sandline/fastfetch/desert.png','wallpapers/Sandline/dune-horizon.jpg']; originals={x:(r/x).read_bytes() for x in art}
    assert 'DRY RUN' in run(ROOT,h,'--upgrade','--no-packages','--dry-run');assert (r/'VERSION').read_text().strip()==(BASE/'VERSION').read_text().strip()
    for _ in range(2):
        run(ROOT,h,'--upgrade','--no-packages');assert env.read_bytes()==saved and binding.read_bytes()==custom and dock.read_text()=='# private monitor\n';assert (r/'VERSION').read_text().strip()==(ROOT/'VERSION').read_text().strip();assert (h/'.local/bin/swirl-firefox').is_symlink()
        for rel,value in files.items():assert (profile/rel).read_text()==value
        for rel,value in originals.items():assert (r/rel).read_bytes()==value
    cli=r/'bin/swirl-firefox';e={**os.environ,'HOME':str(h),'PYTHONDONTWRITEBYTECODE':'1'}
    subprocess.run([str(cli),'adopt',str(profile)],env=e,check=True,capture_output=True);assert (profile/'chrome/userChrome.css').read_bytes()==(r/'state/current_theme/firefox/userChrome.css').read_bytes();assert (profile/'prefs.js').read_text()==files['prefs.js'];assert (profile/'user.js').read_text()==files['user.js']
    assert next((profile/'chrome').glob('*.bak')).read_text()=='private CSS'
print('PASS: PNG2 dry-run, upgrade, repeat, SSC and private files, wallpaper and Fastfetch, explicit migration')
