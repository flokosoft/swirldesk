#!/usr/bin/env python3
"""No system writes; real wrapper with stub greeter and preference in temp dirs."""
import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('greet_theme', ROOT/'scripts/greet-theme.py')
greet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(greet)

class Greet(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pref = self.root/'theme'
        self.pref.write_text('auto:field\n')
        self.bin = self.root/'bin'; self.bin.mkdir()
        for name, body in [('tuigreet','printf "%s\\n" "$@"'), ('setvtrgb','printf "%s\\n" "$@" >> "$PALETTE_LOG"')]:
            p = self.bin/name; p.write_text('#!/bin/sh\n'+body+'\n'); p.chmod(0o755)
        self.wrapper = self.root/'wrapper'
        self.wrapper.write_text((ROOT/'greetd/swirldesk-themed-greet').read_text().replace('/var/lib/swirldesk-greet/theme', str(self.pref)))
        self.env = {**os.environ,'PATH':str(self.bin)+':'+os.environ['PATH'],'PALETTE_LOG':str(self.root/'palette.log')}
    def run_wrapper(self, theme):
        self.pref.write_text(theme)
        return subprocess.check_output(['sh',str(self.wrapper)],env=self.env,text=True).splitlines()
    def test_seven_palettes(self):
        for name, border in [('field','yellow'),('matrix','green'),('debian','red'),('graphite','gray'),('sandline','yellow'),('tseries','red'),('flightdeck','cyan')]:
            for mode in ('auto','fixed'):
                args = self.run_wrapper(f'{mode}:{name}\n')
                self.assertIn('SWIRLDESK // '+('T-SERIES' if name=='tseries' else name.upper()),args)
                self.assertIn('/usr/local/bin/swirldesk-session',args)
                self.assertIn('--remember-user-session',args)
                self.assertIn('--asterisks',args)
                self.assertIn(f'border={border};',args[args.index('--theme')+1])
                self.assertEqual((self.root/'palette.log').read_text().splitlines()[-1],'vga')
    def test_legacy_wrapper_and_palette(self):
        previous=self.root/'previous-wrapper'
        previous.write_text((ROOT/'greetd/swirldesk-themed-greet-v3').read_text().replace('/var/lib/swirldesk-greet/theme',str(self.pref)))
        log=self.root/'palette.log'
        for theme in ('field','matrix','debian','graphite','sandline','tseries','invalid'):
            for mode in ('auto','fixed'):
                raw=f'{mode}:{theme}\n'
                self.pref.write_text(raw);log.write_text('')
                args=subprocess.check_output(['sh',str(previous)],env=self.env,text=True).splitlines()
                colors=log.read_text();log.write_text('')
                self.assertEqual(self.run_wrapper(raw),args)
                self.assertEqual(log.read_text(),colors)
        for mode in ('auto','fixed'):
            log.write_text('')
            args=self.run_wrapper(f'{mode}:flightdeck\n')
            self.assertIn('border=cyan;title=lightcyan;',args[args.index('--theme')+1])
            self.assertEqual(log.read_text().splitlines(),['/etc/greetd/swirldesk-flightdeck-vt-palette','vga'])
        rgb=(ROOT/'greetd/flightdeck-vt-palette').read_text().splitlines()
        self.assertEqual(len(rgb),16)
        self.assertEqual([rgb[i] for i in [0,6,10,14,15]],['#161f2a','#55dde5','#91df79','#8ce8ee','#ecf3f6'])
    def test_invalid_fallback(self):
        for raw in ('','fixed:unknown','fixed:matrix;touch /tmp/not-executed','auto:matrix\nfixed:field\n','x'*1000):
            self.assertIn('SWIRLDESK // FIELD',self.run_wrapper(raw))
        self.pref.unlink()
        args = subprocess.check_output(['sh',str(self.wrapper)],env=self.env,text=True)
        self.assertIn('SWIRLDESK // FIELD',args)
    def test_auto_and_fixed(self):
        with patch.object(greet.os,'getuid',return_value=self.pref.stat().st_uid or 1), patch.object(greet,'desktop_theme',return_value='matrix'):
            # root test environment: mock stat owner only by running as normal user, see invocation.
            if self.pref.stat().st_uid == 0: self.skipTest('run unprivileged')
            self.assertEqual(greet.preference('sync',self.pref),'auto:matrix')
            self.assertEqual(greet.preference('debian',self.pref),'fixed:debian')
            self.assertEqual(greet.preference('sync',self.pref),'fixed:debian')
            self.assertEqual(greet.preference('auto',self.pref),'auto:matrix')
            self.assertEqual(greet.preference('status',self.pref),'auto:matrix')
            self.assertEqual(greet.preference('flightdeck',self.pref),'fixed:flightdeck')
            self.assertEqual(greet.preference('sync',self.pref),'fixed:flightdeck')
    def test_symlink_rejected(self):
        link = self.root/'link'; link.symlink_to(self.pref)
        with self.assertRaises(OSError): greet.preference('matrix',link)
        self.assertEqual(self.pref.read_text(),'auto:field\n')
    def test_desktop_theme(self):
        state=self.root/'.config/swirldesk/state'; state.mkdir(parents=True)
        with patch.object(greet.Path,'home',return_value=self.root):
            for theme in greet.THEMES:
                (state/'current_theme_name').write_text('swirldesk-'+theme+'\n')
                self.assertEqual(greet.desktop_theme(),theme)
            (state/'current_theme_name').write_text('evil\n')
            self.assertEqual(greet.desktop_theme(),'field')
    def test_invalid_parse(self):
        self.assertEqual(greet.parse(b'fixed:matrix\n'),('fixed','matrix'))
        self.assertEqual(greet.parse(b'fixed:matrix\nextra'),('auto','field'))
    def test_controls(self):
        for rel in ('scripts/field-control.py','scripts/control-center-fallback.sh','themes/swirldesk-matrix/control/matrix_operator.py','themes/swirldesk-matrix/control/fallback.sh'):
            self.assertIn('greet-theme-menu.sh',(ROOT/rel).read_text())
        self.assertIn('greet-theme.py" sync',(ROOT/'scripts/theme-switcher.sh').read_text())

if __name__ == '__main__': unittest.main()
