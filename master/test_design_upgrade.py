#!/usr/bin/env python3
"""Exact TEST 5 -> TEST 6 in isolated unprivileged HOME."""
import os, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=Path(sys.argv[1]).resolve()
assert (BASE/'VERSION').read_text().strip()=='1.4.0-test.5'
def run(root,home,*args,ok=True):
    p=subprocess.run([sys.executable,str(root/'master/install.py'),*args],env={**os.environ,'HOME':str(home),'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True,timeout=60)
    assert (p.returncode==0)==ok,p.stdout+p.stderr
    return p.stdout+p.stderr
with tempfile.TemporaryDirectory() as d:
    h=Path(d);r=h/'.config/swirldesk';run(BASE,h,'--fresh','--no-packages')
    binding=r/'hypr/conf/keybinds.conf';src=binding.read_bytes();custom=src.replace(b'$browser = firefox\n',b'$browser = /usr/local/bin/ssc-firefox\n',1);assert src!=custom;binding.write_bytes(custom)
    state=r/'state';(state/'current_theme').unlink();(state/'current_theme').symlink_to(r/'themes/swirldesk-sandline');(state/'current_theme_name').write_text('swirldesk-sandline\n')
    dock=h/'.config/hypr/swirldesk-dock.conf';dock.write_text('# private profile\n')
    local=r/'hypr/conf/windowrules.conf';local.write_bytes(local.read_bytes()+b'\n# private rule\n');saved=local.read_bytes()
    prompt=h/'.config/starship.toml';prompt.unlink(missing_ok=True);prompt.write_text('private prompt')
    assert 'DRY RUN' in run(ROOT,h,'--upgrade','--no-packages','--dry-run');assert (r/'VERSION').read_text().strip()=='1.4.0-test.5'
    for _ in range(2):
        run(ROOT,h,'--upgrade','--no-packages');assert binding.read_bytes()==custom and local.read_bytes()==saved and dock.read_text()=='# private profile\n';assert (state/'current_theme_name').read_text().strip()=='swirldesk-sandline';assert (r/'VERSION').read_text().strip()=='1.4.0-test.6';assert (r/'scripts/sandline-control-open.sh').is_file()
    assert prompt.read_text()=='private prompt';assert (h/'.local/share/icons/SwirlDesk-Sandline-Cursors').is_symlink();assert (h/'.local/bin/swirl-qt').is_symlink()
    binding.write_bytes(custom+b'\n# unknown\n');assert 'CONFLICT hypr/conf/keybinds.conf' in run(ROOT,h,'--upgrade','--no-packages','--dry-run',ok=False)
    print('PASS: TEST 5 dry-run, upgrade, repeat, SSC/local windowrules/dock/theme retained, unknown keybind edit blocked')
