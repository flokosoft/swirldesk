#!/usr/bin/env python3
"""Public 1.7.0 -> 1.7.1 regression; temporary HOME, no packages/system writes.

Run unprivileged: python3 -B master/test_flightdeck_hf1_upgrade.py /path/to/1.7.0
"""
import hashlib, os, shutil, subprocess, sys, tempfile
from pathlib import Path
assert os.getuid()!=0,'Run unprivileged'
ROOT=Path(__file__).resolve().parents[1]
BASE=Path(sys.argv[1]).resolve()
assert (BASE/'VERSION').read_text().strip()=='1.7.0'
VERSION=(ROOT/'VERSION').read_text().strip()
assert VERSION=='1.7.1'
HOTFIX=(
    'greetd/flightdeck-vt-palette','greetd/swirldesk-themed-greet',
    'greetd/swirldesk-themed-greet-v3','scripts/greet-theme-install.sh',
    'scripts/greet-theme-menu.sh','scripts/greet-theme.py','scripts/theme-switcher.sh',
    'themes/swirldesk-flightdeck/gtk/gtk-3.css','themes/swirldesk-flightdeck/gtk/gtk-4.css',
)
def snap(root):
    return {str(p.relative_to(root)):('link',os.readlink(p)) if p.is_symlink() else ('file',p.stat().st_mode&0o777,hashlib.sha256(p.read_bytes()).hexdigest()) for p in root.rglob('*') if p.is_symlink() or p.is_file()}
def run(home,source,*args,ok=True):
    env={**os.environ,'HOME':str(home),'XDG_CONFIG_HOME':str(home/'.config'),'XDG_STATE_HOME':str(home/'.local/state'),'XDG_DATA_HOME':str(home/'.local/share'),'XDG_RUNTIME_DIR':str(home/'runtime'),'PYTHONDONTWRITEBYTECODE':'1'}
    p=subprocess.run([sys.executable,'-B',str(source/'master/install.py'),*args],env=env,capture_output=True,text=True,timeout=60)
    assert (p.returncode==0)==ok,p.stdout+p.stderr
    return p.stdout+p.stderr
for hotfix in (False,True):
    with tempfile.TemporaryDirectory(prefix='sd171-upgrade-') as name:
        h=Path(name);(h/'runtime').mkdir()
        run(h,BASE,'--fresh','--no-packages')
        r=h/'.config/swirldesk';s=r/'state'
        t='swirldesk-flightdeck'
        (s/'current_theme').unlink();(s/'current_theme').symlink_to(r/'themes'/t);(s/'current_theme_name').write_text(t+'\n')
        if hotfix:
            # Model the exact accepted desktop delta; leave VERSION and installed manifest at 1.7.0.
            for rel in HOTFIX:shutil.copy2(ROOT/rel,r/rel)
        # Keep the protected desktop files and representative personal data.
        env=r/'hypr/conf/environment.conf';env.write_bytes(env.read_bytes()+b'\n# local environment\n')
        bind=r/'hypr/conf/keybinds.conf';bind.write_bytes(bind.read_bytes().replace(b'$browser = firefox\n',b'$browser = /usr/local/bin/ssc-firefox\n',1))
        dock=h/'.config/hypr/swirldesk-dock.conf';dock.write_text('# private dock')
        profile=h/'.mozilla/firefox/test.default';(profile/'chrome').mkdir(parents=True);(profile/'prefs.js').write_text('private prefs');(profile/'chrome/userChrome.css').write_text('private CSS')
        notes=h/'.local/share/swirldesk-notes/notes.sqlite3';notes.parent.mkdir(parents=True);notes.write_bytes(b'local notes')
        picture=h/'private-wallpaper.png';picture.write_bytes(b'private wallpaper');(s/'current_wallpaper').write_text(str(picture)+'\n')
        private=r/'local/wg-private.conf';private.parent.mkdir();private.write_text('private WG')
        keep=[env,bind,dock,profile/'prefs.js',profile/'chrome/userChrome.css',notes,picture,s/'current_wallpaper',private]
        old={p:p.read_bytes() for p in keep}
        prior_themes={str(p.relative_to(r)):snap(p) for p in (r/'themes').iterdir() if p.name!='swirldesk-flightdeck'}
        # A local edit and a private art variant each must stop the upgrade.
        for rel in ('scripts/wg-status.sh','themes/swirldesk-tseries/fastfetch/industrial.png'):
            p=r/rel;original=p.read_bytes();p.write_bytes(original+b'private local variant')
            before=snap(r)
            assert 'CONFLICT' in run(h,ROOT,'--upgrade','--no-packages','--dry-run',ok=False)
            assert before==snap(r)
            p.write_bytes(original)
        for k in range(2):
            before=snap(r)
            assert 'DRY RUN' in run(h,ROOT,'--upgrade','--no-packages','--dry-run')
            assert before==snap(r)
            run(h,ROOT,'--upgrade','--no-packages')
            assert (r/'VERSION').read_text().strip()==VERSION
            assert (s/'current_theme').resolve()==r/'themes'/t
            assert all(p.read_bytes()==data for p,data in old.items())
            assert all(snap(r/p)==data for p,data in prior_themes.items())
            for rel in HOTFIX:
                p=r/rel;q=ROOT/rel
                assert p.read_bytes()==q.read_bytes() and p.stat().st_mode&0o777==q.stat().st_mode&0o777
            for major in (3,4):
                assert (h/f'.config/gtk-{major}.0/gtk.css').resolve()==r/f'themes/{t}/gtk/gtk-{major}.css'
        print('PASS 1.7.0'+(' + accepted HF1' if hotfix else '')+' dry-run / upgrade / repeat / nine runtime paths / private data & artwork conflict protection / six themes / GTK links')
with tempfile.TemporaryDirectory(prefix='sd171-fresh-') as name:
    h=Path(name);(h/'runtime').mkdir()
    run(h,ROOT,'--fresh','--no-packages')
    r=h/'.config/swirldesk'
    assert (r/'VERSION').read_text().strip()==VERSION
    assert (r/'state/current_theme_name').read_text().strip()=='swirldesk-debian'
    for rel in HOTFIX:assert (r/rel).read_bytes()==(ROOT/rel).read_bytes()
    print('PASS 1.7.1 fresh --no-packages; seven-theme runtime files installed, default DEBIAN')
