#!/usr/bin/env python3
"""T-SERIES core: mocked desktop, real theme switcher; no privileged or GUI writes."""
from test_sandline import Sandline, ROOT
import json, re, subprocess, tomllib, unittest
from pathlib import Path

class TSeries(Sandline):
    def test_tseries_roundtrip(self):
        t=self.root/'themes/swirldesk-tseries'
        self.select('tseries')
        self.assert_wallpaper(str(self.root/'wallpapers/TSeries/graphite-inlay.jpg'))
        self.assertEqual(self.fetch.resolve(), t/'fastfetch/config.jsonc')
        self.assertEqual((self.home/'.config/starship.toml').resolve(),t/'starship/starship.toml')
        self.assertEqual((self.home/'.config/hypr/hyprlock.conf').resolve(), t/'hyprlock/hyprlock.conf')
        self.assertTrue((self.home/'.local/share/icons/SwirlDesk-T-SERIES/index.theme').is_file())
        self.assertIn('icon-theme SwirlDesk-T-SERIES',(self.home/'gsettings.log').read_text())
        output=subprocess.check_output([str(self.root/'bin/swirlfetch'),'--pipe'],env=self.env,text=True).splitlines()
        self.assertEqual(output,['--config',str(t/'fastfetch/config.jsonc'),'--pipe'])
        self.select('sandline');self.assertEqual(self.fetch.resolve(),self.sand/'fastfetch/config.jsonc')
        self.select('tseries');self.select('graphite');self.assertEqual(self.fetch.resolve(),self.root/'fastfetch/config.jsonc');self.assertFalse((self.home/'.config/starship.toml').is_symlink())
    def test_tseries_recovery(self):
        self.select('tseries'); self.cache.unlink(); self.run_script('wallpaper-restore.sh');self.assert_wallpaper(str(self.root/'wallpapers/TSeries/graphite-inlay.jpg'))
        self.cache.write_text(str(self.custom));self.run_script('wallpaper-restore.sh');self.assert_wallpaper(str(self.custom))
    def test_tseries_private(self):
        self.fetch.unlink();self.fetch.write_text('private config\n');p=self.home/'.config/starship.toml';p.write_text('private prompt');self.select('tseries');self.select('field');self.assertEqual(self.fetch.read_text(),'private config\n');self.assertEqual(p.read_text(),'private prompt')
    def test_tseries_formats(self):
        t=ROOT/'themes/swirldesk-tseries';c=json.loads((t/'waybar/config').read_text());self.assertEqual(c['custom/appmenuicon']['format'],'T-SERIES');self.assertEqual(c['hyprland/workspaces']['format'],'{id}');self.assertIn('type',json.loads((t/'fastfetch/config.jsonc').read_text())['logo']);tomllib.loads((t/'starship/starship.toml').read_text());self.assertIn('THEME_ID="swirldesk-tseries"',(t/'theme.conf').read_text());self.assertIn('color-scheme: dark',(t/'firefox/userChrome.css').read_text())
        for p in (t/'fastfetch').glob('*.jsonc'):
            c=json.loads(p.read_text());self.assertIn('swirldesk-tseries/fastfetch/industrial.txt',c['logo']['source']);self.assertTrue(any(isinstance(m,dict) and m['type']=='host' for m in c['modules']));self.assertTrue(all(re.fullmatch(r'38;2;\d+;\d+;\d+',v) for block in (c['logo']['color'],c['display']['color']) for v in block.values()))
if __name__=='__main__': unittest.main()
