#!/usr/bin/env python3
"""Unprivileged disposable-HOME fresh/repeat upgrade and monitor safety tests.
Optional --baseline points to the exact pre-integration source archive extracted
by the release builder; the historical manifest need not be consistent.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]

def run(home,*args,ok=True):
    p=subprocess.run([sys.executable,str(ROOT/'master/install.py'),*args],env={**os.environ,'HOME':str(home)},capture_output=True,text=True)
    assert (p.returncode==0)==ok,p.stdout+p.stderr
    return p.stdout+p.stderr

def test(baseline=None,patch=None,manager=None):
    with tempfile.TemporaryDirectory(prefix='swirl-monitor-upgrade-') as tmp:
        home=Path(tmp);target=home/'.config/swirldesk';hypr=home/'.config/hypr'
        run(home,'--fresh','--no-packages')
        conf=hypr/'swirldesk-dock.conf';profile=hypr/'swirldesk-dock.json'
        assert conf.is_file() and conf.read_bytes()==b'' and not profile.exists()
        assert not (home/'.local/state/swirldesk/monitors-active.conf').exists()
        conf.write_text('# private local rules\n');profile.write_text('{"left":"test","right":"test2"}')
        before=(conf.read_bytes(),profile.read_bytes())
        if baseline:
            manifest=json.loads((baseline/'master/manifest.json').read_text())
            for rel in manifest['files']:
                src=baseline/rel;dst=target/rel
                dst.parent.mkdir(parents=True,exist_ok=True);dst.unlink(missing_ok=True)
                if src.is_symlink():dst.symlink_to(os.readlink(src))
                else:shutil.copy2(src,dst)
            shutil.copy2(baseline/'master/manifest.json',target/'master/manifest.json')
            # New files absent from the old version (except previously tested manager).
            for rel in set(json.loads((ROOT/'master/manifest.json').read_text())['files'])-set(manifest['files']):
                (target/rel).unlink(missing_ok=True)
            if patch:
                subprocess.run(['git','apply',str(patch)],cwd=target,check=True)
                shutil.copy2(manager,target/'scripts/monitor-manager.py')
                # User-edited retired profiles must remain inactive and unchanged.
                (target/'hypr/monitors/open.conf').write_text('# local old profile\n')
                (target/'hypr/monitors/docked.conf').write_text('# local old docked profile\n')
        dry=run(home,'--upgrade','--no-packages','--dry-run');assert 'DRY RUN' in dry
        run(home,'--upgrade','--no-packages')
        for name in ('hyprland.conf','conf/autostart.conf','conf/keybinds.conf','conf/monitors.conf'):
            assert (hypr/name).read_bytes()==(ROOT/'hypr'/name).read_bytes()
        assert (conf.read_bytes(),profile.read_bytes())==before
        assert not (target/'scripts/monitor-hotplug-watch.sh').exists()
        if patch:
            assert (target/'hypr/monitors/open.conf').read_text()=='# local old profile\n'
            assert (target/'hypr/monitors/docked.conf').read_text()=='# local old docked profile\n'
        else:
            assert not (target/'hypr/monitors/open.conf').exists()
            assert not (target/'hypr/monitors/docked.conf').exists()
        run(home,'--upgrade','--no-packages')
        marker=target/'hypr/conf/keybinds.conf';old=marker.read_bytes();marker.write_text('# unknown local keybinds\n')
        out=run(home,'--upgrade','--no-packages','--dry-run',ok=False);assert 'CONFLICT hypr/conf/keybinds.conf' in out
        assert marker.read_text()=='# unknown local keybinds\n';marker.write_bytes(old)
        include=hypr/'conf/monitors.conf';include.unlink();include.write_text('# separate personal file\n')
        out=run(home,'--upgrade','--no-packages','--dry-run',ok=False);assert 'manual merge required' in out
        assert include.read_text()=='# separate personal file\n'
        print('PASS: '+('baseline + v0.2 patch' if patch else 'baseline' if baseline else 'fresh/repeat')+'; personal profiles, known retirement, unknown include conflicts')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path);p.add_argument('--patch',type=Path);p.add_argument('--manager',type=Path);a=p.parse_args()
    test(a.baseline,a.patch,a.manager)
