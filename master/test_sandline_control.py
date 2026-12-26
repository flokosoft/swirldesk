#!/usr/bin/env python3
import importlib.util, os, subprocess, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('panel',ROOT/'scripts/sandline-control.py'); panel=importlib.util.module_from_spec(spec);spec.loader.exec_module(panel)
class Control(unittest.TestCase):
    def test_cpu(self):
        self.assertEqual(panel.cpu_percent((100,40),(200,65)),75)
        for a,b in [(None,(200,65)),((100,40),(100,40)),((100,40),(90,30)),((100,40),(110,70))]:self.assertIsNone(panel.cpu_percent(a,b))
    def test_ram(self):
        self.assertEqual(panel.ram_percent('MemTotal: 1000 kB\nMemAvailable: 250 kB'),75)
        self.assertIsNone(panel.ram_percent('MemTotal: 0 kB\nMemAvailable: 1 kB'))
        self.assertIsNone(panel.ram_percent(''))
    def test_monitors(self):
        self.assertEqual(panel.monitors('[{"name":"DP-1","width":2560,"height":1440,"refreshRate":60},{"disabled":true}]'),['DP-1  ·  2560 × 1440  ·  60.0 Hz'])
        self.assertIsNone(panel.monitors('bad'));self.assertEqual(panel.monitors('[]'),[])
    def test_missing_commands(self):
        with patch.object(panel,'query',return_value=None):
            _,v=panel.snapshot(None)
        for key in ('cpu','network','audio','bluetooth','displays','login'):
            self.assertIn(v[key],(None,'N/A'))
    def test_dispatch(self):
        with tempfile.TemporaryDirectory() as d:
            home=Path(d);r=home/'.config/swirldesk';(r/'state').mkdir(parents=True);(r/'scripts').mkdir();(r/'themes/swirldesk-matrix/control').mkdir(parents=True)
            for path in ('scripts/sandline-control-open.sh','scripts/field-control-toggle.sh','themes/swirldesk-matrix/control/open.sh','scripts/control-center-fallback.sh'):
                p=r/path;p.write_text('#!/bin/sh\nprintf "%s" "'+path+'"\n');p.chmod(0o755)
            for theme,expected in [('sandline','scripts/sandline-control-open.sh'),('tseries','scripts/sandline-control-open.sh'),('field','scripts/field-control-toggle.sh'),('matrix','themes/swirldesk-matrix/control/open.sh'),('debian','scripts/control-center-fallback.sh'),('graphite','scripts/control-center-fallback.sh')]:
                (r/'state/current_theme_name').write_text('swirldesk-'+theme+'\n')
                p=subprocess.run(['bash',str(ROOT/'scripts/control-center.sh')],env={**os.environ,'HOME':str(home)},capture_output=True,text=True,check=True)
                self.assertEqual(p.stdout,expected)
    def test_fallback(self):
        with tempfile.TemporaryDirectory() as d:
            h=Path(d);r=h/'.config/swirldesk/scripts';r.mkdir(parents=True);b=h/'bin';b.mkdir()
            for p,body in [(b/'python3','exit 1'),(b/'notify-send','exit 0'),(r/'control-center-fallback.sh','echo fallback')]:
                p.write_text('#!/bin/sh\n'+body+'\n');p.chmod(0o755)
            p=subprocess.run(['bash',str(ROOT/'scripts/sandline-control-open.sh')],env={**os.environ,'HOME':str(h),'PATH':str(b)+':'+os.environ['PATH']},capture_output=True,text=True,check=True)
            self.assertEqual(p.stdout.strip(),'fallback')
if __name__=='__main__':unittest.main()
