#!/usr/bin/env python3
"""T-SERIES asset, cursor, Qt and Kitty integration regression."""
import ctypes as C, ctypes.util, os, re, shutil, struct, subprocess, unittest
from pathlib import Path
from test_cursor_hotfix import CursorHotfix
from test_sandline_png import PNG
from test_sandline_design import Design
ROOT=Path(__file__).resolve().parents[1]
THEME=ROOT/'themes/swirldesk-tseries'; NAME='SwirlDesk-TSeries-Cursors'
class Assets(unittest.TestCase):
    def test_xcursor(self):
        lib=C.CDLL(ctypes.util.find_library('Xcursor'));lib.XcursorFilenameLoadImages.argtypes=[C.c_char_p,C.c_int];lib.XcursorFilenameLoadImages.restype=C.c_void_p;lib.XcursorImagesDestroy.argtypes=[C.c_void_p]
        cur=THEME/'cursors'/NAME/'cursors';self.assertGreaterEqual(len(list(cur.iterdir())),45)
        for f in cur.iterdir():
            self.assertEqual(f.resolve().parent,cur);raw=f.read_bytes();self.assertEqual(raw[:4],b'Xcur');n=struct.unpack_from('<I',raw,12)[0];self.assertIn(n,(3,24))
            for i in range(n):
                typ,size,off=struct.unpack_from('<3I',raw,16+12*i);ch,ct,sub,v,w,h,x,y,delay=struct.unpack_from('<9I',raw,off);self.assertEqual((ch,ct,sub,w,h),(36,typ,size,size,size));self.assertTrue(x<w and y<h);self.assertLessEqual(off+36+w*h*4,len(raw))
            for sz in (24,32,48):
                ptr=lib.XcursorFilenameLoadImages(os.fsencode(f),sz);self.assertTrue(ptr,str(f));lib.XcursorImagesDestroy(ptr)
        self.assertIn('XCURSOR_THEME,'+NAME,(THEME/'hypr/cursor.conf').read_text());self.assertIn('gtk-cursor-theme-name='+NAME,(THEME/'gtk/settings.ini').read_text())
    def test_qt_roles(self):
        for version in (5,6):
            rows=(THEME/f'qt/qt{version}.conf').read_text().splitlines();self.assertEqual(rows[0],'[ColorScheme]');self.assertEqual(len(rows),4)
            for row in rows[1:]:
                k,v=row.split('=');self.assertIn(k,['active_colors','inactive_colors','disabled_colors']);values=v.split(', ');self.assertEqual(len(values),21+(version==6));self.assertTrue(all(re.fullmatch(r'#[0-9a-f]{8}',x) for x in values))
    def test_logo(self):
        data=(THEME/'fastfetch/industrial.png').read_bytes();self.assertEqual(data[:8],b'\x89PNG\r\n\x1a\n');self.assertEqual(struct.unpack('>II',data[16:24]),(1120, 1120));self.assertEqual(data[25],6)
class TCursor(CursorHotfix):
    def setUp(self):
        super().setUp();self.src=self.root/'themes/swirldesk-tseries/cursors'/NAME;shutil.copytree(THEME/'cursors'/NAME,self.src,symlinks=True);shutil.copytree(THEME/'hypr',self.root/'themes/swirldesk-tseries/hypr');(self.root/'state/current_theme_name').write_text('swirldesk-tseries\n');self.links=[self.home/'.local/share/icons'/NAME,self.home/'.icons'/NAME]
    def run_cursor(self,action,ok=True):
        p=subprocess.run(['bash',str(self.scripts/'sandline-cursor.sh'),action,'swirldesk-tseries'],env=self.env,capture_output=True,timeout=10);self.assertEqual(p.returncode==0,ok,p.stderr)
    def test_manual_chain(self):
        self.links[0].parent.mkdir(parents=True);self.links[0].symlink_to(self.src);self.links[1].parent.mkdir();self.links[1].symlink_to(self.links[0]);self.run_cursor('apply');self.assertEqual(os.readlink(self.links[1]),str(self.links[0]));self.assertIn('hyprctl setcursor '+NAME+' 24',self.log.read_text())
    def test_login(self):
        for n in ('dunst-start.sh','wallpaper-restore.sh','session-portal.sh'):
            p=self.scripts/n;p.write_text('#!/bin/sh\nexit 0\n');p.chmod(0o755)
        for n in ('monitor-manager.py','waybar-restart.py'):(self.scripts/n).write_text('pass\n')
        p=subprocess.run(['bash',str(self.scripts/'ui-start.sh'),'login'],env=self.env,capture_output=True,timeout=10);self.assertEqual(p.returncode,0,p.stderr);self.assertTrue(self.links[1].is_symlink());self.assertIn('hyprctl setcursor '+NAME+' 24',self.log.read_text())
class TPNG(PNG):
    def setUp(self):
        super().setUp();self.d=self.root/'themes/swirldesk-tseries/fastfetch';self.d.mkdir(parents=True);(self.d/'industrial.png').touch();(self.root/'state/current_theme_name').write_text('swirldesk-tseries\n')
    def test_wide(self):
        out=self.invoke();self.assertIn('kitty-direct',out);self.assertIn(str(self.d/'industrial.png'),out);self.assertEqual(out[-4:],['--logo-width','20','--logo-height','9'])
    def test_medium(self):self.assertEqual(self.invoke(TEST_COLS='80')[-4:],['--logo-width','18','--logo-height','8'])
    def test_missing_image(self):
        (self.d/'industrial.png').unlink();self.assertNotIn('kitty-direct',self.invoke())
class TDesign(Design):
    def test_tseries_qt_roundtrip(self):
        self.select('tseries')
        for v in ('5','6'):
            self.assertEqual(self.qt('configure',v),'qt'+v+'ct');dest=self.home/f'.config/qt{v}ct/colors/SwirlDesk-T-SERIES.conf';self.assertEqual(dest.read_bytes(),(THEME/f'qt/qt{v}.conf').read_bytes());self.assertEqual(self.qt('run',v,'qt-example','test'),'qt'+v+'ct|test');dest.write_text('private');self.qt('configure',v,ok=False);self.assertEqual(dest.read_text(),'private')
        self.select('sandline');self.assertEqual(self.qt('configure','6'),'qt6ct');self.assertTrue((self.home/'.config/qt6ct/colors/SwirlDesk-SANDLINE.conf').exists());self.select('field');self.assertEqual(self.qt('run','6','qt-example'),'unset|')
    def test_tseries_cursor_roundtrip(self):
        self.select('tseries');self.assertTrue((self.home/'.icons'/NAME).is_symlink());self.assertIn('setcursor '+NAME+' 24',(self.home/'hypr.log').read_text());self.select('sandline');self.assertIn('setcursor SwirlDesk-Sandline-Cursors 24',(self.home/'hypr.log').read_text());self.select('graphite');self.assertIn('setcursor Adwaita 24',(self.home/'hypr.log').read_text())
    def test_tseries_cursor_conflict(self):
        self.select('debian');p=self.home/'.icons'/NAME;p.mkdir(parents=True);(p/'private').write_text('keep');r=subprocess.run(['bash',str(self.root/'scripts/theme-switcher.sh')],env=self.env|{'CHOICE':'swirldesk-tseries'},capture_output=True,timeout=15);self.assertNotEqual(r.returncode,0);self.assertEqual((self.state/'current_theme_name').read_text().strip(),'swirldesk-debian');self.assertEqual((p/'private').read_text(),'keep')
if __name__=='__main__':unittest.main()
