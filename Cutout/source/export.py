"""Export each actor with a single stepped facial animation for glTF clients."""
import bpy as b
from pathlib import Path
root=Path(__file__).resolve().parents[1]
b.ops.wm.open_mainfile(filepath=str(root/'assets'/'Cast.blend'))
s=b.context.scene
# Set explicit two-sided PBR materials to preserve the face decals.
for m in b.data.materials:
 color=list(m.diffuse_color)
 m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=color
 bs.inputs['Roughness'].default_value=.84
 m.use_backface_culling=False
for actor in ['Kit','Pip']:
 b.ops.object.select_all(action='DESELECT')
 top=s.objects[actor];top.location=(0,0,0)
 for ob in [top,*top.children_recursive]:
  ob.select_set(True)
 b.context.view_layer.objects.active=top
 s.frame_set(1)
 b.ops.export_scene.gltf(filepath=str(root/'assets'/(actor+'.glb')),export_format='GLB',use_selection=True,export_animations=False,export_animation_mode='SCENE',export_force_sampling=True,export_frame_range=True,export_apply=True,export_yup=True,export_extras=True)
 # Add one shared time axis with one STEP sampler for each face control.
 import json,struct
 file=root/'assets'/(actor+'.glb')
 raw=file.read_bytes();length=struct.unpack_from('<I',raw,12)[0]
 doc=json.loads(raw[20:20+length]);data=bytearray(raw[28+length:])
 def floats(values,n):
  packed=struct.pack('<%df'%len(values),*values)
  doc['bufferViews'].append(dict(buffer=0,byteLength=len(packed),byteOffset=len(data)))
  data.extend(packed)
  item=dict(bufferView=len(doc['bufferViews'])-1,componentType=5126,count=len(values)//n,type='VEC3' if n==3 else 'SCALAR')
  if n==1:item.update(min=[min(values)],max=[max(values)])
  doc['accessors'].append(item)
  return len(doc['accessors'])-1
 names=[q.name for q in sorted(s.timeline_markers,key=lambda q:q.frame)]
 clip=dict(name='Faces',samplers=[],channels=[])
 times=floats([i*.5 for i in range(19)],1)
 for idx,node in enumerate(doc['nodes']):
  name=node.get('name','')
  if not name.startswith('Face / '):continue
  q=name.split(' / ')[1].split('.')[0]
  values=floats([float(i==q) for i in names+[names[0]] for _ in range(3)],3)
  clip['channels'].append(dict(sampler=len(clip['samplers']),target=dict(node=idx,path='scale')))
  clip['samplers'].append(dict(input=times,output=values,interpolation='STEP'))
 assert len(clip['channels'])==18
 doc['animations']=[clip];doc['buffers'][0]['byteLength']=len(data)
 info=json.dumps(doc,separators=(',',':')).encode()
 info+=b' '*(-len(info)%4)
 file.write_bytes(struct.pack('<4sIII4s',b'glTF',2,28+len(info)+len(data),len(info),b'JSON')+info+struct.pack('<I4s',len(data),b'BIN\0')+data)
