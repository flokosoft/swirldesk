#!/usr/bin/env python3
"""Mock portal setup, and exercise exact 1.2.0 retirement in isolated HOME as non-root."""
import json, os, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=Path(sys.argv[1]).resolve()
def run(root,home,*args):
    p=subprocess.run([sys.executable,str(root/'master/install.py'),*args],env={**os.environ,'HOME':str(home),'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True,timeout=60)
    assert p.returncode==0,p.stdout+p.stderr
    return p.stdout+p.stderr
with tempfile.TemporaryDirectory() as d:
    home=Path(d); run(BASE,home,'--fresh','--no-packages'); installed=home/'.config/swirldesk'
    manifest=json.loads((ROOT/'master/manifest.json').read_text()); retired=manifest['retired']
    assert not (ROOT/'plasma').exists() and len(retired)==314
    # Keep one modified project file and one real legacy relative alias.
    modified=installed/'plasma/matrix/manage.py'; modified.write_text('# local edit\n')
    alias=installed/'plasma/field/icons/SwirlDesk-FIELD-Plasma/scalable/places/folder-documents.svg'; alias.unlink();alias.symlink_to('folder.svg')
    profile=home/'.config/hypr/swirldesk-dock.json';profile.write_text('test profile\n')
    out=run(ROOT,home,'--upgrade','--no-packages','--dry-run');assert 'DRY RUN' in out and 'plasma/matrix/manage.py (retired, local copy retained)' in out and alias.is_symlink()
    run(ROOT,home,'--upgrade','--no-packages'); assert modified.read_text()=='# local edit\n' and not alias.is_symlink() and not alias.exists();assert profile.read_text()=='test profile\n'
    for r in retired:
        if r!='plasma/matrix/manage.py': assert not (installed/r).exists() and not (installed/r).is_symlink(),r
    backups=list((home/'.local/state/swirldesk/master-backups').glob('*/files/plasma/field/icons/SwirlDesk-FIELD-Plasma/scalable/places/folder-documents.svg'));assert len(backups)==1 and backups[0].is_symlink()
    run(ROOT,home,'--upgrade','--no-packages');print('PASS: 1.2.0 upgrade, known retirement, alias backup, local edit/profile retention, repeat')
with tempfile.TemporaryDirectory() as d:
    home=Path(d); run(ROOT,home,'--fresh','--no-packages');assert not (home/'.config/swirldesk/plasma').exists();print('PASS: fresh Hyprland-only source install')
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d); log=tmp/'calls'; env={**os.environ,'PATH':str(tmp)+':'+os.environ['PATH'],'CALLS':str(log),'XDG_CURRENT_DESKTOP':'Hyprland','WAYLAND_DISPLAY':'wayland-1','HYPRLAND_INSTANCE_SIGNATURE':'test'}
    for name in ('dbus-update-activation-environment','systemctl','busctl'):
        p=tmp/name;p.write_text('#!/bin/sh\nprintf "%s %s\\n" "${0##*/}" "$*" >> "$CALLS"\n[ "${FAIL:-}" != "${0##*/}" ]\n');p.chmod(0o755)
    p=subprocess.run(['bash',str(ROOT/'scripts/session-portal.sh')],env=env,capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
    calls=log.read_text().splitlines();assert len(calls)==7 and calls[0].startswith('dbus-update-activation-environment --systemd') and 'XDG_SESSION_TYPE' in calls[0] and 'stop xdg-desktop-portal.service' in calls[1] and 'stop xdg-desktop-portal-gtk.service xdg-desktop-portal-hyprland.service' in calls[2] and 'reset-failed xdg-desktop-portal*.service' in calls[3] and 'start xdg-desktop-portal-gtk.service xdg-desktop-portal-hyprland.service' in calls[4] and 'start xdg-desktop-portal.service' in calls[5] and calls[6].startswith('busctl ')
    p=subprocess.run(['bash',str(ROOT/'scripts/session-portal.sh')],env={**env,'FAIL':'busctl'},capture_output=True,text=True);assert p.returncode==1 and 'fortgesetzt' in p.stdout
    print('PASS: portal command order and bounded settings failure path (mocked)')
