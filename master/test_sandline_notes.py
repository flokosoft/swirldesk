#!/usr/bin/env python3
import importlib.util, json, os, sqlite3, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('notes',ROOT/'scripts/sandline-notes.py');n=importlib.util.module_from_spec(spec);spec.loader.exec_module(n)
class NotesTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.path=Path(self.tmp.name)/'data/notes.sqlite3';self.s=n.Store(self.path);self.addCleanup(lambda:self.s.close())
    def test_create_save_reload_unicode(self):
        i=self.s.create('note');self.s.save(i,'Düne 🏜️','**Text**\nZweite Zeile','Ideen',True,False);other=n.Store(self.path)
        try:self.assertEqual(other.get(i)['body'],'**Text**\nZweite Zeile');self.assertEqual(other.get(i)['title'],'Düne 🏜️');self.assertEqual(other.get(i)['pinned'],1)
        finally:other.close()
    def test_tasks_filter_category(self):
        a=self.s.create('task');b=self.s.create('task');self.s.save(a,'A','','Arbeit',False,True);self.s.save(b,'B','','Privat',False,False);self.assertEqual([x['id'] for x in self.s.list('task',hide_done=True)],[b]);self.assertEqual([x['id'] for x in self.s.list('task','ARBEIT')],[a]);self.assertEqual(len(self.s.list('note')),0)
    def test_pin_order(self):
        a=self.s.create('note');b=self.s.create('note');self.s.save(a,'A','','',True,False);self.s.save(b,'B','','',False,False);self.assertEqual([x['id'] for x in self.s.list()],[a,b])
    def test_search_literal(self):
        a=self.s.create('note');self.s.save(a,"' OR 1=1 --",'Straße %_','',False,True);self.assertEqual(self.s.list(query='STRASSE')[0]['id'],a);self.assertEqual(self.s.list(query='%_')[0]['id'],a);self.assertEqual(self.s.get(a)['done'],0);self.assertEqual(self.s.list(query='missing'),[])
    def test_delete(self):
        a=self.s.create('note');self.s.delete(a);self.assertIsNone(self.s.get(a));self.assertRaises(ValueError,self.s.save,a,'','','',False,False)
    def test_markdown_and_no_overwrite(self):
        a=self.s.create('task');self.s.save(a,'Test','Details','Work',False,True);p=self.path.parent/'notes.md';n.export(p,self.s.list());self.assertIn('- [x] Test',p.read_text());self.assertIn('Kategorie: Work',p.read_text());self.assertRaises(FileExistsError,n.export,p,[]);self.assertIn('Details',p.read_text());self.assertEqual(p.stat().st_mode&0o777,0o600)
    def test_permissions(self):
        self.assertEqual(self.path.stat().st_mode&0o777,0o600);self.assertEqual(self.path.parent.stat().st_mode&0o777,0o700)
    def test_unknown_version(self):
        self.s.db.execute('PRAGMA user_version=9');self.assertRaises(ValueError,n.Store,self.path)
    def test_foreign_schema(self):
        p=self.path.parent/'other.sqlite';c=sqlite3.connect(p);c.execute('CREATE TABLE private(x)');c.close();self.assertRaises(ValueError,n.Store,p)
    def test_symlink_refused(self):
        p=self.path.parent/'link.sqlite';p.symlink_to(self.path);self.assertRaises(OSError,n.Store,p)
    def test_data_path(self):
        with patch.dict(os.environ,{'XDG_DATA_HOME':'/tmp/example'}):self.assertEqual(n.data_path(),Path('/tmp/example/swirldesk-notes/notes.sqlite3'))
        with patch.dict(os.environ,{'XDG_DATA_HOME':'relative'}):self.assertEqual(n.data_path(),Path.home()/'.local/share/swirldesk-notes/notes.sqlite3')
    def test_integration(self):
        d=json.loads((ROOT/'themes/swirldesk-sandline/waybar/config').read_text());self.assertIn('custom/notes',d['modules-right']);self.assertIn('bin/swirl-notes',d['custom/notes']['on-click']);self.assertIn('SANDLINE NOTES',(ROOT/'themes/swirldesk-sandline/hypr/appearance.conf').read_text());self.assertIn('bin/swirl-notes',(ROOT/'scripts/sandline-control.py').read_text());self.assertTrue(os.access(ROOT/'bin/swirl-notes',os.X_OK))
if __name__=='__main__':unittest.main()
