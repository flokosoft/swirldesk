#!/usr/bin/env python3
"""Profile and integration checks for shared Music and Notes (no PyGObject required)."""
import importlib.util, json, os, re, subprocess, tempfile, unittest, ast
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
THEME=ROOT/'themes/swirldesk-tseries'
def load(name):
    p=ROOT/f'scripts/sandline-{name}.py';spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
music,notes,control=map(load,('music','notes','control'))
class Widgets(unittest.TestCase):
    def test_profiles(self):
        for app,m in [('music',music),('notes',notes)]:
            profile=getattr(m,app+'_profile');a=profile('swirldesk-sandline');b=profile('swirldesk-tseries')
            self.assertEqual(a['css'],m.CSS);self.assertEqual(a['style'],'sand-'+app)
            self.assertEqual(b['name'],'T-SERIES');self.assertEqual(b['style'],'tseries-'+app)
            self.assertEqual(b['css'],m.TSERIES_CSS);self.assertIn('#141516',b['css']);self.assertIn('#ff7777',b['css']);self.assertIn('#8c252c',b['css']);self.assertNotIn('#d2b48c',b['css'])
    def test_unsupported_themes(self):
        for app,m in [('music',music),('notes',notes)]:
            for name in (None,'swirldesk-unknown','../bad'):
                self.assertIsNone(getattr(m,app+'_profile')(name))
                with patch.object(m,'active_theme',return_value=name):self.assertEqual(m.main(),1)
    def test_lifecycle_and_shared_app_id(self):
        for app in ('music','notes'):
            source=(ROOT/f'scripts/sandline-{app}.py').read_text();self.assertEqual(source.count('application_id='),1)
            self.assertIn(f"application_id='org.swirldesk.Sandline{app.title()}'",source)
            self.assertIn('if active_theme()!=theme:self.win.close()',source);self.assertIn('if active_theme()!=theme:\n                if self.win:self.win.close()',source)
            self.assertIn("title=profile['name']+",source);self.assertIn("load_from_data(profile['css'].encode())",source)
        self.assertIn('def before_close(self,*_):return not self.flush()', (ROOT/'scripts/sandline-notes.py').read_text())
    def test_shared_store_and_exports(self):
        with tempfile.TemporaryDirectory() as d,patch.dict(os.environ,{'XDG_DATA_HOME':d}):
            paths=[]
            for theme in ('swirldesk-sandline','swirldesk-tseries','swirldesk-field','swirldesk-matrix','swirldesk-debian','swirldesk-graphite'):
                with patch.object(notes,'active_theme',return_value=theme):paths.append(notes.data_path())
            self.assertEqual(len(set(paths)),1);s=notes.Store(paths[0]);i=s.create('task');s.save(i,'Gemeinsame Aufgabe','Text','Test',True,False);s.close()
            t=notes.Store(paths[1]);self.assertEqual(t.get(i)['title'],'Gemeinsame Aufgabe');t.save(i,'Gemeinsame Aufgabe','Text','Test',True,True);t.close()
            s=notes.Store(paths[0]);self.assertEqual(s.get(i)['done'],1);rows=s.list();s.close()
            self.assertTrue(notes.markdown(rows).startswith('# SANDLINE'));out=Path(d)/'export.md';notes.export(out,rows,'T-SERIES');self.assertIn('# T-SERIES Notes & Tasks',out.read_text());self.assertIn('- [x] Gemeinsame Aufgabe',out.read_text())
    def test_waybar_order_and_actions(self):
        c=json.loads((THEME/'waybar/config').read_text());self.assertEqual(c['modules-left'],['custom/appmenuicon','custom/music','custom/notes','hyprland/workspaces']);self.assertFalse(c['fixed-center']);self.assertLessEqual(c['hyprland/window']['max-length'],22)
        for app,k in [('music','M'),('notes','N')]:
            module='custom/'+app;self.assertEqual(sum(c[key].count(module) for key in ('modules-left','modules-center','modules-right')),1);self.assertEqual(c[module]['on-click'],f'~/.config/swirldesk/bin/swirl-{app}');self.assertIn(f'SUPER + {k}',c[module]['tooltip-format']);self.assertIn('T-SERIES',c[module]['tooltip-format'])
        self.assertIn('swirl-system',c['cpu']['on-click']);self.assertIn('btop',c['cpu']['on-click-right'])
        css=(THEME/'waybar/style.css').read_text();block=re.search(r'#custom-music,\s*#custom-notes\s*\{([^}]+)\}',css).group(1);self.assertIn('min-width: 64px',block);self.assertIn('padding: 0 8px',block)
    def test_window_rules_and_shortcuts(self):
        s=(THEME/'hypr/appearance.conf').read_text()
        for app,k in [('music','M'),('notes','N')]:
            self.assertIn(f'match:title = ^(T-SERIES {app.upper()})$',s);self.assertEqual(s.count(f'bind = SUPER, {k}, exec, ~/.config/swirldesk/bin/swirl-{app}'),1)
        self.assertNotIn('workspace =',s)
    def test_control_actions(self):
        self.assertTrue(control.control_profile('swirldesk-tseries')['widgets']);self.assertTrue(control.control_profile('swirldesk-sandline')['widgets']);s=(ROOT/'scripts/sandline-control.py').read_text()
        for text,app in [('Music','music'),('Notes & Tasks','notes')]:self.assertIn(f"profile['name']+' {text} öffnen',ROOT/'bin/swirl-{app}'",s)
    def test_help_in_all_scopes(self):
        with tempfile.TemporaryDirectory() as d:
            h=Path(d);conf=h/'.config/hypr/conf';conf.mkdir(parents=True);(conf/'keybinds.conf').write_text('bind = SUPER, E, exec, thunar\n');state=h/'.config/swirldesk/state';state.mkdir(parents=True);(state.parent/'themes').symlink_to(ROOT/'themes',target_is_directory=True);b=h/'bin';b.mkdir();f=b/'fuzzel';f.write_text('#!/bin/sh\ncat > "$HOME/help-output"\n');f.chmod(0o755)
            for name,label in [('swirldesk-tseries','T-SERIES'),('swirldesk-sandline','SANDLINE'),('swirldesk-field','FIELD'),('swirldesk-matrix','MATRIX'),('swirldesk-debian','DEBIAN'),('swirldesk-graphite','GRAPHITE')]:
                (state/'current_theme_name').write_text(name+'\n');subprocess.run(['bash',str(ROOT/'scripts/keybinds-help-fallback.sh')],env={**os.environ,'HOME':str(h),'PATH':str(b)+':'+os.environ['PATH']},check=True);out=(h/'help-output').read_text();self.assertIn('Dateimanager öffnen',out);self.assertEqual('SUPER + M ' in out,bool(label));self.assertEqual('SUPER + N ' in out,bool(label))
                if label:self.assertIn(label+' Music öffnen',out);self.assertIn(label+' Notes & Tasks öffnen',out)
if __name__=='__main__':unittest.main()
