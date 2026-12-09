#!/usr/bin/env python3
from test_sandline import Sandline, ROOT
import json, re, unittest
from pathlib import Path

class Icons(Sandline):
    def test_all_icon_transitions(self):
        for name in ('field','matrix','debian','graphite','sandline','field'):
            self.select(name)
            ident='SwirlDesk-'+name.upper()
            self.assertTrue((self.home/'.local/share/icons'/ident/'index.theme').is_file())
            self.assertTrue(any(line.endswith('icon-theme '+ident) for line in (self.home/'gsettings.log').read_text().splitlines()[-12:]))
            self.assertIn('gtk-icon-theme-name='+ident,(self.home/'.config/gtk-3.0/settings.ini').read_text())
            self.assertIn('icon-theme='+ident,(self.home/'.config/fuzzel/fuzzel.ini').read_text())
        for name in ('FIELD','MATRIX','DEBIAN','GRAPHITE','SANDLINE'):
            self.assertTrue((self.home/'.local/share/icons'/('SwirlDesk-'+name)).is_symlink())

    def test_private_icons_untouched(self):
        p=self.home/'.local/share/icons/SwirlDesk-SANDLINE';p.mkdir(parents=True);(p/'personal').write_text('keep')
        self.select('sandline')
        self.assertEqual((p/'personal').read_text(),'keep')
        self.assertFalse(p.is_symlink())
        self.assertNotIn('icon-theme SwirlDesk-SANDLINE',(self.home/'gsettings.log').read_text())

    def test_fastfetch_colors(self):
        for p in (ROOT/'themes/swirldesk-sandline/fastfetch').glob('*.jsonc'):
            data=json.loads(p.read_text())
            for block in (data['logo']['color'],data['display']['color']):
                for color in block.values():
                    self.assertRegex(color,r'^38;2;[0-9]+;[0-9]+;[0-9]+$')
                    self.assertTrue(all(0<=int(x)<=255 for x in color.split(';')[2:]))
        self.assertEqual(json.loads((ROOT/'themes/swirldesk-sandline/fastfetch/config.jsonc').read_text())['logo']['color']['1'],'38;2;143;121;93')

if __name__=='__main__': unittest.main()
