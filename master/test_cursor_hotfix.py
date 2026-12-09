#!/usr/bin/env python3
"""Cursor registration, login and configuration regression in disposable homes."""
import os, shutil, subprocess, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='SwirlDesk-Sandline-Cursors'
class CursorHotfix(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.home=Path(t.name)
        self.root=self.home/'.config/swirldesk';self.scripts=self.root/'scripts';self.scripts.mkdir(parents=True)
        self.src=self.root/'themes/swirldesk-sandline/cursors'/NAME;shutil.copytree(ROOT/'themes/swirldesk-sandline/cursors'/NAME,self.src,symlinks=True)
        shutil.copytree(ROOT/'themes/swirldesk-sandline/hypr',self.root/'themes/swirldesk-sandline/hypr')
        shutil.copy2(ROOT/'scripts/sandline-cursor.sh',self.scripts/'sandline-cursor.sh');shutil.copy2(ROOT/'scripts/ui-start.sh',self.scripts/'ui-start.sh')
        (self.root/'state').mkdir();(self.root/'state/current_theme_name').write_text('swirldesk-sandline\n')
        self.links=[self.home/'.local/share/icons'/NAME,self.home/'.icons'/NAME]
        bin=self.home/'bin';bin.mkdir();self.log=self.home/'calls'
        self.env={**os.environ,'HOME':str(self.home),'PATH':str(bin)+':'+os.environ['PATH'],'XDG_STATE_HOME':str(self.home/'state'),'CALLS':str(self.log)}
        for name in ('hyprctl','gsettings'):
            p=bin/name;p.write_text('#!/bin/sh\nprintf "%s %s\\n" "${0##*/}" "$*" >> "$CALLS"\n');p.chmod(0o755)
    def run_cursor(self,action,ok=True):
        p=subprocess.run(['bash',str(self.scripts/'sandline-cursor.sh'),action],env=self.env,capture_output=True,timeout=10);self.assertEqual(p.returncode==0,ok,p.stderr)
    def test_both_paths_and_repeat(self):
        for _ in range(2):
            self.run_cursor('register');self.assertTrue(all(p.is_symlink() and p.resolve()==self.src for p in self.links))
    def test_manual_chain(self):
        self.links[0].parent.mkdir(parents=True);self.links[0].symlink_to(self.src);self.links[1].parent.mkdir();self.links[1].symlink_to(self.links[0]);self.run_cursor('apply');self.assertEqual(os.readlink(self.links[1]),str(self.links[0]));self.assertIn('hyprctl setcursor '+NAME+' 24',self.log.read_text())
    def test_private_directory(self):
        self.links[1].mkdir(parents=True);(self.links[1]/'private').write_text('keep');self.run_cursor('register',False);self.assertFalse(self.links[0].exists());self.assertEqual((self.links[1]/'private').read_text(),'keep')
    def test_foreign_dangling_link(self):
        self.links[1].parent.mkdir();self.links[1].symlink_to('/nonexistent/foreign');self.run_cursor('register',False);self.assertEqual(os.readlink(self.links[1]),'/nonexistent/foreign');self.assertFalse(self.links[0].exists())
    def test_login(self):
        for n in ('dunst-start.sh','wallpaper-restore.sh','session-portal.sh'):
            p=self.scripts/n;p.write_text('#!/bin/sh\nexit 0\n');p.chmod(0o755)
        for n in ('monitor-manager.py','waybar-restart.py'):(self.scripts/n).write_text('pass\n')
        p=subprocess.run(['bash',str(self.scripts/'ui-start.sh'),'login'],env=self.env,capture_output=True,timeout=10);self.assertEqual(p.returncode,0,p.stderr);self.assertTrue(self.links[1].is_symlink());self.assertIn('hyprctl setcursor '+NAME+' 24',self.log.read_text())
    def test_config_order(self):
        s=(ROOT/'hypr/hyprland.conf').read_text();self.assertLess(s.index('source = ~/.config/hypr/conf/environment.conf'),s.index('source = ~/.config/swirldesk/state/current_theme/hypr/cursor.conf'))
if __name__=='__main__':unittest.main()
