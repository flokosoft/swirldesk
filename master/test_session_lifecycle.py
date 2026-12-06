#!/usr/bin/env python3
"""Mock session commands: never touch a real compositor or user bus."""
import os, subprocess, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class Lifecycle(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.d=Path(self.tmp.name); self.log=self.d/'calls'
        self.env={**os.environ,'HOME':str(self.d),'XDG_STATE_HOME':str(self.d),'PATH':str(self.d)+':'+os.environ['PATH'],'CALLS':str(self.log),'XDG_CURRENT_DESKTOP':'Hyprland','WAYLAND_DISPLAY':'wayland-1','HYPRLAND_INSTANCE_SIGNATURE':'test'}
        for name in ('dbus-update-activation-environment','systemctl','busctl','hyprctl','notify-send'):
            p=self.d/name;p.write_text('#!/bin/sh\nprintf "%s %s\\n" "${0##*/}" "$*" >> "$CALLS"\ncase "${0##*/} $*" in *"${FAIL:-no-match-123}"*) exit 1;; esac\n');p.chmod(0o755)
    def run_script(self,name,**env):
        return subprocess.run(['bash',str(ROOT/'scripts'/name)],env={**self.env,**env},capture_output=True,text=True,timeout=15)
    def calls(self):return self.log.read_text().splitlines()
    def test_login_order(self):
        self.assertEqual(self.run_script('session-portal.sh').returncode,0)
        self.assertEqual([s.split()[1] for s in self.calls()[:6]],['--systemd','--user','--user','--user','--user','--user'])
        self.assertEqual(self.calls()[3],'systemctl --user reset-failed xdg-desktop-portal*.service')
        self.assertIn('start xdg-desktop-portal-gtk.service',self.calls()[4]);self.assertIn('start xdg-desktop-portal.service',self.calls()[5]);self.assertTrue(self.calls()[6].startswith('busctl '))
    def test_reset_failure_continues(self):
        self.assertEqual(self.run_script('session-portal.sh',FAIL='reset-failed').returncode,0)
        self.assertTrue(self.calls()[-1].startswith('busctl '))
    def test_logout_order(self):
        self.assertEqual(self.run_script('session-logout.sh').returncode,0)
        self.assertEqual(self.calls(),['systemctl --user stop xdg-desktop-portal.service','systemctl --user stop xdg-desktop-portal-gtk.service xdg-desktop-portal-hyprland.service','hyprctl dispatch exit'])
    def test_logout_failure_aborts(self):
        self.assertNotEqual(self.run_script('session-logout.sh',FAIL='stop xdg-desktop-portal-gtk').returncode,0)
        self.assertFalse(any('hyprctl' in x for x in self.calls()))
    def test_logout_frontend_failure_aborts(self):
        self.assertNotEqual(self.run_script('session-logout.sh',FAIL='stop xdg-desktop-portal.service').returncode,0)
        self.assertFalse(any('hyprctl' in x for x in self.calls()))
    def test_non_hyprland_rejected(self):
        self.assertNotEqual(self.run_script('session-logout.sh',XDG_CURRENT_DESKTOP='KDE').returncode,0); self.assertFalse(self.log.exists())
    def test_all_entry_points(self):
        for path in ('hypr/conf/keybinds.conf','scripts/power-menu-fallback.sh','scripts/field-power.py','themes/swirldesk-matrix/session/action.sh'):
            self.assertIn('session-logout.sh',(ROOT/path).read_text()); self.assertNotIn('hyprctl dispatch exit',(ROOT/path).read_text())
if __name__=='__main__':unittest.main()
