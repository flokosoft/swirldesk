#!/usr/bin/env python3
"""Layout/shortcut contract tests; no actual Waybar/Hyprland session."""
import json, re, os, subprocess, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
THEME=ROOT/'themes/swirldesk-sandline'
class Utilities(unittest.TestCase):
    def setUp(self):
        self.config=json.loads((THEME/'waybar/config').read_text())
        self.css=(THEME/'waybar/style.css').read_text()
    def test_separate_modules(self):
        c=self.config
        self.assertEqual(c['modules-left'],['custom/appmenuicon','custom/music','custom/notes','hyprland/workspaces']);self.assertEqual(c['modules-right'][0],'cpu')
        for name in ('custom/notes','custom/music','cpu'):
            self.assertEqual(sum(c[key].count(name) for key in ('modules-left','modules-center','modules-right')),1)
        self.assertFalse(c['fixed-center']);self.assertLessEqual(c['hyprland/window']['max-length'],22)
    def test_actions_and_readable_labels(self):
        for key,label,command in [('custom/notes','NOTES','swirl-notes'),('custom/music','MUSIC','swirl-music')]:
            self.assertIn(label,self.config[key]['format']);self.assertEqual(self.config[key]['on-click'],f'~/.config/swirldesk/bin/{command}');self.assertTrue(os.access(ROOT/'bin'/command,os.X_OK))
        self.assertIn('swirl-system',self.config['cpu']['on-click']);self.assertIn('btop',self.config['cpu']['on-click-right'])
    def test_label_geometry(self):
        block=re.search(r'#custom-music,\s*#custom-notes\s*\{([^}]+)\}',self.css).group(1)
        for value in ('margin: 4px 2px','padding: 0 9px','min-width: 64px','border-radius: 7px'):
            self.assertIn(value,block)
        self.assertIn('#cpu { padding-left: 5px; }',self.css)
        self.assertIn('#custom-music { margin-left: 8px; }',self.css)
        self.assertIn('#custom-notes { margin-right: 10px; }',self.css)
    def test_shortcut_scope_and_uniqueness(self):
        files=list((ROOT/'hypr').rglob('*.conf'))+list((ROOT/'themes').glob('*/hypr/*.conf'))
        for key,app in [('N','notes'),('M','music')]:
            pattern=re.compile(r'^\s*bind[a-z]*\s*=\s*(?:SUPER|\$mainMod)\s*,\s*'+key+r'\s*,',re.I|re.M)
            hits=[p for p in files if pattern.search(p.read_text())]
            self.assertEqual(hits,[THEME/'hypr/appearance.conf'])
            self.assertEqual(len(pattern.findall(hits[0].read_text())),1)
            self.assertIn(f'bind = SUPER, {key}, exec, ~/.config/swirldesk/bin/swirl-{app}',hits[0].read_text())
            self.assertIn(f'SUPER + {key}',self.config[f'custom/{app}']['tooltip-format'])
        self.assertIn('$mainMod SHIFT, M, exec, ~/.config/swirldesk/scripts/toggle-notifications.sh',(ROOT/'hypr/conf/keybinds.conf').read_text())
    def test_help_only_in_sandline(self):
        with tempfile.TemporaryDirectory() as d:
            home=Path(d);conf=home/'.config/hypr/conf';conf.mkdir(parents=True);(conf/'keybinds.conf').write_text('bind = SUPER, E, exec, thunar\n')
            state=home/'.config/swirldesk/state';state.mkdir(parents=True);(state.parent/'themes').symlink_to(ROOT/'themes',target_is_directory=True)
            binpath=home/'bin';binpath.mkdir();fuzzel=binpath/'fuzzel';fuzzel.write_text('#!/bin/sh\ncat > "$HOME/help-output"\n');fuzzel.chmod(0o755)
            for name in ('swirldesk-sandline','swirldesk-graphite'):
                (state/'current_theme_name').write_text(name+'\n')
                result=subprocess.run(['bash',str(ROOT/'scripts/keybinds-help-fallback.sh')],env={**os.environ,'HOME':str(home),'PATH':str(binpath)+':'+os.environ['PATH']},capture_output=True,text=True)
                self.assertEqual(result.returncode,0,result.stderr)
                text=(home/'help-output').read_text();self.assertIn('Dateimanager öffnen',text);self.assertEqual('SUPER + N ' in text,name.endswith('sandline'));self.assertEqual('SUPER + M ' in text,name.endswith('sandline'));self.assertEqual('SANDLINE Music öffnen' in text,name.endswith('sandline'))
if __name__=='__main__': unittest.main()
