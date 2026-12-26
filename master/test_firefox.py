#!/usr/bin/env python3
import os, shutil, subprocess, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
THEMES=('field','matrix','debian','graphite','sandline','tseries')
class Firefox(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);self.home=Path(tmp.name)
        self.root=self.home/'.config/swirldesk';self.state=self.root/'state';self.state.mkdir(parents=True)
        self.themes=self.root/'themes';self.themes.mkdir()
        for name in THEMES:
            src=ROOT/'themes'/('swirldesk-'+name);dst=self.themes/src.name;dst.mkdir();shutil.copytree(src/'firefox',dst/'firefox');shutil.copytree(src/'gtk',dst/'gtk')
        self.profile=self.home/'private profile';self.profile.mkdir();self.prefs=self.profile/'prefs.js';self.prefs.write_text('// private prefs\n');(self.profile/'user.js').write_text('// security settings\n');self.dest=self.profile/'chrome/userChrome.css';self.target=self.state/'current_theme/firefox/userChrome.css'
        self.env={**os.environ,'HOME':str(self.home),'PYTHONDONTWRITEBYTECODE':'1'};self.select('field')
    def select(self,name):
        p=self.state/'current_theme';p.unlink(missing_ok=True);p.symlink_to(self.themes/('swirldesk-'+name));(self.state/'current_theme_name').write_text('swirldesk-'+name+'\n')
    def cli(self,action,profile=None,ok=True):
        r=subprocess.run([str(ROOT/'bin/swirl-firefox'),action,*([str(profile or self.profile)] if action!='sync' else [])],env=self.env,capture_output=True,text=True,timeout=10);self.assertEqual(r.returncode==0,ok,r.stdout+r.stderr);return r.stdout
    def test_opt_in_and_all_theme_colors(self):
        self.assertIn('Nicht aktiviert',self.cli('status'));self.cli('enable');self.cli('enable');self.assertFalse(self.dest.is_symlink())
        for name in THEMES:
            self.select(name);self.cli('sync');self.assertEqual(self.dest.read_bytes(),(ROOT/'themes'/('swirldesk-'+name)/'firefox/userChrome.css').read_bytes())
        self.assertIn('aktiv',self.cli('status'));self.cli('disable');self.cli('disable');self.assertFalse(self.dest.is_symlink());self.assertEqual(self.prefs.read_text(),'// private prefs\n');self.assertEqual((self.profile/'user.js').read_text(),'// security settings\n')
    def test_legacy_migration(self):
        self.dest.parent.mkdir();self.dest.symlink_to(self.target);self.assertIn('HF2-Link',self.cli('status'));self.cli('enable');self.assertFalse(self.dest.is_symlink());self.assertEqual(self.dest.read_bytes(),self.target.read_bytes())
    def test_adopt_backup_and_disable(self):
        self.dest.parent.mkdir();self.dest.write_text('private CSS');self.cli('adopt');backups=list(self.dest.parent.glob('userChrome.css.pre-swirldesk-*.bak'));self.assertEqual(len(backups),1);self.assertEqual(backups[0].read_text(),'private CSS');self.cli('disable');self.assertFalse(self.dest.exists());self.assertEqual(backups[0].read_text(),'private CSS')
    def test_changed_managed_refused(self):
        self.cli('enable');self.dest.write_text('edited by user');self.select('matrix');self.cli('sync',ok=False);self.cli('disable',ok=False);self.cli('enable',ok=False);self.assertEqual(self.dest.read_text(),'edited by user')
    def test_deleted_managed_not_recreated(self):
        self.cli('enable');self.dest.unlink();self.cli('sync',ok=False);self.assertFalse(self.dest.exists())
    def test_multiple_profiles(self):
        other=self.home/'other';other.mkdir();(other/'prefs.js').write_text('other');self.cli('enable');self.cli('enable',other);self.select('matrix');self.cli('sync');self.assertEqual((other/'chrome/userChrome.css').read_bytes(),self.dest.read_bytes());self.cli('disable',other);self.select('debian');self.cli('sync');self.assertFalse((other/'chrome/userChrome.css').exists())
    def test_private_css(self):
        self.dest.parent.mkdir();self.dest.write_text('private CSS');self.cli('enable',ok=False);self.cli('disable',ok=False);self.assertEqual(self.dest.read_text(),'private CSS')
    def test_foreign_link(self):
        self.dest.parent.mkdir();self.dest.symlink_to('/missing/custom.css');self.cli('enable',ok=False);self.cli('adopt',ok=False);self.cli('disable',ok=False);self.assertEqual(os.readlink(self.dest),'/missing/custom.css')
    def test_symlink_chrome(self):
        elsewhere=self.home/'elsewhere';elsewhere.mkdir();self.dest.parent.symlink_to(elsewhere);self.cli('enable',ok=False);self.assertEqual(list(elsewhere.iterdir()),[])
    def test_no_unrequested_profile_changes(self):
        other=self.home/'other';other.mkdir();(other/'prefs.js').write_text('other');self.cli('enable');self.assertFalse((other/'chrome').exists());self.cli('enable',self.home,ok=False)
    def test_invalid_theme(self):
        (self.state/'current_theme').unlink();self.cli('enable',ok=False);self.assertFalse(self.dest.parent.exists())
    def test_gtk_sync_and_order(self):
        script=ROOT/'scripts/gtk-theme-sync.sh';b=self.home/'bin';b.mkdir();gs=b/'gsettings';gs.write_text('#!/bin/sh\nprintf "%s\\n" "$*" >> "$HOME/gtk.log"\n');gs.chmod(0o755)
        for name in THEMES:
            self.select(name);p=subprocess.run([str(script)],env=self.env|{'PATH':str(b)+':'+os.environ['PATH']},capture_output=True,timeout=10);self.assertEqual(p.returncode,0,p.stderr)
            val=next(x.split('=',1)[1] for x in (self.themes/('swirldesk-'+name)/'gtk/settings.ini').read_text().splitlines() if x.startswith('gtk-theme-name='));self.assertEqual((self.home/'gtk.log').read_text().splitlines()[-2:],['set org.gnome.desktop.interface gtk-theme '+val,'set org.gnome.desktop.interface color-scheme prefer-dark'])
        s=(ROOT/'hypr/hyprland.conf').read_text();self.assertLess(s.index('conf/environment.conf'),s.index('current_theme/hypr/gtk.conf'))
    def test_css_scope(self):
        for name in THEMES:
            css=(ROOT/'themes'/('swirldesk-'+name)/'firefox/userChrome.css').read_text();self.assertIn('@-moz-document url("chrome://browser/content/browser.xhtml")',css);self.assertEqual(css.count('{'),css.count('}'));self.assertNotIn('@import',css);self.assertNotIn('display: none',css);self.assertNotIn('https:',css);self.assertIn('_moz-menuactive',css);self.assertIn('[visuallyselected="true"]',css);self.assertIn('box-shadow: inset 0 2px 0 var(--sd-accent)',css)
if __name__=='__main__':unittest.main()
