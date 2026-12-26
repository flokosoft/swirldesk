#!/usr/bin/env python3
"""Inventory and actual menu input; no real desktop calls."""
import configparser, os, re, shutil, subprocess, tempfile, unittest, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAMES=('debian','field','graphite','matrix','sandline','tseries')
class Inventory(unittest.TestCase):
 def test_six_theme_assets(self):
  for name in NAMES:
   with self.subTest(theme=name):
    p=ROOT/'themes'/('swirldesk-'+name)
    for rel in ('hypr/colors.conf','hypr/appearance.conf','hypr/cursor.conf','hypr/gtk.conf','gtk/settings.ini','gtk/gtk-3.css','gtk/gtk-4.css','firefox/userChrome.css','waybar/config','waybar/style.css','fuzzel/fuzzel.ini','dunst/dunstrc','kitty/kitty.conf'):
     self.assertTrue((p/rel).is_file(),rel)
    gtk=configparser.ConfigParser();gtk.read(p/'gtk/settings.ini');icon=gtk['Settings']['gtk-icon-theme-name'];self.assertEqual(icon,'SwirlDesk-'+('T-SERIES' if name=='tseries' else name.upper()));self.assertTrue((p/'icons'/icon/'index.theme').is_file());self.assertIn('icon-theme='+icon,(p/'fuzzel/fuzzel.ini').read_text())
    wall=re.search(r'^THEME_WALLPAPER="([^"]+)"', (p/'theme.conf').read_text(),re.M).group(1);self.assertTrue((ROOT/wall).is_file(),wall)
 def test_svg_xml(self):
  count=0
  for path in (ROOT/'themes').rglob('*.svg'):
   ET.parse(path);count+=1
  self.assertGreater(count,50)
 def test_menu_excludes_components_and_rejects_unlisted(self):
  with tempfile.TemporaryDirectory() as d:
   h=Path(d);root=h/'.config/swirldesk';root.mkdir(parents=True);shutil.copytree(ROOT/'themes',root/'themes',symlinks=True);b=h/'bin';b.mkdir()
   for name,body in [('fuzzel','cat > "$HOME/menu"; printf "%s\\n" "$CHOICE"'),('notify-send','exit 0')]:
    p=b/name;p.write_text('#!/bin/sh\n'+body+'\n');p.chmod(0o755)
   env={**os.environ,'HOME':str(h),'PATH':str(b)+':/usr/bin:/bin','CHOICE':'dunst'}
   p=subprocess.run(['bash',str(ROOT/'scripts/theme-switcher.sh')],env=env,capture_output=True,timeout=10)
   self.assertNotEqual(p.returncode,0);self.assertEqual((h/'menu').read_text().splitlines(),['swirldesk-'+n for n in NAMES]);self.assertFalse((root/'state/current_theme').exists())
   p=subprocess.run(['bash',str(ROOT/'scripts/theme-switcher.sh')],env={**env,'CHOICE':''},capture_output=True,timeout=10);self.assertEqual(p.returncode,0)
if __name__=='__main__':unittest.main()
