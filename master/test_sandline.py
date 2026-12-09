#!/usr/bin/env python3
"""Mock desktop calls; no actual graphical session or user config changes."""
from test_theme_defaults import ThemeDefaults, ROOT
import shutil, subprocess, unittest

class Sandline(ThemeDefaults):
    def setUp(self):
        super().setUp()
        shutil.copytree(ROOT/'fastfetch',self.root/'fastfetch')
        shutil.copytree(ROOT/'bin',self.root/'bin')
        self.stub(self.bin/'fastfetch','printf "%s\\n" "$@"')
        self.stub(self.bin/'gsettings','printf "%s\\n" "$*" >> "$HOME/gsettings.log"')
        self.fetch=self.home/'.config/fastfetch/config.jsonc'
        self.fetch.parent.mkdir()
        self.fetch.symlink_to(self.root/'fastfetch/config.jsonc')
        self.sand=self.root/'themes/swirldesk-sandline'

    def test_sandline_roundtrip(self):
        self.select('sandline')
        self.assert_wallpaper(str(self.root/'wallpapers/Sandline/dune-horizon.jpg'))
        self.assertEqual(self.fetch.resolve(),self.sand/'fastfetch/config.jsonc')
        for path, dest in [('kitty/kitty.conf','kitty/kitty.conf'),('fuzzel/fuzzel.ini','fuzzel/fuzzel.ini'),('dunst/dunstrc','dunst/dunstrc'),('gtk-3.0/gtk.css','gtk/gtk-3.css'),('gtk-4.0/gtk.css','gtk/gtk-4.css'),('hypr/hyprlock.conf','hyprlock/hyprlock.conf')]:
            self.assertEqual((self.home/'.config'/path).resolve(),self.sand/dest)
        self.assertTrue((self.home/'.local/share/icons/SwirlDesk-SANDLINE').is_dir())
        output=subprocess.check_output(['bash',str(self.root/'bin/swirlfetch'),'--pipe'],env=self.env,text=True).splitlines()
        self.assertEqual(output,['--config',str(self.sand/'fastfetch/config.jsonc'),'--pipe'])
        self.select('graphite')
        self.assertEqual(self.fetch.resolve(),self.root/'fastfetch/config.jsonc')
        self.assertEqual((self.home/'.config/gtk-3.0/gtk.css').resolve(),self.root/'themes/swirldesk-graphite/gtk/gtk-3.css')
        self.assertIn('icon-theme SwirlDesk-GRAPHITE',(self.home/'gsettings.log').read_text())
        self.select('field'); self.select('sandline'); self.select('matrix'); self.select('sandline'); self.select('debian')

    def test_private_fetch_preserved(self):
        self.fetch.unlink(); self.fetch.write_text('private config\n')
        self.select('sandline'); self.select('graphite')
        self.assertEqual(self.fetch.read_text(),'private config\n')
        self.assertFalse(self.fetch.is_symlink())

    def test_sandline_wallpaper_recovery(self):
        self.select('sandline'); self.cache.unlink()
        self.run_script('wallpaper-restore.sh')
        self.assert_wallpaper(str(self.root/'wallpapers/Sandline/dune-horizon.jpg'))
        self.cache.write_text(str(self.custom)); self.run_script('wallpaper-restore.sh')
        self.assert_wallpaper(str(self.custom))

if __name__=='__main__': unittest.main()
