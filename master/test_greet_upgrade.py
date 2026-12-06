import os,subprocess,sys,tempfile
from pathlib import Path
base=Path(sys.argv[1]).resolve(); new=Path(__file__).resolve().parents[1]
def run(root,home,*args,ok=True):
 p=subprocess.run([sys.executable,str(root/'master/install.py'),*args],env={**os.environ,'HOME':str(home),'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True,timeout=60)
 assert (p.returncode==0)==ok,p.stdout+p.stderr
 return p.stdout+p.stderr
with tempfile.TemporaryDirectory() as d:
 home=Path(d); run(base,home,'--fresh','--no-packages'); installed=home/'.config/swirldesk'; profile=home/'.config/hypr/swirldesk-dock.json';profile.write_text('{"test":true}\n'); orig=profile.read_bytes(); state=installed/'state/current_wallpaper'; state.write_text('/custom.jpg\n');
 assert 'DRY RUN' in run(new,home,'--upgrade','--no-packages','--dry-run');run(new,home,'--upgrade','--no-packages');assert profile.read_bytes()==orig;assert state.read_text()=='/custom.jpg\n';assert (installed/'VERSION').read_text().strip()=='1.2.0';assert (installed/'scripts/greet-theme-install.sh').is_file();run(new,home,'--upgrade','--no-packages');print('PASS: HF1 upgrade, profile/cache preservation, repeated upgrade')
