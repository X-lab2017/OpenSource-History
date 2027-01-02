"""Preserve SVG clipping regions (librsvg and Cairo)."""
import ctypes as c
from ctypes.util import find_library
from tempfile import TemporaryDirectory
from pathlib import Path
ptr=c.c_void_p
def fn(lib,name,args,res):
 f=getattr(lib,name);f.argtypes=args;f.restype=res;return f
r=c.CDLL(find_library('rsvg-2'))
a=c.CDLL(find_library('cairo'))
g=c.CDLL(find_library('gobject-2.0'))
parse=fn(r,'rsvg_handle_new_from_data',[c.c_char_p,c.c_size_t,ptr],ptr)
paint=fn(r,'rsvg_handle_render_cairo',[ptr,ptr],c.c_int)
pdf=fn(a,'cairo_pdf_surface_create',[c.c_char_p,c.c_double,c.c_double],ptr)
init=fn(a,'cairo_create',[ptr],ptr)
done=fn(a,'cairo_destroy',[ptr],None)
finish=fn(a,'cairo_surface_finish',[ptr],None)
destroy=fn(a,'cairo_surface_destroy',[ptr],None)
drop=fn(g,'g_object_unref',[ptr],None)
def render(data):
 with TemporaryDirectory() as tmp:
  path=Path(tmp)/'page.pdf';handle=parse(data,len(data),None);assert handle
  surface=pdf(bytes(path),558,802.5);ctx=init(surface)
  assert paint(handle,ctx)
  done(ctx);finish(surface);destroy(surface);drop(handle)
  return path.read_bytes()
