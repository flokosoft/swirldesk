#!/usr/bin/env python3
"""Mock Fastfetch CLI; use PTY to check the real interactive-shell guard."""
import os, pty, subprocess, tempfile, unittest, struct, termios, fcntl
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class PNG(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.h=Path(self.tmp.name); self.root=self.h/'.config/swirldesk'; self.d=self.root/'themes/swirldesk-sandline/fastfetch'; self.d.mkdir(parents=True)
        (self.root/'state').mkdir(); (self.root/'state/current_theme_name').write_text('swirldesk-sandline\n'); (self.d/'desert.png').touch()
        b=self.h/'bin'; b.mkdir(); stub=b/'fastfetch'; stub.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n'); stub.chmod(0o755)
        tput=b/'tput'; tput.write_text('#!/bin/sh\nprintf "%s\\n" "$TEST_COLS"\n'); tput.chmod(0o755)
        self.env={**os.environ,'HOME':str(self.h),'PATH':str(b)+':/usr/bin:/bin','TERM':'xterm-kitty','KITTY_WINDOW_ID':'1','TEST_COLS':'110','TMUX':'','STY':'','SSH_CONNECTION':'','SWIRLDESK_FETCH_TEXT':'0'}
    def invoke(self,*args,tty=True,**changes):
        env={**self.env,**changes}; cmd=['bash',str(ROOT/'bin/swirlfetch'),*args]
        if not tty:return subprocess.check_output(cmd,env=env,text=True).splitlines()
        m,s=pty.openpty()
        try:
            p=subprocess.Popen(cmd,stdin=s,stdout=s,stderr=s,env=env); os.close(s); s=None
            data=b''
            while True:
                try: chunk=os.read(m,4096)
                except OSError: break
                if not chunk:break
                data+=chunk
            self.assertEqual(p.wait(timeout=5),0); return data.decode().splitlines()
        finally:
            os.close(m)
            if s is not None:os.close(s)
    def test_wide(self):
        out=self.invoke(); self.assertIn('kitty-direct',out); self.assertIn(str(self.d/'desert.png'),out); self.assertEqual(out[-4:],['--logo-width','34','--logo-height','17'])
    def test_medium(self):self.assertEqual(self.invoke(TEST_COLS='80')[-4:],['--logo-width','24','--logo-height','12'])
    def test_fallbacks(self):
        for kw in ({'TEST_COLS':'50'},{'TERM':'xterm'},{'TMUX':'1'},{'SSH_CONNECTION':'1'},{'SWIRLDESK_FETCH_TEXT':'1'},{'KITTY_WINDOW_ID':''},{'tty':False}):
            with self.subTest(kw=kw):self.assertNotIn('kitty-direct',self.invoke(**kw))
    def test_explicit(self):self.assertEqual(self.invoke('--pipe'),['--config',str(self.d/'config.jsonc'),'--pipe'])
    def test_missing_image(self):
        (self.d/'desert.png').unlink();self.assertNotIn('kitty-direct',self.invoke())
    def test_other_theme(self):
        (self.root/'state/current_theme_name').write_text('swirldesk-field'); self.assertEqual(self.invoke(),['--config',str(self.root/'fastfetch/config.jsonc')])
    def test_png(self):
        data=(ROOT/'themes/swirldesk-sandline/fastfetch/desert.png').read_bytes();self.assertEqual(data[:8],b'\x89PNG\r\n\x1a\n');self.assertEqual(struct.unpack('>II',data[16:24]),(744,755));self.assertEqual(data[25],6)
if __name__=='__main__':unittest.main()
