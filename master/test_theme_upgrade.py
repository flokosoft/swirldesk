#!/usr/bin/env python3
"""Upgrade exact 1.1.2 in disposable HOME; run unprivileged."""
import os, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def run(root, home, *args, ok=True):
    p = subprocess.run([sys.executable, str(root/'master/install.py'), *args],
                       env={**os.environ, 'HOME': str(home)}, capture_output=True, text=True, timeout=60)
    assert (p.returncode == 0) == ok, p.stdout + p.stderr
    return p.stdout + p.stderr

if __name__ == '__main__':
    base = Path(sys.argv[1]).resolve()
    assert (base/'VERSION').read_text().strip() == '1.1.2'
    with tempfile.TemporaryDirectory() as d:
        home = Path(d)
        target = home/'.config/swirldesk'
        run(base, home, '--fresh', '--no-packages')
        hypr = home/'.config/hypr'
        profile = hypr/'swirldesk-dock.json'
        profile.write_text('{"left":"TEST LEFT","right":"TEST RIGHT"}')
        conf = hypr/'swirldesk-dock.conf'
        conf.write_text('# local rules\n')
        wallpaper = target/'state/current_wallpaper'
        wallpaper.write_text('/custom/wallpaper.jpg\n')
        originals = [p.read_bytes() for p in (profile, conf, wallpaper)]
        theme = target/'themes/swirldesk-graphite/theme.conf'
        original = theme.read_bytes()
        theme.write_bytes(original+b'\n# local edit\n')
        assert 'CONFLICT themes/swirldesk-graphite/theme.conf' in run(ROOT, home, '--upgrade', '--no-packages', '--dry-run', ok=False)
        assert theme.read_bytes() == original+b'\n# local edit\n'
        theme.write_bytes(original)
        assert 'DRY RUN' in run(ROOT, home, '--upgrade', '--no-packages', '--dry-run')
        run(ROOT, home, '--upgrade', '--no-packages')
        assert (target/'VERSION').read_bytes() == (ROOT/'VERSION').read_bytes()
        for rel in ('themes/swirldesk-graphite/hypr/cursor.conf', 'themes/swirldesk-graphite/hypr/appearance.conf', 'themes/swirldesk-debian/theme.conf', 'themes/swirldesk-graphite/theme.conf', 'scripts/wallpaper-restore.sh'):
            assert (target/rel).read_bytes() == (ROOT/rel).read_bytes(), rel
        assert [p.read_bytes() for p in (profile, conf, wallpaper)] == originals
        run(ROOT, home, '--upgrade', '--no-packages')
        print('PASS 1.1.2 -> 1.1.3, local profile/cache preservation, conflicts, repeat')
