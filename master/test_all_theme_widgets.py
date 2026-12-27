#!/usr/bin/env python3
"""All seven utility profiles, Waybar integration, control actions and data preservation."""
import importlib.util
import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
THEMES={'field':'FIELD','matrix':'MATRIX','debian':'DEBIAN','graphite':'GRAPHITE','sandline':'SANDLINE','tseries':'T-SERIES','flightdeck':'FLIGHTDECK'}

def load(app):
    spec=importlib.util.spec_from_file_location(app,ROOT/'scripts'/f'sandline-{app}.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

def contrast(a,b):
    def luminance(s):
        vals=[int(s[i:i+2],16)/255 for i in (1,3,5)]
        return sum(k*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for k,v in zip((.2126,.7152,.0722),vals))
    x,y=sorted((luminance(a),luminance(b)))
    return (y+.05)/(x+.05)

class Integration(unittest.TestCase):
    def test_profiles_and_contrast(self):
        palettes=json.loads((ROOT/'scripts/widget-palettes.json').read_text())
        for app in ('music','notes'):
            mod=load(app);self.assertEqual(set(mod.PROFILES),{'swirldesk-'+t for t in THEMES})
            for t,p in palettes.items():
                with self.subTest(app=app,theme=t):
                    col=p['colors'];profile=mod.PROFILES['swirldesk-'+t];css=profile['css']
                    self.assertEqual(profile['name'],THEMES[t]);self.assertEqual(profile['style'],t+'-'+app)
                    self.assertIn('window.'+profile['style'],css);self.assertNotIn('.tseries-',css)
                    self.assertIn(col['#ff7777'],css);self.assertIn(col['#8c252c'],css)
                    self.assertIn('check:checked',css);self.assertIn('-gtk-icon-source:builtin',css)
                    for fg,bg in [('#e6e6e6','#141516'),('#ff7777','#141516'),('#b7b7ba','#141516'),('#ffffff','#8c252c'),('#ffffff','#a52830'),('#e6e6e6','#602529')]:
                        self.assertGreaterEqual(contrast(col[fg],col[bg]),4.5,(t,fg,bg))
                    if app=='notes':self.assertIn('selection',css);self.assertIn('view-active',css)
                    else:self.assertIn('scale highlight',css);self.assertIn(col['#d32f2f'],css)

    def test_waybar_and_rules(self):
        for t,name in THEMES.items():
            base=ROOT/'themes'/('swirldesk-'+t);c=json.loads((base/'waybar/config').read_text())
            groups=[c['modules-'+s] for s in ('left','center','right')]
            group=next(g for g in groups if 'hyprland/workspaces' in g);i=group.index('hyprland/workspaces')
            css=(base/'waybar/style.css').read_text()
            if t=='flightdeck':
                self.assertEqual(c['modules-left'][-2:],['custom/music','custom/notes'])
                self.assertEqual(c['modules-center'],['hyprland/workspaces']);self.assertTrue(c['fixed-center'])
                self.assertIn('image#flightdeck-wing',c['modules-left'])
                self.assertIn('#image.flightdeck-wing',css)
            else:
                self.assertEqual(group[i-2:i],['custom/music','custom/notes']);self.assertFalse(c['fixed-center'])
                self.assertLessEqual(c['hyprland/window']['max-length'],22)
                self.assertRegex(css,r'#custom-music,\s*#custom-notes\s*\{[^}]*min-width:')
            rules=(base/'hypr/appearance.conf').read_text()
            for app,key in [('music','M'),('notes','N')]:
                module='custom/'+app
                self.assertEqual(sum(g.count(module) for g in groups),1);self.assertEqual(c[module]['on-click'],f'~/.config/swirldesk/bin/swirl-{app}')
                self.assertIn(name,c[module]['tooltip-format']);self.assertIn('SUPER + '+key,c[module]['tooltip-format'])
                self.assertIn(f'match:title = ^({name} {app.upper()})$',rules)
                self.assertEqual(rules.count(f'bind = SUPER, {key}, exec, ~/.config/swirldesk/bin/swirl-{app}'),1)

    def test_wireguard(self):
        for t in ('sandline','graphite','tseries','debian','matrix','flightdeck'):
            base=ROOT/'themes'/('swirldesk-'+t)/'waybar';c=json.loads((base/'config').read_text())
            self.assertEqual(c['modules-right'].count('custom/wireguard'),1)
            w=c['custom/wireguard'];self.assertIn('wg-status.sh',w['exec']);self.assertIn('wireguard-toggle.sh',w['on-click']);self.assertEqual(w['return-type'],'json')
            if t in ('sandline','graphite','tseries','flightdeck'):
                self.assertEqual(c['modules-right'][c['modules-right'].index('network')+1],'custom/wireguard')
                self.assertIn('#custom-wireguard.connected',(base/'style.css').read_text())
        self.assertIn('wireguard-toggle.sh',json.loads((ROOT/'themes/swirldesk-field/waybar/config').read_text())['custom/field-comms']['on-click-right'])
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'nmcli';p.write_text('#!/bin/sh\nprintf "%s\\n" "$VPN_TEST"\n');p.chmod(0o755)
            for value,status in [('mikrotik test','connected'),('other test','disconnected')]:
                out=subprocess.check_output(['bash',str(ROOT/'scripts/wg-status.sh')],env={**os.environ,'PATH':td+':'+os.environ['PATH'],'VPN_TEST':value},text=True)
                self.assertEqual(json.loads(out)['class'],status)

    def test_control_fallback_actions(self):
        with tempfile.TemporaryDirectory() as td:
            h=Path(td);r=h/'.config/swirldesk';(r/'state').mkdir(parents=True);(r/'bin').mkdir();b=h/'bin';b.mkdir()
            f=b/'fuzzel';f.write_text('#!/bin/sh\ncat > "$HOME/options"\nprintf "%s\\n" "$CHOICE"\n');f.chmod(0o755)
            for app in ('music','notes'):
                f=r/'bin'/('swirl-'+app);f.write_text(f'#!/bin/sh\necho {app}\n');f.chmod(0o755)
            for t in THEMES:
                (r/'state/current_theme_name').write_text('swirldesk-'+t)
                for app,choice in [('music','19 // TOOLS       Music'),('notes','20 // TOOLS       Notes & Tasks')]:
                    script=ROOT/'scripts/control-center-fallback.sh'
                    if t=='matrix':
                        script=ROOT/'themes/swirldesk-matrix/control/fallback.sh';choice='music' if app=='music' else 'notes & tasks'
                    out=subprocess.check_output(['bash',str(script)],env={**os.environ,'HOME':str(h),'PATH':str(b)+':'+os.environ['PATH'],'CHOICE':choice},text=True)
                    self.assertEqual(out.strip(),app);self.assertIn(choice,(h/'options').read_text())
        for file in ('scripts/field-control.py','themes/swirldesk-matrix/control/matrix_operator.py','scripts/sandline-control.py'):
            s=(ROOT/file).read_text()
            for app in ('music','notes'):self.assertIn('swirl-'+app,s)

    def test_shared_database_across_all_themes(self):
        mod=load('notes')
        with tempfile.TemporaryDirectory() as td,patch.dict(os.environ,{'XDG_DATA_HOME':td}):
            for i,t in enumerate(THEMES):
                with patch.object(mod,'active_theme',return_value='swirldesk-'+t):
                    store=mod.Store(mod.data_path())
                    if i==0:
                        n=store.create('note');store.save(n,'Shared','content','test',True,False)
                        k=store.create('task');store.save(k,'Task','text','test',False,True)
                    self.assertEqual(store.get(n)['body'],'content');self.assertEqual(store.get(k)['done'],1)
                    self.assertIn('# '+THEMES[t],mod.markdown(store.list(),THEMES[t]));store.close()

if __name__=='__main__':unittest.main()
