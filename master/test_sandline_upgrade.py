#!/usr/bin/env python3
"""Upgrade exact 1.3.1 in disposable HOME; run unprivileged."""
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
    assert (base/'VERSION').read_text().strip() == '1.3.1'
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
        binding = target/'hypr/conf/keybinds.conf'
        original_binding = binding.read_bytes()
        assert original_binding == (ROOT/'hypr/conf/keybinds.conf').read_bytes()
        customized = original_binding.replace(b'$browser = firefox\n', b'$browser = /usr/local/bin/ssc-firefox\n', 1)
        assert customized != original_binding
        for extra in (customized+b'\n# unknown edit\n', original_binding.replace(b'$browser = firefox', b'$browser = other')):
            binding.write_bytes(extra)
            assert 'CONFLICT hypr/conf/keybinds.conf' in run(ROOT, home, '--upgrade', '--no-packages', '--dry-run', ok=False)
            assert binding.read_bytes() == extra
        binding.write_bytes(customized)
        dry = run(ROOT, home, '--upgrade', '--no-packages', '--dry-run')
        assert 'DRY RUN' in dry and 'KEEP hypr/conf/keybinds.conf (SSC Firefox wrapper retained)' in dry
        assert binding.read_bytes() == customized
        run(ROOT, home, '--upgrade', '--no-packages')
        assert (target/'VERSION').read_bytes() == (ROOT/'VERSION').read_bytes()
        for rel in ('themes/swirldesk-graphite/hypr/cursor.conf', 'themes/swirldesk-graphite/hypr/appearance.conf', 'themes/swirldesk-debian/theme.conf', 'themes/swirldesk-graphite/theme.conf', 'scripts/wallpaper-restore.sh'):
            assert (target/rel).read_bytes() == (ROOT/rel).read_bytes(), rel
        assert [p.read_bytes() for p in (profile, conf, wallpaper)] == originals
        assert (target/'themes/swirldesk-sandline/fastfetch/dunes.txt').is_file()
        assert (home/'.local/share/icons/SwirlDesk-SANDLINE').is_dir()
        assert (target/'state/current_theme_name').read_text().strip() == 'swirldesk-debian'
        run(ROOT, home, '--upgrade', '--no-packages')
        assert binding.read_bytes() == customized
        assert (hypr/'conf/keybinds.conf').read_bytes() == customized
        print('PASS 1.3.1 -> 1.4.0-test.2, SSC binding retained, other conflicts rejected, profile/cache preservation, repeat')
