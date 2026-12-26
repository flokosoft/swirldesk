#!/usr/bin/env python3
"""Exercise actual theme switcher and wallpaper restore with fake desktop commands."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = 'wallpapers/WaveWNord/wave-Dark-nord-debian.jpg'


class ThemeDefaults(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        self.root = self.home / '.config/swirldesk'
        self.state = self.root / 'state'
        self.state.mkdir(parents=True)
        (self.home / '.config/waybar').mkdir()
        (self.root / 'scripts').mkdir()
        for name in ('theme-switcher.sh', 'wallpaper-restore.sh', 'sandline-cursor.sh'):
            shutil.copy2(ROOT / 'scripts' / name, self.root / 'scripts' / name)
        (self.root / 'scripts/waybar-restart.py').write_text('pass\n')
        self.stub(self.root / 'scripts/dunst-start.sh', 'exit 0')
        (self.root / 'themes').mkdir()
        for name in ('debian', 'graphite', 'field', 'matrix', 'sandline', 'tseries'):
            theme = 'swirldesk-' + name
            shutil.copytree(ROOT / 'themes' / theme, self.root / 'themes' / theme)
        # Profile code is unchanged; stub its external desktop interactions here.
        self.stub(self.root / 'scripts/field-wallpaper-profile.sh', 'echo FIELD >> "$HOME/profile.log"')
        self.stub(self.root / 'themes/swirldesk-matrix/visual/profile.sh', 'echo MATRIX >> "$HOME/profile.log"')
        (self.root / 'wallpapers').symlink_to(ROOT / 'wallpapers', target_is_directory=True)
        self.bin = self.home / 'bin'
        self.bin.mkdir()
        for name in ('pkill', 'gsettings', 'hyprctl', 'notify-send', 'gdbus'):
            self.stub(self.bin / name, 'exit 0')
        self.stub(self.bin / 'gdbus', 'echo true')
        self.stub(self.bin / 'fuzzel', 'cat >/dev/null; printf "%s\\n" "$CHOICE"')
        self.stub(self.bin / 'swaybg', 'printf "%s\\n" "$2" >> "$HOME/wallpaper.log"')
        self.env = dict(os.environ, HOME=str(self.home), PATH=str(self.bin)+':'+os.environ['PATH'])
        self.default = str(self.root / DEFAULT)
        self.custom = self.home / 'custom.png'
        self.custom.write_bytes(b'fake custom image')
        self.cache = self.state / 'current_wallpaper'

    def stub(self, path, body):
        path.write_text('#!/bin/sh\n'+body+'\n')
        path.chmod(0o755)

    def run_script(self, name, **env):
        p = subprocess.run(['bash', str(self.root/'scripts'/name)], env=self.env|env,
                           text=True, capture_output=True, timeout=15)
        self.assertEqual(p.returncode, 0, p.stdout+p.stderr)

    def select(self, name):
        self.run_script('theme-switcher.sh', CHOICE='swirldesk-'+name)
        self.assertEqual((self.state/'current_theme_name').read_text().strip(), 'swirldesk-'+name)
        self.assertEqual((self.state/'current_theme').resolve(), self.root/'themes'/('swirldesk-'+name))
        for file in ('config', 'style.css'):
            self.assertEqual((self.home/'.config/waybar'/file).resolve(),
                             self.root/'themes'/('swirldesk-'+name)/'waybar'/file)

    def assert_wallpaper(self, expected):
        self.assertEqual((self.home/'wallpaper.log').read_text().splitlines()[-1], expected)

    def test_graphite_has_core_and_055_compatible_options(self):
        self.select('graphite')
        self.assertTrue((self.state/'current_theme/hypr/cursor.conf').is_file())
        self.assertIn('XCURSOR_THEME,Adwaita', (self.state/'current_theme/hypr/cursor.conf').read_text())
        appearance = (self.state/'current_theme/hypr/appearance.conf').read_text()
        self.assertNotIn('pseudotile =', appearance)
        self.assertNotIn('vfr =', appearance)
        self.assert_wallpaper(self.default)

    def test_switch_from_matrix_ignores_previous_wallpaper(self):
        self.cache.write_text(str(self.custom))
        self.select('matrix')
        self.select('debian')
        self.assertEqual(self.cache.read_text().strip(), self.default)
        self.assert_wallpaper(self.default)
        self.select('graphite')
        self.assertEqual(self.cache.read_text().strip(), self.default)
        self.assert_wallpaper(self.default)

    def test_switch_from_field(self):
        self.select('field')
        self.assertIn('FIELD', (self.home/'profile.log').read_text())
        self.select('debian')
        self.assert_wallpaper(self.default)

    def test_restore_missing_cache(self):
        for theme in ('debian', 'graphite'):
            (self.state/'current_theme_name').write_text('swirldesk-'+theme+'\n')
            self.cache.unlink(missing_ok=True)
            self.run_script('wallpaper-restore.sh')
            self.assert_wallpaper(self.default)
            self.cache.write_text('/missing/wallpaper.jpg\n')
            self.run_script('wallpaper-restore.sh')
            self.assert_wallpaper(self.default)

    def test_restore_preserves_custom_wallpaper(self):
        self.select('graphite')
        self.cache.write_text(str(self.custom)+'\n')
        self.run_script('wallpaper-restore.sh')
        self.assert_wallpaper(str(self.custom))
        self.assertEqual(self.cache.read_text().strip(), str(self.custom))


if __name__ == '__main__':
    unittest.main()
