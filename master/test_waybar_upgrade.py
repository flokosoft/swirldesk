#!/usr/bin/env python3
"""Disposable HOME upgrade from the exact 1.1.0 release; run unprivileged."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]

def run(root,home,*args,ok=True):
    p=subprocess.run([sys.executable,str(root/'master/install.py'),*args],env={**os.environ,'HOME':str(home)},capture_output=True,text=True)
    assert (p.returncode==0)==ok,p.stdout+p.stderr
    return p.stdout+p.stderr

if __name__=='__main__':
    baseline=Path(sys.argv[1]).resolve()
    assert (baseline/'VERSION').read_text().strip()=='1.1.0'
    with tempfile.TemporaryDirectory() as tmp:
        home=Path(tmp);target=home/'.config/swirldesk';hypr=home/'.config/hypr'
        run(baseline,home,'--fresh','--no-packages')
        profile=hypr/'swirldesk-dock.json';profile.write_text('{"left":"TEST LEFT","right":"TEST RIGHT"}')
        conf=hypr/'swirldesk-dock.conf';conf.write_text('# local rules\n')
        original=(profile.read_bytes(),conf.read_bytes())
        field=target/'themes/swirldesk-field/waybar/config'
        data=json.loads(field.read_text());del data['hyprland/workspaces']['persistent-workspaces']
        # Simulate user's manual fix with different whitespace.
        field.write_text(json.dumps(data,indent=4)+'\n')
        data['hyprland/workspaces']['format']='foreign customization';field.write_text(json.dumps(data))
        before=field.read_bytes();out=run(ROOT,home,'--upgrade','--no-packages','--dry-run',ok=False)
        assert 'CONFLICT themes/swirldesk-field/waybar/config' in out and field.read_bytes()==before
        data['hyprland/workspaces']['format']='{name}';field.write_text(json.dumps(data,indent=4)+'\n')
        assert 'DRY RUN' in run(ROOT,home,'--upgrade','--no-packages','--dry-run')
        run(ROOT,home,'--upgrade','--no-packages')
        assert field.read_bytes()==(ROOT/field.relative_to(target)).read_bytes()
        assert (profile.read_bytes(),conf.read_bytes())==original
        assert (target/'scripts/waybar-restart.py').is_file()
        assert (target/'VERSION').read_text().strip()=='1.1.1'
        run(ROOT,home,'--upgrade','--no-packages')
        print('PASS 1.1.0 + manual FIELD correction -> 1.1.1, repeat upgrade, unknown edit blocked, local profile retained')
