#!/usr/bin/env python3
"""No real Waybar, signals or compositor; exercise hotplug and serialized restart policy."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, Mock

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
w=load('waybar_restart','scripts/waybar-restart.py')
m=load('monitor_manager','scripts/monitor-manager.py')
i=load('installer','master/install.py')

class WaybarTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.runtime=self.tmp.name
        self.proc=Mock();self.proc.poll.return_value=None
    def test_existing_startup(self):
        with patch.object(w,'session_pids',return_value=[12]),patch.object(w,'stop') as stop,patch.object(w.subprocess,'Popen') as spawn:
            w.restart(self.runtime,'wayland-1',True);stop.assert_not_called();spawn.assert_not_called()
    def test_wait_for_old_and_spawn_once(self):
        with patch.object(w,'session_pids',side_effect=[[12,13],[12],[]]),patch.object(w,'stop') as stop,patch.object(w.time,'sleep'),patch.object(w.subprocess,'Popen',return_value=self.proc) as spawn:
            w.restart(self.runtime,'wayland-1');self.assertEqual(stop.call_count,2);spawn.assert_called_once();self.assertEqual(spawn.call_args.args[0],['waybar']);self.assertTrue(spawn.call_args.kwargs['start_new_session'])
    def test_duplicate_startup(self):
        with patch.object(w,'session_pids',side_effect=[[12,13],[]]),patch.object(w,'stop') as stop,patch.object(w.time,'sleep'),patch.object(w.subprocess,'Popen',return_value=self.proc) as spawn:
            w.restart(self.runtime,'wayland-1',True);self.assertEqual(stop.call_count,2);spawn.assert_called_once()
    def test_old_stubborn(self):
        with patch.object(w,'session_pids',return_value=[12]),patch.object(w,'stop'),patch.object(w.time,'monotonic',side_effect=[0,6]),patch.object(w.subprocess,'Popen') as spawn:
            with self.assertRaisesRegex(RuntimeError,'kein zweiter'):w.restart(self.runtime,'wayland-1')
            spawn.assert_not_called()
    def test_start_failure(self):
        self.proc.poll.return_value=1;self.proc.returncode=1
        with patch.object(w,'session_pids',return_value=[]),patch.object(w.time,'sleep'),patch.object(w.subprocess,'Popen',return_value=self.proc):
            with self.assertRaisesRegex(RuntimeError,'beendet'):w.restart(self.runtime,'wayland-1')
    def test_session_scope(self):
        # Real temporary files with process-like records, no actual signals.
        base=Path(self.runtime)
        for pid,display,comm in [(12,'wayland-1','waybar'),(13,'wayland-2','waybar'),(14,'wayland-1','other'),(15,'wayland-1','waybar')]:
            p=base/str(pid);p.mkdir();(p/'comm').write_text(comm+'\n');(p/'environ').write_bytes(f'WAYLAND_DISPLAY={display}\0XDG_RUNTIME_DIR={self.runtime if pid!=15 else "/other"}\0'.encode())
        with patch.object(w,'Path',return_value=base):
            self.assertEqual(w.session_pids(self.runtime,'wayland-1'),[12])
    def test_no_restart_on_reload(self):
        state=m.WatchState()
        with patch.object(m,'refresh_visual') as visual,patch.object(m,'refresh_waybar') as bar:
            state.retry_ui();visual.assert_not_called();bar.assert_not_called()
            state.visual_pending=True;state.retry_ui();visual.assert_called_once();bar.assert_not_called()
    def test_hotplug_all_themes_and_independent_failure(self):
        state=m.WatchState();state.visual_pending=state.bar_pending=state.bar_force_restart=True
        with patch.object(m,'refresh_visual',side_effect=RuntimeError('test')) as visual,patch.object(m,'refresh_waybar') as bar:
            state.retry_ui();visual.assert_called_once();bar.assert_called_once_with(ensure=False)
            self.assertTrue(state.visual_pending);self.assertFalse(state.bar_pending)
    def test_start_retries_then_success(self):
        bad=Mock();bad.poll.return_value=1;bad.returncode=1
        with patch.object(w,'session_pids',return_value=[]),patch.object(w.time,'sleep'),patch.object(w.subprocess,'Popen',side_effect=[bad,self.proc]) as spawn:
            w.restart(self.runtime,'wayland-1');self.assertEqual(spawn.call_count,2)
    def test_start_retry_limit(self):
        self.proc.poll.return_value=1;self.proc.returncode=1
        with patch.object(w,'session_pids',return_value=[]),patch.object(w.time,'sleep'),patch.object(w.subprocess,'Popen',return_value=self.proc) as spawn:
            with self.assertRaises(RuntimeError):w.restart(self.runtime,'wayland-1')
            self.assertEqual(spawn.call_count,3)
    def test_field_and_other_configs(self):
        for theme in ('field','matrix','graphite','debian'):
            data=json.loads((ROOT/f'themes/swirldesk-{theme}/waybar/config').read_text())
            self.assertNotIn('persistent-workspaces',data['hyprland/workspaces'])
    def test_manual_field_fix(self):
        rel='themes/swirldesk-field/waybar/config';src=ROOT/rel;dst=Path(self.runtime)/'config';data=json.loads(src.read_text());dst.write_text(json.dumps(data));self.assertTrue(i.equivalent_field_workspace_fix(rel,src,dst));data['hyprland/workspaces']['format']='changed';dst.write_text(json.dumps(data));self.assertFalse(i.equivalent_field_workspace_fix(rel,src,dst));dst.unlink();dst.symlink_to(src);self.assertFalse(i.equivalent_field_workspace_fix(rel,src,dst))

if __name__=='__main__':unittest.main()
