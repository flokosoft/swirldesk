#!/usr/bin/env python3
"""Upgrade exact 1.1.1 in disposable HOME; run unprivileged."""
import os, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run(root,home,*args,ok=True):
    p=subprocess.run([sys.executable,str(root/'master/install.py'),*args],env={**os.environ,'HOME':str(home)},capture_output=True,text=True)
    assert (p.returncode==0)==ok,p.stdout+p.stderr
    return p.stdout+p.stderr
if __name__=='__main__':
    base=Path(sys.argv[1]).resolve();assert (base/'VERSION').read_text().strip()=='1.1.1'
    with tempfile.TemporaryDirectory() as d:
        home=Path(d);target=home/'.config/swirldesk';hypr=home/'.config/hypr'
        run(base,home,'--fresh','--no-packages')
        profile=hypr/'swirldesk-dock.json';profile.write_text('{"left":"TEST LEFT","right":"TEST RIGHT"}')
        conf=hypr/'swirldesk-dock.conf';conf.write_text('# local rules\n')
        originals=(profile.read_bytes(),conf.read_bytes())
        manager=target/'scripts/monitor-manager.py';old=manager.read_bytes();manager.write_bytes(old+b'\n# local edit\n')
        assert 'CONFLICT scripts/monitor-manager.py' in run(ROOT,home,'--upgrade','--no-packages','--dry-run',ok=False)
        manager.write_bytes(old)
        assert 'DRY RUN' in run(ROOT,home,'--upgrade','--no-packages','--dry-run')
        run(ROOT,home,'--upgrade','--no-packages');assert (target/'VERSION').read_text().strip()=='1.1.2'
        assert manager.read_bytes()==(ROOT/'scripts/monitor-manager.py').read_bytes()
        assert (profile.read_bytes(),conf.read_bytes())==originals
        run(ROOT,home,'--upgrade','--no-packages');print('PASS exact 1.1.1 -> 1.1.2, local profiles, conflict guard, repeat')
