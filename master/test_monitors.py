#!/usr/bin/env python3
"""Pure monitor regression; no real compositor, theme or power calls."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec=importlib.util.spec_from_file_location('monitor_manager',Path(__file__).resolve().parents[1]/'scripts/monitor-manager.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def display(name,desc,geometry):
    w,h,x,y=geometry
    return dict(name=name,description=desc,width=w,height=h,x=x,y=y,scale=1,transform=0)

class MonitorTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        m.PROFILE=Path(self.tmp.name)/'profile.json'
        self.profile={'left':'Test LEFT','right':'Test RIGHT'}
        self.save()
        self.assertTrue(m.load_profile())
    def save(self): m.PROFILE.write_text(json.dumps(self.profile))
    def dock(self,left='DP-9',right='DP-10'):
        d=m.desired('dock')
        return [display(m.INTERNAL,'internal',d['laptop']),display(left,m.LEFT,d['left']),display(right,m.RIGHT,d['right'])]
    def test_mobile(self):
        d=display('eDP-1','internal',m.desired('mobile')['laptop'])
        mode,roles=m.topology([d]); self.assertEqual(mode,'mobile');self.assertFalse(m.layout(mode,roles))
    def test_hardware_identity(self):
        mode,roles=m.topology(self.dock('DP-45','DP-17'));self.assertEqual(mode,'dock');self.assertEqual(roles['left']['name'],'DP-45')
    def test_unknown(self):
        self.assertEqual(m.topology(self.dock()[:2]),(None,{}))
        self.assertEqual(m.topology(self.dock()+[display('DP-99','other',(1920,1080,0,0))]),(None,{}))
    def test_workspace_plan(self):
        mode,roles=m.topology(self.dock()); saved=m.snapshot([{'id':2,'monitor':'DP-10'},{'id':9,'monitor':'eDP-1'}],roles)
        self.assertEqual(saved,{2:'right'});self.assertEqual(m.workspace_plan(mode,roles,saved),({9:'DP-9',10:'eDP-1'},{2:'DP-10',9:'DP-9',10:'eDP-1'}))
    def test_custom_geometry(self):
        self.profile.update(internal='eDP-2',dock_layout={'left':[1280,720,0,0],'right':[1280,720,1280,0],'laptop':[1600,900,1280,720]});self.save();m.load_profile()
        self.assertEqual(m.topology(self.dock())[0],'dock');self.assertEqual(m.desired('mobile')['laptop'],(1600,900,0,0))
    def test_invalid_geometry(self):
        self.profile['dock_layout']={'left':[0,0,0,0]};self.save()
        with self.assertRaises(ValueError): m.load_profile()
    def test_no_profile(self):
        m.PROFILE.unlink();self.assertFalse(m.load_profile())
    def test_verify_change(self):
        correct=self.dock();wrong=[dict(x) for x in correct];wrong[0]['x']=0
        mode,roles=m.topology(wrong)
        with patch.object(m,'read',return_value=correct),patch.object(m,'command') as cmd,patch.object(m.time,'sleep'):
            self.assertTrue(m.layout(mode,roles));cmd.assert_called_once_with('keyword','monitor','eDP-1,1920x1200@60,1920x1080,1')
    def test_ignored_command(self):
        wrong=self.dock();wrong[0]['x']=0;mode,roles=m.topology(wrong)
        with patch.object(m,'read',return_value=wrong),patch.object(m,'command'),patch.object(m.time,'sleep'):
            with self.assertRaisesRegex(RuntimeError,'nicht bestätigt'):m.layout(mode,roles)
    def test_external_mismatch(self):
        wrong=self.dock();wrong[1]['x']=20;mode,roles=m.topology(wrong)
        with patch.object(m,'command') as cmd:
            with self.assertRaises(RuntimeError):m.layout(mode,roles)
            cmd.assert_not_called()

    def test_transient_layout_error_recovers(self):
        monitors=self.dock();state=m.WatchState();state.candidate=m.signature(monitors);state.since=0
        with patch.object(m.time,'monotonic',return_value=10),patch.object(m,'read',side_effect=lambda kind: monitors if kind=='monitors' else []),patch.object(m,'layout',side_effect=[RuntimeError('temporary'),False]) as layout,patch.object(m,'workspaces'),patch.object(m,'refresh_waybar') as bar:
            state.tick();self.assertIsNone(state.last);self.assertEqual(state.retry_at,12)
            state.tick();self.assertEqual(layout.call_count,1)
            state.retry_at=0;state.tick();self.assertEqual(state.last,state.candidate);bar.assert_called_once_with(ensure=True)
    def test_partial_topology_no_writes(self):
        monitors=self.dock()[:2];state=m.WatchState();state.candidate=m.signature(monitors);state.since=0
        with patch.object(m.time,'monotonic',return_value=10),patch.object(m,'read',return_value=monitors),patch.object(m,'layout') as layout,patch.object(m,'refresh_waybar') as bar:
            state.tick();layout.assert_not_called();bar.assert_not_called()
    def test_hotplug_restart_once_and_reload_not_restart(self):
        monitors=self.dock();state=m.WatchState();state.last=(('eDP-1','internal'),);state.candidate=m.signature(monitors);state.since=0
        with patch.object(m.time,'monotonic',return_value=10),patch.object(m,'read',side_effect=lambda kind: monitors if kind=='monitors' else []),patch.object(m,'layout',return_value=False),patch.object(m,'workspaces'),patch.object(m,'refresh_visual') as visual,patch.object(m,'refresh_waybar') as bar:
            state.tick();bar.assert_called_once_with(ensure=False);visual.assert_called_once()
            state.pending_reload=True;state.tick();bar.assert_called_once();visual.assert_called_once()
    def test_waybar_failure_retry_ensure_and_limit(self):
        state=m.WatchState();state.bar_pending=state.bar_force_restart=True
        with patch.object(m,'refresh_waybar',side_effect=RuntimeError('temporary')) as bar:
            for _ in range(4):
                state.bar_at=0;state.retry_ui()
            self.assertEqual(bar.call_count,3);self.assertEqual([x.kwargs['ensure'] for x in bar.call_args_list],[False,True,True]);self.assertFalse(state.bar_pending)
    def test_ipc_reconnect_is_bounded(self):
        import os
        env={'XDG_RUNTIME_DIR':self.tmp.name,'HYPRLAND_INSTANCE_SIGNATURE':'test'}
        with patch.dict(os.environ,env),patch.object(m.socket,'socket') as sock,patch.object(m.time,'sleep'),patch.object(m.time,'monotonic',side_effect=[0,0,1,31]):
            sock.return_value.__enter__.return_value.connect.side_effect=OSError('not ready')
            self.assertEqual(m.watch(),1);self.assertEqual(sock.call_count,2)

if __name__=='__main__':unittest.main()
