#!/usr/bin/env python3
import importlib.util, json, os, subprocess, tempfile, unittest
from pathlib import Path
from collections import namedtuple
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('system',ROOT/'scripts/sandline-system.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class System(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)
    def put(self,rel,value):
        p=self.p/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(str(value))
    def test_cpu(self):
        self.assertEqual(m.cpu_counter('cpu 10 0 5 80 5 0 0 0 12 4'),(100,85))
        self.assertEqual(m.cpu_load((100,85),(200,160)),25)
        for a,b in [(None,(200,160)),((100,85),(100,85)),((100,85),(90,80)),((100,85),(110,99))]:self.assertIsNone(m.cpu_load(a,b))
        for raw in ('','cpu 1 x 3 4','cpu -1 0 0 0','cpu0 1 2 3 4'):self.assertIsNone(m.cpu_counter(raw))
    def test_ram(self):
        self.assertEqual(m.memory('MemTotal: 1000 kB\nMemAvailable: 250 kB'),(750*1024,1000*1024))
        for raw in ('','MemTotal: 0 kB\nMemAvailable: 0 kB','MemTotal: 1 kB\nMemAvailable: 2 kB'):self.assertIsNone(m.memory(raw))
    def test_network_interfaces(self):
        for name in ('enp0','lo','wg0','br0'):
            self.put(f'class/net/{name}/statistics/rx_bytes',123);self.put(f'class/net/{name}/statistics/tx_bytes',45)
        (self.p/'class/net/enp0/device').mkdir();self.assertEqual(m.network_counters(self.p),{'enp0':(123,45)})
    def test_rates(self):
        a={'e':(10,20),'w':(100,300)};b={'e':(30,60),'w':(180,460)}
        self.assertEqual(m.network_rate(a,b,2),(50,100))
        for x,y,t in [(a,b,0),(a,b,10),(b,a,1),(a,{'e':(30,60)},1),({},b,1)]:self.assertIsNone(m.network_rate(x,y,t))
    def test_temperature(self):
        self.put('class/hwmon/hwmon0/name','nvme');self.put('class/hwmon/hwmon0/temp1_input',80000)
        self.assertIsNone(m.cpu_temperature(self.p));self.put('class/hwmon/hwmon1/name','coretemp');self.put('class/hwmon/hwmon1/temp1_input',46000);self.put('class/hwmon/hwmon1/temp1_label','Package id 0');self.put('class/hwmon/hwmon1/temp2_input',60000);self.put('class/hwmon/hwmon1/temp2_label','Core 0')
        self.assertEqual(m.cpu_temperature(self.p),(46,'Package id 0'))
    def test_power(self):
        self.assertEqual(m.power(self.p),([], 'Netzteilstatus N/A'))
        for name,kind,cap in [('BAT0','Battery',85),('BAT1','Battery',30),('Mouse','Battery',70)]:
            self.put(f'class/power_supply/{name}/type',kind);self.put(f'class/power_supply/{name}/capacity',cap);self.put(f'class/power_supply/{name}/status','Discharging')
        self.put('class/power_supply/Mouse/scope','Device');self.put('class/power_supply/AC/type','Mains');self.put('class/power_supply/AC/online',0)
        self.assertEqual(m.power(self.p),(['BAT0 85% · Discharging','BAT1 30% · Discharging'],'Netzteil getrennt'))
        self.put('class/power_supply/AC/online',1);self.assertEqual(m.power(self.p)[1],'Netzteil verbunden')
    def test_history(self):
        d=namedtuple('Disk','total used free')(100,25,75);s=m.Sampler(self.p,self.p,clock=iter(range(65)).__next__,disk=lambda _:d)
        for i in range(65):
            self.put('stat',f'cpu {i*20} 0 0 {i*80} 0 0 0 0');self.put('meminfo','MemTotal: 1000 kB\nMemAvailable: 250 kB');v=s.sample()
            if i==0:self.assertIsNone(v['cpu'])
        self.assertEqual(v['cpu'],20);self.assertEqual(v['ram'],75);self.assertEqual(v['disk'],(25,100));self.assertEqual(len(s.hist['cpu']),60)
    def test_gaps_and_units(self):
        p=m.segments([20,None,50,100],59,100,100);self.assertEqual(p,[[(56,80)],[(58,50),(59,0)]])
        self.assertEqual(m.segments([],59,100,100),[]);self.assertEqual(m.uptime('90060.2 0'),'1d 01:01');self.assertEqual(m.rate(1024),'1.0 KiB/s')
    def test_missing_data(self):
        def fail(_):raise OSError('disk')
        s=m.Sampler(self.p,self.p,disk=fail);v=s.sample()
        for k in ('cpu','ram','disk','network','temperature','uptime'):self.assertIsNone(v[k])
    def test_integration(self):
        cfg=json.loads((ROOT/'themes/swirldesk-sandline/waybar/config').read_text())
        for k in ('cpu','memory','disk'):
            self.assertTrue(cfg[k]['on-click'].endswith('/bin/swirl-system'));self.assertIn('btop',cfg[k]['on-click-right'])
        self.assertIn('ROOT/\'bin/swirl-system\'',(ROOT/'scripts/sandline-control.py').read_text())
        self.assertIn('match:title = ^(SANDLINE SYSTEM)$',(ROOT/'themes/swirldesk-sandline/hypr/appearance.conf').read_text());self.assertNotIn('swirl-system',(ROOT/'hypr/conf/autostart.conf').read_text())
        self.assertTrue(os.access(ROOT/'bin/swirl-system',os.X_OK))
    def test_live_snapshot(self):
        r=subprocess.run([os.sys.executable,str(ROOT/'scripts/sandline-system.py'),'--snapshot'],capture_output=True,text=True,timeout=5,check=True);d=json.loads(r.stdout);self.assertIn('network',d);self.assertIn('cpu',d)
if __name__=='__main__':unittest.main()
