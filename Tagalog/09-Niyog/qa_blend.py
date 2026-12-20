import bpy as b,os,json,hashlib,numpy as np
def load(path):
 b.ops.wm.open_mainfile(filepath=os.path.abspath(path),use_scripts=False)
 s=b.context.scene;w=b.data.collections['Ben Wardrobe v07'];assert len(w.objects)==113
 g=w.objects['Ben v07 | Garment']
 print(g.name,len(g.data.vertices),[m.type for m in g.modifiers],[q.name for q in g.vertex_groups])
 h=hashlib.sha256()
 for o in sorted(w.objects,key=lambda o:o.name):
  if o.type!='MESH':continue
  for arr,n,k,ty in [(o.data.vertices,3,'co','f'),(o.data.loops,1,'vertex_index','i')]:
   a=np.empty(n*len(arr),ty);arr.foreach_get(k,a);h.update(a.tobytes())
  for m in o.data.materials:
   for node in m.node_tree.nodes:
    for plug in node.inputs:
     if hasattr(plug,'default_value'):
      val=plug.default_value
      h.update(str(tuple(val) if hasattr(val,'__len__') else val).encode())
 weights=np.array([(v.index,u.group,u.weight) for v in g.data.vertices for u in v.groups])
 h.update(weights.tobytes())
 mods=[(m.type,m.vertex_group,getattr(m,'strength',None),getattr(m,'factor',None),getattr(m,'iterations',None)) for m in g.modifiers]
 return s,g,h.hexdigest(),mods
old=load('wardrobe/Ben-Wardrobe-v07.blend')[2:]
s,g,sha,mods=load(os.getenv('CHECK_FILE','Niyog-Ben-v07.blend'));assert (sha,mods)==old
print('Geometry, shader inputs, weights and modifier check',sha)
ref=json.load(open('reference/camera-keys-v07.json'));cam=s.camera
for owner,name in [(cam,'objects'),(cam.data,'optics')]:
 ad=owner.animation_data;bag=next(q for q in ad.action.layers[0].strips[0].channelbags if q.slot_handle==ad.action_slot.handle)
 for ch in ref[name]:
  f=next(v for v in bag.fcurves if v.data_path==ch['path'] and v.array_index==ch['index'])
  assert len(f.keyframe_points)==len(ch['keys'])
  for k,z in zip(f.keyframe_points,ch['keys']):
   assert [*k.co,k.interpolation,k.easing,*k.handle_left,*k.handle_right]==[z['frame'],z['value'],z['interpolation'],z['easing'],*z['left'],*z['right']]
print('Original camera curves match')
for fr in [1,20,38,108,180,202,365,552,845,1608,2050,2693,2711]:
 s.frame_set(fr)
 active=[o for o in s.objects if o.name.startswith('V2 ') and '_5' in o.name and not o.hide_render]
 assert len(active)==int(not g.hide_render),(fr,len(active),g.hide_render)
 if active:assert (active[0].matrix_world.translation-g.parent.parent.parent.matrix_world.translation).length<1e-5
 print(fr,len(active))
if os.getenv('STILL'):
 s.render.resolution_percentage=33;s.cycles.samples=3;s.cycles.use_denoising=True
 for frame in [365,567]:
  s.frame_set(frame);s.render.filepath=os.path.abspath(f'review/Blender-{frame}.png');b.ops.render.render(write_still=True)
if 'Nature v07' in b.data.collections:
 nature=b.data.collections['Nature v07']
 assert len(nature.all_objects)==11
 palm=next(o for o in nature.all_objects if o.name.startswith("Coconut palm"))
 assert not any(m.show_render for m in palm.modifiers if m.type=='SUBSURF')
 assert s.sequence_editor.strips[0].sound.packed_file
 print('11 nature assets, subdivision off, packed voice')
