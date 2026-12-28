#!/usr/bin/env python3
"""Model root filesystem and sudo with isolated temp paths. No system writes."""
from pathlib import Path
import os, shutil, subprocess, sys, tempfile
src=Path(__file__).resolve().parents[1]
assert os.getuid()!=0,'Run test unprivileged'
with tempfile.TemporaryDirectory(prefix='greet-hf-') as name:
    h=Path(name);root=h/'.config/swirldesk';root.mkdir(parents=True)
    for folder in ('greetd','scripts'):
        shutil.copytree(src/folder,root/folder)
    (root/'state').mkdir(exist_ok=True);(root/'state/current_theme_name').write_text('swirldesk-flightdeck\n')
    etc=h/'etc-greetd';etc.mkdir();state=h/'login-pref';state.mkdir()
    wrapper=etc/'swirldesk-field-greet';previous=root/'greetd/swirldesk-themed-greet-v3'
    shutil.copy2(previous,wrapper);shutil.copy2(root/'greetd/swirldesk-field-greet',etc/'swirldesk-field-greet.pre-themed')
    (etc/'config.toml').write_text('[default_session]\ncommand="'+str(wrapper)+'"\nuser="_greetd"\n')
    session=h/'session';session.write_text('#!/bin/sh\n');session.chmod(0o755)
    pref=state/'theme';pref.write_text('auto:tseries\n');pref.chmod(0o644)
    helper=root/'scripts/greet-theme-install.sh'
    orig=helper.read_text()
    helper.write_text(orig.replace('/etc/greetd',str(etc)).replace('/var/lib/swirldesk-greet',str(state)).replace('/usr/local/bin/swirldesk-session',str(session)))
    writer=root/'scripts/greet-theme.py';writer.write_text(writer.read_text().replace('/var/lib/swirldesk-greet/theme',str(pref)))
    # Stub only privilege and external availability; actual check, cmp, install, mv and writer run.
    bin=h/'bin';bin.mkdir()
    shims={
        'sudo':'''#!/usr/bin/env python3
import os,sys
a=sys.argv[1:]
if a[:2]==['-u','_greetd']: a=a[2:]
if a[:3]==['stat','-c','%u']: print(0);sys.exit()
if a[0]=='install':
    for k in ('-o','-g'):
        if k in a: i=a.index(k);del a[i:i+2]
os.execvp(a[0],a)
''',
        'tuigreet':'#!/bin/sh\nexit 0\n',
        'setvtrgb':'#!/bin/sh\nexit 0\n',
        'getent':'#!/bin/sh\n[ "$*" = "passwd _greetd" ]\n',
    }
    for n,body in shims.items():
        p=bin/n;p.write_text(body);p.chmod(0o755)
    env={**os.environ,'HOME':str(h),'PATH':str(bin)+':'+os.environ['PATH']}
    def call(action,ok=True):
        r=subprocess.run(['bash',str(helper),action],env=env,capture_output=True,text=True,timeout=30)
        assert (r.returncode==0)==ok,(r.stdout,r.stderr)
        return r.stdout+r.stderr
    cfg=(etc/'config.toml').read_bytes()
    assert 'Known previous six-theme greeter' in call('check')
    assert 'Installed.' in call('install')
    assert wrapper.read_bytes()==(root/'greetd/swirldesk-themed-greet').read_bytes()
    assert (etc/'swirldesk-field-greet.pre-flightdeck').read_bytes()==previous.read_bytes()
    assert (etc/'swirldesk-flightdeck-vt-palette').read_bytes()==(root/'greetd/flightdeck-vt-palette').read_bytes()
    assert pref.read_text()=='auto:flightdeck\n'
    assert (etc/'config.toml').read_bytes()==cfg
    pref.write_text('fixed:tseries\n');call('install');assert pref.read_text()=='fixed:tseries\n'
    assert 'restored' in call('rollback-flightdeck')
    assert wrapper.read_bytes()==previous.read_bytes()
    call('install');call('rollback-flightdeck')
    wrapper.write_bytes(b'unknown local greeter')
    assert 'Unknown installed greeter' in call('install',False)
    assert wrapper.read_bytes()==b'unknown local greeter'
    shutil.copy2(previous,wrapper)
    (etc/'swirldesk-flightdeck-vt-palette').write_bytes(b'unknown local palette')
    assert 'Unknown existing palette' in call('install',False)
    assert wrapper.read_bytes()==previous.read_bytes()
    assert (etc/'config.toml').read_bytes()==cfg
    print('PASS mock system migration / exact pre-FLIGHTDECK backup / auto sync / fixed preserved / repeat / rollback / unknown wrapper and palette refusal / unchanged configuration')
