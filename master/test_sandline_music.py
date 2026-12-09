#!/usr/bin/env python3
import importlib.util, json, os, tempfile, unittest
from pathlib import Path
from unittest.mock import patch, Mock
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('music',ROOT/'scripts/sandline-music.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def props(**kw):
    p={'Metadata':{'xesam:title':' Desert  Horizon ','xesam:artist':['A','B'],'xesam:album':'Album','mpris:trackid':'/track/1','mpris:length':180000000,'mpris:artUrl':'file:///tmp/cover.jpg'},'Position':60000000,'Volume':.6,'PlaybackStatus':'Playing','CanControl':True,'CanPlay':True,'CanPause':True,'CanGoNext':True,'CanGoPrevious':True,'CanSeek':True,'Shuffle':False,'LoopStatus':'None'};p.update(kw);return p
class MusicTests(unittest.TestCase):
    def test_metadata(self):
        s=m.snapshot('sone',props());self.assertEqual((s['title'],s['artist'],s['album'],s['position']),('Desert Horizon','A, B','Album',60000000));self.assertEqual(m.duration(s['position']),'1:00')
    def test_sone_auto(self):
        p={k:m.snapshot(k,props()) for k in ('firefox','sone','vlc')};self.assertEqual(m.choose(p),'sone');self.assertEqual(m.choose(p,'vlc'),'vlc');p['sone']['status']='Paused';self.assertEqual(m.choose(p),'firefox');self.assertIsNone(m.choose({}))
    def test_read_only(self):
        s=m.snapshot('sone',props(CanControl=False));self.assertTrue(all(m.command(s,k,.4) is None for k in ('toggle','next','previous','seek','volume','shuffle','loop')))
    def test_transport(self):
        s=m.snapshot('sone',props());self.assertEqual(m.command(s,'toggle')[0],'Pause');self.assertEqual(m.command(s,'next')[0],'Next');self.assertEqual(m.command(s,'previous')[0],'Previous');s['status']='Paused';self.assertEqual(m.command(s,'toggle')[0],'Play')
    def test_seek(self):
        s=m.snapshot('sone',props());self.assertEqual(m.command(s,'seek',.5),('SetPosition','(ox)',('/track/1',90000000)));self.assertIsNone(m.command(s,'seek',float('nan')));s['seek']=False;self.assertIsNone(m.command(s,'seek',.5))
    def test_volume_shuffle_loop(self):
        s=m.snapshot('sone',props());self.assertEqual(m.command(s,'volume',2),('Volume','d',1.));self.assertEqual(m.command(s,'shuffle'),('Shuffle','b',True));self.assertEqual(m.command(s,'loop'),('LoopStatus','s','Playlist'))
    def test_missing_and_invalid(self):
        s=m.snapshot('sone',props(Metadata={'mpris:trackid':'bad','mpris:length':-1},Volume=float('inf')));self.assertIsNone(s['volume']);self.assertIsNone(s['track']);self.assertIsNone(s['length']);self.assertFalse(s['seek']);self.assertIsNone(m.snapshot('x',{})['position'])
    def test_target(self):
        s=m.snapshot('sone',props());s['owner']=':1.2';t=dict(s,owner=':1.3');self.assertFalse(m.same_target(s,t,'toggle'));self.assertFalse(m.same_target(s,dict(s,track='/track/2'),'seek'));self.assertTrue(m.same_target(s,s,'seek'))
    def test_cover_policy(self):
        for u in ('http://resources.tidal.com/images/a.jpg','https://resources.tidal.com.evil/images/a.jpg','https://evil@resources.tidal.com/images/a.jpg','https://resources.tidal.com:444/images/a.jpg','https://resources.tidal.com/private','https://resources.tidal.com/images/a.jpg?token=abc','file://other/tmp/a.jpg','https://127.0.0.1/a'):self.assertIsNone(m.cover_kind(u),u)
        u='https://resources.tidal.com/images/a.jpg';self.assertEqual(m.cover_kind(u),'tidal')
        with patch.object(m,'build_opener') as op:self.assertIsNone(m.cover_bytes(u));op.assert_not_called()
    def test_local_art(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'cover.png';data=b'\x89PNG\r\n\x1a\nabc';p.write_bytes(data);self.assertEqual(m.cover_bytes(p.as_uri()),data);p.write_bytes(b'not an image');self.assertIsNone(m.cover_bytes(p.as_uri()));p.unlink();os.mkfifo(p);self.assertIsNone(m.cover_bytes(p.as_uri()))
    def test_tidal_art(self):
        u='https://resources.tidal.com/images/a.jpg';response=Mock();response.__enter__=Mock(return_value=response);response.__exit__=Mock(return_value=False);response.read.return_value=b'\xff\xd8\xffx'
        with patch.object(m,'build_opener') as op:op.return_value.open.return_value=response;self.assertEqual(m.cover_bytes(u,True),b'\xff\xd8\xffx');response.read.assert_called_once_with(m.MAX_ART+1)
    def test_bus_uses_unique_owner(self):
        bus=m.Bus.__new__(m.Bus);bus.GLib=Mock();bus.call=Mock(side_effect=[(['org.mpris.MediaPlayer2.sone','unrelated'],),(':1.77',),(props(),)]);s=bus.players()['org.mpris.MediaPlayer2.sone'];self.assertEqual(s['owner'],':1.77');bus.call=Mock();bus.perform(s,'seek',.25);bus.call.assert_called_once_with(':1.77',m.PATH,m.PLAYER,'SetPosition','(ox)',('/track/1',45000000))
    def test_integrations(self):
        c=json.loads((ROOT/'themes/swirldesk-sandline/waybar/config').read_text());self.assertIn('custom/music',c['modules-right']);self.assertIn('swirl-music',c['custom/music']['on-click']);self.assertIn('swirl-music',(ROOT/'scripts/sandline-control.py').read_text());self.assertIn('SANDLINE MUSIC',(ROOT/'themes/swirldesk-sandline/hypr/appearance.conf').read_text());self.assertTrue(os.access(ROOT/'bin/swirl-music',os.X_OK))
if __name__=='__main__':unittest.main()
