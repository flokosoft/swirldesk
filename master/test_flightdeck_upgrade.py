#!/usr/bin/env python3
"""Isolated fresh and 1.6.0 -> 1.7.0 install regression; optional pilot upgrades.
Usage: python3 -B master/test_flightdeck_upgrade.py /path/to/1.6.0 [test1-dir test2-dir]
No user session, sudo, external repositories or real service commands.
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BASE=Path(sys.argv[1]).resolve();assert (BASE/'VERSION').read_text().strip()=='1.6.0'
PILOTS=[Path(p).resolve() for p in sys.argv[2:]]
def snap(root):
    return {str(p.relative_to(root)):('link',os.readlink(p)) if p.is_symlink() else ('file',p.stat().st_mode&0o777,hashlib.sha256(p.read_bytes()).hexdigest()) for p in root.rglob('*') if p.is_symlink() or p.is_file()}
def run(home,script,*args,ok=True,extra=None):
    env={**os.environ,'HOME':str(home),'XDG_STATE_HOME':str(home/'.local/state'),'XDG_DATA_HOME':str(home/'.local/share'),'XDG_RUNTIME_DIR':str(home/'runtime'),'PYTHONDONTWRITEBYTECODE':'1',**(extra or {})}
    p=subprocess.run([sys.executable,'-B',str(script),*args],env=env,capture_output=True,text=True,timeout=60)
    assert (p.returncode==0)==ok,p.stdout+p.stderr
    return p.stdout+p.stderr
def choose(h,r,t):
    # No real commands: explicit stubs for all session side effects.
    b=h/'fake-bin';b.mkdir(exist_ok=True)
    for name,script in {'pkill':'exit 0','gsettings':'exit 0','notify-send':'exit 0','gdbus':'echo true','hyprctl':'echo "$*" >> "$HOME/hypr.log"','fuzzel':'cat >/dev/null; echo "$CHOICE"','swaybg':'exit 0','dunst':'exit 0','busctl':'exit 1','fastfetch':'echo "$*"','dunstctl':'exit 1'}.items():
        f=b/name;f.write_text('#!/bin/sh\n'+script+'\n');f.chmod(0o755)
    # Isolated fixture only: never replace actual user's restart implementation.
    (r/'scripts/waybar-restart.py').write_text('pass\n');d=r/'scripts/dunst-start.sh';d.write_text('#!/bin/sh\nexit 0\n');d.chmod(0o755)
    (r/'scripts/greet-theme.py').write_text('pass\n')
    env={**os.environ,'HOME':str(h),'PATH':str(b)+':'+os.environ['PATH'],'CHOICE':t,'XDG_RUNTIME_DIR':str(h/'runtime'),'XDG_STATE_HOME':str(h/'.local/state'),'PYTHONDONTWRITEBYTECODE':'1','XDG_DATA_HOME':str(h/'.local/share')}
    result=subprocess.run(['bash',str(r/'scripts/theme-switcher.sh')],env=env,capture_output=True,text=True,timeout=25)
    assert result.returncode==0,result.stdout+result.stderr
    assert (r/'state/current_theme_name').read_text().strip()==t
def fresh():
    with tempfile.TemporaryDirectory(prefix='sd17-fresh-') as name:
        h=Path(name);(h/'runtime').mkdir()
        # Even a regular file at a reserved icon name must survive.
        local=h/'.local/share/icons/SwirlDesk-FLIGHTDECK';local.parent.mkdir(parents=True);local.write_bytes(b'private')
        run(h,ROOT/'master/install.py','--fresh','--no-packages')
        r=h/'.config/swirldesk';assert local.read_bytes()==b'private'
        # Resolve deliberate fixture conflict before selecting theme.
        local.unlink();local.symlink_to(r/'themes/swirldesk-flightdeck/icons/SwirlDesk-FLIGHTDECK')
        state=r/'state';assert (state/'current_theme_name').read_text().strip()=='swirldesk-debian'
        assert (h/'.icons/SwirlDesk-Flightdeck-Cursors').is_symlink()
        choose(h,r,'swirldesk-flightdeck');assert (h/'.config/waybar/config').resolve()==r/'themes/swirldesk-flightdeck/waybar/config'
        assert (state/'current_wallpaper').read_text().strip()==str(r/'wallpapers/Flightdeck/cruise-dawn.png')
        assert (h/'.config/fastfetch/config.jsonc').resolve()==r/'themes/swirldesk-flightdeck/fastfetch/config.jsonc'
        assert 'setcursor SwirlDesk-Flightdeck-Cursors 24' in (h/'hypr.log').read_text()
        # Restore previous wallpaper exactly on immediate return.
        choose(h,r,'swirldesk-debian')
        print('PASS fresh no-packages; local icon conflict retained; mock theme selection/cursor/wallpaper/fastfetch/reselect')
def upgrade(n):
    with tempfile.TemporaryDirectory(prefix=f'sd17-up{n}-') as name:
        h=Path(name);(h/'runtime').mkdir()
        run(h,BASE/'master/install.py','--fresh','--no-packages')
        r=h/'.config/swirldesk';s=r/'state'
        for pilot in PILOTS[:n]:run(h,pilot/'flightdeck.py','apply')
        t='swirldesk-flightdeck' if n else 'swirldesk-tseries'
        (s/'current_theme').unlink();(s/'current_theme').symlink_to(r/'themes'/t);(s/'current_theme_name').write_text(t+'\n')
        # Standard protected files, exact SSC binding, private DB/profile/state.
        env=r/'hypr/conf/environment.conf';env.write_bytes(env.read_bytes()+b'\n# private env\n')
        bind=r/'hypr/conf/keybinds.conf';bind.write_bytes(bind.read_bytes().replace(b'$browser = firefox\n',b'$browser = /usr/local/bin/ssc-firefox\n',1))
        dock=h/'.config/hypr/swirldesk-dock.conf';dock.write_text('# private dock')
        profile=h/'.mozilla/firefox/test.default';(profile/'chrome').mkdir(parents=True);(profile/'prefs.js').write_text('private prefs');(profile/'chrome/userChrome.css').write_text('private css')
        notes=h/'.local/share/swirldesk-notes/notes.sqlite3';notes.parent.mkdir(parents=True);notes.write_bytes(b'private notes fixture')
        artwork=h/'local-wallpaper.png';artwork.write_bytes(b'private wallpaper');(s/'current_wallpaper').write_text(str(artwork)+'\n')
        private=r/'local/wg-private.conf';private.parent.mkdir();private.write_text('private configuration')
        keep=[env,bind,dock,profile/'prefs.js',profile/'chrome/userChrome.css',notes,artwork,s/'current_wallpaper',private]
        old={p:p.read_bytes() for p in keep}
        prior_themes={str(p.relative_to(r)):snap(p) for p in (r/'themes').iterdir() if p.name!='swirldesk-flightdeck'}
        # Unknown managed edit must not be overwritten. Restore fixture only.
        mod=r/'scripts/wg-status.sh';b=mod.read_bytes();mod.write_bytes(b+b'\n# unknown local WG\n')
        before=snap(r);assert 'CONFLICT' in run(h,ROOT/'master/install.py','--upgrade','--no-packages','--dry-run',ok=False);assert before==snap(r);mod.write_bytes(b)
        for k in range(2):
            before=snap(r);assert 'DRY RUN' in run(h,ROOT/'master/install.py','--upgrade','--no-packages','--dry-run')
            assert snap(r)==before
            run(h,ROOT/'master/install.py','--upgrade','--no-packages')
            assert (r/'VERSION').read_text().strip()==(ROOT/'VERSION').read_text().strip()
            assert (s/'current_theme').resolve()==r/'themes'/t
            assert all(p.read_bytes()==data for p,data in old.items())
            assert all(snap(r/p)==data for p,data in prior_themes.items())
            assert (h/'.local/share/icons/SwirlDesk-FLIGHTDECK').resolve()==r/'themes/swirldesk-flightdeck/icons/SwirlDesk-FLIGHTDECK'
            assert (h/'.icons/SwirlDesk-Flightdeck-Cursors').is_symlink()
        print(f'PASS public 1.6.0 + {n} pilot(s) dry-run/upgrade/repeat; private SSC/dock/notes/profile/wallpaper/unknown WG guard; six theme trees unchanged')
fresh()
for n in range(len(PILOTS)+1):upgrade(n)
