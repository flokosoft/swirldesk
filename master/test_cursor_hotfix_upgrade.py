#!/usr/bin/env python3
"""Upgrade from exact TEST 6; preserve user-created alias and private config."""
import os, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BASE=Path(sys.argv[1]).resolve();assert (BASE/'VERSION').read_text().strip()=='1.4.0-test.6'
NAME='SwirlDesk-Sandline-Cursors'
def run(root,home,*args,ok=True):
    p=subprocess.run([sys.executable,str(root/'master/install.py'),*args],env={**os.environ,'HOME':str(home),'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True,timeout=60);assert (p.returncode==0)==ok,p.stdout+p.stderr;return p.stdout+p.stderr
for manual in (False,True):
    with tempfile.TemporaryDirectory() as d:
        h=Path(d);r=h/'.config/swirldesk';run(BASE,h,'--fresh','--no-packages')
        local=h/'.local/share/icons'/NAME;legacy=h/'.icons'/NAME
        if manual:legacy.parent.mkdir(exist_ok=True);legacy.symlink_to(local)
        env=r/'hypr/conf/environment.conf';env.write_bytes(env.read_bytes()+b'\n# private env\n');saved=env.read_bytes()
        binding=r/'hypr/conf/keybinds.conf';binding.write_bytes(binding.read_bytes().replace(b'$browser = firefox\n',b'$browser = /usr/local/bin/ssc-firefox\n',1));custom=binding.read_bytes()
        dock=h/'.config/hypr/swirldesk-dock.conf';dock.write_text('# private monitor\n')
        assert 'DRY RUN' in run(ROOT,h,'--upgrade','--no-packages','--dry-run');assert legacy.exists()==manual
        for _ in range(2):
            run(ROOT,h,'--upgrade','--no-packages');assert legacy.is_symlink() and legacy.resolve()==local.resolve();assert env.read_bytes()==saved and binding.read_bytes()==custom and dock.read_text()=='# private monitor\n';assert (r/'VERSION').read_text().strip()=='1.4.0-test.6-HF1';assert (r/'hypr/hyprland.conf').read_bytes()==(ROOT/'hypr/hyprland.conf').read_bytes()
            if manual:assert os.readlink(legacy)==str(local)
        print('PASS upgrade/repeat; manual alias='+str(manual)+'; local environment, SSC, dock retained')
