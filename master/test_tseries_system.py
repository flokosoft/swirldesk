#!/usr/bin/env python3
"""Shared monitor profiles, entry points and unsupported-theme guard."""
import importlib.util, json, sys, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
m=load('system','scripts/sandline-system.py')
c=load('control','scripts/sandline-control.py')
class TSeriesSystem(unittest.TestCase):
    def test_profiles(self):
        a=m.system_profile('swirldesk-sandline');b=m.system_profile('swirldesk-tseries')
        self.assertEqual(a['css'],m.CSS);self.assertEqual(a['app_id'],'de.swirldesk.SandlineSystem')
        self.assertEqual(b['app_id'],'de.swirldesk.TSeriesSystem');self.assertEqual(b['name'],'T-SERIES');self.assertEqual(b['style'],'tseries-system')
        self.assertNotEqual(a['app_id'],b['app_id']);self.assertEqual(a['cpu'],(.824,.706,.549))
    def test_palette(self):
        b=m.system_profile('swirldesk-tseries');self.assertIn('#ff7777',b['css']);self.assertIn('#141516',b['css']);self.assertNotIn('#d2b48c',b['css']);self.assertNotEqual(b['rx'],b['tx'])
        for k in ('cpu','ram','rx','tx','grid'):
            self.assertEqual(len(b[k]),3);self.assertTrue(all(0<=v<=1 for v in b[k]))
    def test_other_themes_guard(self):
        for theme in (None,'swirldesk-field','swirldesk-matrix','swirldesk-debian','swirldesk-graphite','../bad'):
            self.assertIsNone(m.system_profile(theme))
            with patch.object(m,'read',return_value=theme),patch.object(sys,'argv',['swirl-system']):self.assertEqual(m.main(),1)
    def test_waybar(self):
        cfg=json.loads((ROOT/'themes/swirldesk-tseries/waybar/config').read_text())
        for k in ('cpu','memory','disk'):
            self.assertEqual(cfg[k]['on-click'],'~/.config/swirldesk/bin/swirl-system');self.assertIn('btop',cfg[k]['on-click-right']);self.assertIn('Linksklick',cfg[k]['tooltip-format']);self.assertIn(k,cfg['modules-right'])
    def test_control_capability(self):
        a=c.control_profile('swirldesk-sandline');b=c.control_profile('swirldesk-tseries')
        self.assertTrue(a['system'] and b['system']);self.assertTrue(a['widgets']);self.assertTrue(b['widgets'])
        self.assertIn("if profile['system']: self.action(b,profile['name']+' Systemmonitor öffnen'",(ROOT/'scripts/sandline-control.py').read_text())
    def test_floating_and_lifecycle_wiring(self):
        rules=(ROOT/'themes/swirldesk-tseries/hypr/appearance.conf').read_text();self.assertIn('match:title = ^(T-SERIES SYSTEM)$',rules);self.assertIn('float = on',rules);self.assertNotIn('workspace =',rules)
        s=(ROOT/'scripts/sandline-system.py').read_text();self.assertIn("if read(ROOT/'state/current_theme_name') != theme:self.win.close();return False",s);self.assertIn("application_id=profile['app_id']",s);self.assertNotIn('swirl-system',(ROOT/'hypr/conf/autostart.conf').read_text())
if __name__=='__main__':unittest.main()
