#!/usr/bin/env python3
import ctypes as C, ctypes.util, os, re, shutil, struct, subprocess, tomllib, unittest
from pathlib import Path
from test_theme_defaults import ThemeDefaults, ROOT
SAND=ROOT/'themes/swirldesk-sandline'

class Assets(unittest.TestCase):
    def test_prompt(self):
        d=tomllib.loads((SAND/'starship/starship.toml').read_text());self.assertNotIn('custom',d);self.assertIn('$git_status',d['format']);self.assertIn('$cmd_duration',d['format'])
    def test_qt_colors(self):
        for v in (5,6):
            lines=(SAND/f'qt/qt{v}.conf').read_text().splitlines();self.assertEqual(lines[0],'[ColorScheme]')
            for row in lines[1:]:
                k,values=row.split('=');self.assertIn(k,['active_colors','inactive_colors','disabled_colors']);values=values.split(', ');self.assertEqual(len(values),21+(v==6));self.assertTrue(all(re.fullmatch(r'#[0-9a-f]{8}',x) for x in values))
    def test_cursor_binary(self):
        libname=ctypes.util.find_library('Xcursor');self.assertTrue(libname)
        lib=C.CDLL(libname);lib.XcursorFilenameLoadImages.argtypes=[C.c_char_p,C.c_int];lib.XcursorFilenameLoadImages.restype=C.c_void_p;lib.XcursorImagesDestroy.argtypes=[C.c_void_p]
        cur=SAND/'cursors/SwirlDesk-Sandline-Cursors/cursors';count=0
        for f in cur.iterdir():
            if f.is_symlink():self.assertEqual(f.resolve().parent,cur);self.assertTrue(f.is_file())
            raw=f.read_bytes();self.assertEqual(raw[:4],b'Xcur');header,ver,n=struct.unpack_from('<3I',raw,4);self.assertEqual(header,16);self.assertIn(n,(3,24))
            for j in range(n):
                typ,size,off=struct.unpack_from('<3I',raw,16+12*j);ch,ct,sub,v,w,h,x,y,delay=struct.unpack_from('<9I',raw,off);self.assertEqual((ch,ct,sub,w,h),(36,typ,size,size,size));self.assertTrue(x<w and y<h);self.assertLessEqual(off+36+w*h*4,len(raw))
            for sz in (24,32,48):
                ptr=lib.XcursorFilenameLoadImages(os.fsencode(f),sz);self.assertTrue(ptr,str(f));lib.XcursorImagesDestroy(ptr)
            count+=1
        self.assertGreaterEqual(count,45)

class Design(ThemeDefaults):
    def setUp(self):
        super().setUp();shutil.copy2(ROOT/'scripts/sandline-cursor.sh',self.root/'scripts/sandline-cursor.sh');(self.root/'bin').mkdir();shutil.copy2(ROOT/'bin/swirl-qt',self.root/'bin/swirl-qt');self.stub(self.bin/'hyprctl','printf "%s\\n" "$*" >> "$HOME/hypr.log"');self.stub(self.bin/'gsettings','printf "%s\\n" "$*" >> "$HOME/settings.log"');self.stub(self.bin/'qt5ct','printf "%s\\n" "$QT_QPA_PLATFORMTHEME"');self.stub(self.bin/'qt6ct','printf "%s\\n" "$QT_QPA_PLATFORMTHEME"');self.stub(self.bin/'qt-example','printf "%s|%s\\n" "${QT_QPA_PLATFORMTHEME:-unset}" "$*"');self.env.pop('QT_QPA_PLATFORMTHEME',None);self.env['XDG_CONFIG_HOME']=str(self.home/'.config')
    def qt(self,*args,ok=True):
        p=subprocess.run([str(self.root/'bin/swirl-qt'),*args],env=self.env,capture_output=True,text=True,timeout=10);self.assertEqual(p.returncode==0,ok,p.stdout+p.stderr);return p.stdout.strip()
    def test_cursor_roundtrip(self):
        self.select('sandline');name='SwirlDesk-Sandline-Cursors';self.assertTrue((self.home/'.local/share/icons'/name).is_symlink());self.assertIn('setcursor '+name+' 24',(self.home/'hypr.log').read_text());self.select('field');self.assertIn('setcursor Bibata-Modern-Classic 24',(self.home/'hypr.log').read_text());self.assertTrue((self.home/'.local/share/icons'/name).is_symlink())
    def test_cursor_conflict(self):
        self.select('debian');p=self.home/'.local/share/icons/SwirlDesk-Sandline-Cursors';p.mkdir(parents=True,exist_ok=True);(p/'private').write_text('keep');proc=subprocess.run(['bash',str(self.root/'scripts/theme-switcher.sh')],env=self.env|{'CHOICE':'swirldesk-sandline'},capture_output=True,timeout=15);self.assertNotEqual(proc.returncode,0);self.assertEqual((self.state/'current_theme_name').read_text().strip(),'swirldesk-debian');self.assertEqual((p/'private').read_text(),'keep')
    def test_prompt_roundtrip(self):
        p=self.home/'.config/starship.toml';self.select('field');self.select('sandline');self.assertEqual(p.resolve(),self.root/'themes/swirldesk-sandline/starship/starship.toml');self.select('graphite');self.assertFalse(p.is_symlink())
    def test_private_prompt(self):
        p=self.home/'.config/starship.toml';p.write_text('private');self.select('sandline');self.select('field');self.assertEqual(p.read_text(),'private');p.unlink();private=self.home/'private.toml';private.write_text('private external');p.symlink_to(private);self.select('sandline');self.assertEqual(p.resolve(),private)
    def test_qt_opt_in(self):
        self.select('sandline')
        for v in ('5','6'):
            self.assertEqual(self.qt('configure',v),'qt'+v+'ct');dest=self.home/f'.config/qt{v}ct/colors/SwirlDesk-SANDLINE.conf';self.assertFalse(dest.is_symlink());self.assertEqual(dest.read_bytes(),(SAND/f'qt/qt{v}.conf').read_bytes());self.assertEqual(self.qt('configure',v),'qt'+v+'ct');self.assertEqual(self.qt('run',v,'qt-example','hello world'),'qt'+v+'ct|hello world');dest.write_text('private');self.qt('configure',v,ok=False);self.assertEqual(dest.read_text(),'private')
        self.select('graphite');self.assertEqual(self.qt('run','6','qt-example'),'unset|')
if __name__=='__main__': unittest.main()
