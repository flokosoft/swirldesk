#!/usr/bin/env python3
"""Exercise the actual view handlers without PyGObject; optional real GTK signal test."""
import ast, ctypes, os, unittest
from pathlib import Path
from types import SimpleNamespace
ROOT=Path(__file__).resolve().parents[1]
source=(ROOT/'scripts/sandline-notes.py').read_text()
notes=next(n for n in ast.walk(ast.parse(source)) if isinstance(n,ast.ClassDef) and n.name=='Notes')
ns={}
exec(compile(ast.Module(body=[n for n in notes.body if isinstance(n,ast.FunctionDef) and n.name in ('change_kind','update_view_buttons')],type_ignores=[]),'<view-handlers>','exec'),ns)
class FakeButton:
    def __init__(self):self.classes=set()
    def get_style_context(self):return self
    def add_class(self,c):self.classes.add(c)
    def remove_class(self,c):self.classes.discard(c)
class View:
    change_kind=ns['change_kind'];update_view_buttons=ns['update_view_buttons']
    def __init__(self):
        self.notes=FakeButton();self.tasks=FakeButton();self.kind='note';self.ok=True;self.events=[];self.update_view_buttons()
    def flush(self):self.events.append(('flush',self.kind));return self.ok
    def refresh(self):self.events.append(('refresh',self.kind))
class Views(unittest.TestCase):
    def test_roundtrip(self):
        v=View();v.change_kind('task');self.assertEqual(v.kind,'task');self.assertEqual(v.tasks.classes,{'view-active'});self.assertEqual(v.notes.classes,set());v.change_kind('note');self.assertEqual(v.kind,'note');self.assertEqual(v.notes.classes,{'view-active'});self.assertEqual(v.events,[('flush','note'),('refresh','task'),('flush','task'),('refresh','note')])
    def test_failed_flush_keeps_view(self):
        v=View();v.ok=False;v.change_kind('task');self.assertEqual(v.kind,'note');self.assertEqual(v.notes.classes,{'view-active'});self.assertEqual(v.tasks.classes,set());self.assertEqual(v.events,[('flush','note')])
    def test_same_or_invalid_noop(self):
        v=View();v.change_kind('note');v.change_kind('other');self.assertEqual(v.events,[])
    def test_actual_button_wiring(self):
        self.assertIn("self.notes=Gtk.Button(label='Notizen');self.tasks=Gtk.Button(label='Aufgaben')",source);self.assertIn("b.connect('clicked',lambda _,k=k:self.change_kind(k))",source);self.assertNotIn('self.notes.set_active',source);self.assertNotIn('self.tasks.set_active',source)
    @unittest.skipUnless(os.environ.get('DISPLAY'),'Requires X display (xvfb-run)')
    def test_native_gtk_signals(self):
        k=ctypes.CDLL('libgtk-3.so.0');g=ctypes.CDLL('libgobject-2.0.so.0');P=ctypes.c_void_p
        k.gtk_init.argtypes=[P,P];k.gtk_init(None,None)
        for name in ('gtk_button_new','gtk_toggle_button_new'):getattr(k,name).restype=P
        k.gtk_widget_get_style_context.argtypes=[P];k.gtk_widget_get_style_context.restype=P
        k.gtk_button_clicked.argtypes=[P];k.gtk_toggle_button_set_active.argtypes=[P,ctypes.c_int]
        for name in ('gtk_style_context_add_class','gtk_style_context_remove_class','gtk_style_context_has_class'):getattr(k,name).argtypes=[P,ctypes.c_char_p]
        k.gtk_style_context_has_class.restype=ctypes.c_int
        CB=ctypes.CFUNCTYPE(None,P,P);g.g_signal_connect_data.argtypes=[P,ctypes.c_char_p,CB,P,P,ctypes.c_int];g.g_signal_connect_data.restype=ctypes.c_ulong
        old=k.gtk_toggle_button_new();calls=[];cb=CB(lambda *_:calls.append('clicked'));g.g_signal_connect_data(old,b'clicked',cb,None,None,0);k.gtk_toggle_button_set_active(old,1);self.assertEqual(calls,['clicked'])
        class Button:
            def __init__(self):self.ptr=k.gtk_button_new();self.ctx=k.gtk_widget_get_style_context(self.ptr)
            def get_style_context(self):return self
            def add_class(self,c):k.gtk_style_context_add_class(self.ctx,c.encode())
            def remove_class(self,c):k.gtk_style_context_remove_class(self.ctx,c.encode())
            def active(self):return bool(k.gtk_style_context_has_class(self.ctx,b'view-active'))
        v=View();v.notes=Button();v.tasks=Button();v.update_view_buttons();callbacks=[]
        for button,kind in ((v.notes,'note'),(v.tasks,'task')):
            f=CB(lambda *_,kind=kind:v.change_kind(kind));callbacks.append(f);g.g_signal_connect_data(button.ptr,b'clicked',f,None,None,0)
        k.gtk_button_clicked(v.tasks.ptr);self.assertEqual(v.kind,'task');self.assertTrue(v.tasks.active());self.assertFalse(v.notes.active());self.assertEqual(len(v.events),2)
        k.gtk_button_clicked(v.notes.ptr);self.assertEqual(v.kind,'note');self.assertTrue(v.notes.active());self.assertEqual(len(v.events),4)
        v.ok=False;k.gtk_button_clicked(v.tasks.ptr);self.assertEqual(v.kind,'note');self.assertTrue(v.notes.active());self.assertFalse(v.tasks.active());self.assertEqual(len(v.events),5)
if __name__=='__main__':unittest.main()
