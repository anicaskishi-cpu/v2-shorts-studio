import json,re,ctypes as C
from pathlib import Path
from PIL import Image
p=Path('../../CastV2/source')
v=C.c_void_p
r=C.CDLL('librsvg-2.so.2');c=C.CDLL('libcairo.so.2')
def call(fn,*a):
 fn.restype=v;return v(fn(*a))
def save(name,body,box):
 svg=('<svg xmlns="http://www.w3.org/2000/svg" width="640" height="640" viewBox="'+box+'">'+(p/'art.js').read_text().split("'")[1]+body+'</svg>').encode()
 h=call(r.rsvg_handle_new_from_data,svg,len(svg),None);surf=call(c.cairo_image_surface_create,0,640,640);ct=call(c.cairo_create,surf)
 r.rsvg_handle_render_cairo(h,ct);c.cairo_surface_write_to_png(surf,(name+'.png').encode());c.cairo_destroy(ct);c.cairo_surface_destroy(surf);r.g_object_unref(h)
for name in ['Luz','Rafi']:
 d=json.loads((p/(name+'.json')).read_text())
 save(name,d['outfit'],'-640 -1100 1280 1280')
 for key,expr in json.loads((p/'expressions.json').read_text()).items():
  save(name+key,d['head']+expr,'-650 -700 1300 1300')
for name in ['Luz','Rafi']:
 d=json.loads((p/(name+'.json')).read_text())
 for key,expr in json.loads((p/'expressions.json').read_text()).items():
  paths=re.findall('<path[^>]*?/>',expr)
  keep=''.join(v for v in paths if not re.search(r'M-?\d+,(?:[7-9]\d|1\d\d) ',v))
  for op in [1,2]:
   lip='<ellipse cx="0" cy="116" rx="%s" ry="%s" fill="#311c28"/><ellipse cx="0" cy="%s" rx="21" ry="7" fill="#b05753"/>'%((53,23,129) if op==1 else (38,45,143))
   save(name+key+str(op),d['head']+keep+lip,'-650 -700 1300 1300')
save('Kid',json.loads((p/'Kiko.json').read_text())['outfit'],'-640 -1100 1280 1280')
