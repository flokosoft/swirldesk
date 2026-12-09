import os,subprocess,tempfile,sys
from pathlib import Path
base=Path(sys.argv[1]).resolve();new=Path(__file__).resolve().parents[1]
assert (base/'VERSION').read_text().strip()=='1.4.0-test.2'
with tempfile.TemporaryDirectory() as h:
 home=Path(h);env={**os.environ,'HOME':h,'PYTHONDONTWRITEBYTECODE':'1'}
 def run(r,*args):
  p=subprocess.run(['python3',str(r/'master/install.py'),*args,'--no-packages'],env=env,capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr;return p.stdout
 run(base,'--fresh');t=home/'.config/swirldesk';b=t/'hypr/conf/keybinds.conf';s=b.read_bytes().replace(b'$browser = firefox\n',b'$browser = /usr/local/bin/ssc-firefox\n');b.write_bytes(s)
 for i in range(2):
  assert 'SSC Firefox wrapper retained' in run(new,'--upgrade','--dry-run');run(new,'--upgrade');assert b.read_bytes()==s
  for n in ('FIELD','MATRIX','DEBIAN','GRAPHITE','SANDLINE'):assert (home/'.local/share/icons'/('SwirlDesk-'+n)/'index.theme').is_file()
 assert (t/'themes/swirldesk-sandline/hyprlock/hyprlock.conf').read_bytes()==(base/'themes/swirldesk-sandline/hyprlock/hyprlock.conf').read_bytes()
 print('PASS exact TEST 2 upgrade and repeat, SSC and five icon links, lockscreen preserved')
