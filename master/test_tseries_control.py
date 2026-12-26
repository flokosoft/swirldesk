#!/usr/bin/env python3
"""Shared control profiles, routing and native GTK3 CSS parsing (optional Xvfb)."""
import importlib.util, os, subprocess, tempfile, unittest, sys
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('panel',ROOT/'scripts/sandline-control.py'); panel=importlib.util.module_from_spec(spec);spec.loader.exec_module(panel)
class Profiles(unittest.TestCase):
    def test_profiles(self):
        a=panel.control_profile('swirldesk-sandline'); b=panel.control_profile('swirldesk-tseries')
        self.assertEqual(a['css'],panel.CSS);self.assertEqual(a['app_id'],'de.swirldesk.SandlineControl');self.assertNotEqual(a['app_id'],b['app_id']);self.assertEqual(b['name'],'T-SERIES');self.assertEqual(b['style'],'tseries')
        self.assertTrue(a['widgets'] and a['qt']);self.assertTrue(b['widgets']);self.assertTrue(b['qt'])
    def test_unsupported(self):
        for name in (None,'swirldesk-field','swirldesk-matrix','swirldesk-debian','swirldesk-graphite','../bad'):
            self.assertIsNone(panel.control_profile(name))
            with patch.object(panel,'read',return_value=name):self.assertEqual(panel.main(),0)
    def test_css(self):
        c=panel.TSERIES_CSS;self.assertIn('window.tseries',c);self.assertIn('row:selected',c);self.assertIn('#602529',c);self.assertIn('#ff7777',c);self.assertNotIn('#d2b48c',c);self.assertNotIn('.sandline',c)
    def test_entry_points(self):
        import json
        theme=ROOT/'themes/swirldesk-tseries';config=json.loads((theme/'waybar/config').read_text());self.assertIn('control-center.sh',config['custom/appmenuicon']['on-click']);self.assertIn('SPACE, exec, ~/.config/swirldesk/scripts/control-center.sh',(ROOT/'hypr/conf/keybinds.conf').read_text());rules=(theme/'hypr/appearance.conf').read_text();self.assertIn('match:title = ^(T-SERIES CONTROL)$',rules);self.assertIn('float = on',rules);self.assertNotIn('workspace =',rules)
    def test_missing_gtk_tseries(self):
        with tempfile.TemporaryDirectory() as d:
            h=Path(d);r=h/'.config/swirldesk';(r/'state').mkdir(parents=True);(r/'state/current_theme_name').write_text('swirldesk-tseries\n');(r/'scripts').mkdir();b=h/'bin';b.mkdir()
            for p,body in [(b/'python3','exit 1'),(b/'notify-send','echo "$1"'),(r/'scripts/control-center-fallback.sh','echo fallback')]:
                p.write_text('#!/bin/sh\n'+body+'\n');p.chmod(0o755)
            result=subprocess.run(['bash',str(ROOT/'scripts/sandline-control-open.sh')],env={**os.environ,'HOME':str(h),'PATH':str(b)+':'+os.environ['PATH']},capture_output=True,text=True,check=True)
            self.assertEqual(result.stdout.splitlines(),['T-SERIES','fallback'])
    def test_real_telemetry(self):
        with patch.object(panel,'query',return_value=None): old,v=panel.snapshot(None)
        self.assertTrue(old is None or old[0]>=old[1]);self.assertTrue(v['ram'] is None or 0<=v['ram']<=100);self.assertTrue(v['disk'] is None or 0<=v['disk']<=100)
if __name__=='__main__':unittest.main()
