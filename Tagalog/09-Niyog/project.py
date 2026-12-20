# Convert stage instances to editable Blender transforms and texture cards.
import collections
data=[dict(path=f.data_path,index=f.array_index,keys=[dict(frame=k.co.x,value=k.co.y,left=list(k.handle_left),right=list(k.handle_right),interpolation=k.interpolation) for k in f.keyframe_points]) for f in fc]
json.dump(dict(lens=45,fps=30,shots=markers,channels=data),open('camera-keys.json','w'))
with open('CAMERA.md','w') as doc:
 print('# Niyog • 45 mm AUTO, 9:16, 30 fps\n\nSupplied v07 curves with fixed set alignment per shot. Focus and aperture keys are for Blender. The fast renderer stays sharp.\n\n|Shot|Frames|Dialogue cue|\n|---|---|---|',file=doc)
 for j,(f0,f1,title) in enumerate(markers):print(f'|{j+1}|{f0}–{f1}|{title}|',file=doc)
banks={}
def bank(name):
 if name not in banks:
  q=b.data.collections.new(name);s.collection.children.link(q);banks[name]=q
 return banks[name]
for ob in list(s.objects):
 if ob!=cam and ob.name not in ward.objects:b.data.objects.remove(ob,do_unlink=True)
align=b.data.objects.new("Set offsets | original camera curves",None);bank("CAMERA").objects.link(align)
cam.parent=align
for st,(ofs,mat,factor) in zip(starts,parents):
 align.location=ofs;align.rotation_euler=mat.to_euler();align.scale=(factor,)*3
 for prop in ("location","rotation_euler","scale"):align.keyframe_insert(prop,frame=st)
for cr in curves(align):
 for k in cr.keyframe_points:k.interpolation="CONSTANT"
torso=b.data.objects.new("Mang Tino | Torso",None);bank("CAST").objects.link(torso)
torso.empty_display_size=.08
mount=b.data.objects.new("Ben | Wardrobe fit",None);bank("CAST").objects.link(mount)
mount.parent=torso;mount.matrix_basis=fit;mount.empty_display_size=.06
root.parent=mount;root.matrix_basis=I;root.matrix_parent_inverse=I
def costume(m):
 global clothed
 clothed=True
 torso.location=m.translation;torso.rotation_euler=m.to_euler()
 for prop in ('location','rotation_euler'):torso.keyframe_insert(prop,frame=frame+1)

s.animation_data_clear()
if s.sequence_editor:s.sequence_editor_clear()
s.render.engine='CYCLES';s.cycles.samples=16;s.render.film_transparent=False
s.world=b.data.worlds.new('Daylight');s.world.color=(.24,.49,.78)
s.view_settings.view_transform='Standard'
sun=b.data.lights.new('Warm afternoon','SUN');sun.energy=2.4;sun.angle=.19
light=b.data.objects.new('Sun',sun);bank('LIGHTING').objects.link(light);light.rotation_euler=(.53,-.43,-.49)
seq=s.sequence_editor_create();snd=seq.strips.new_sound('Pochology',os.path.abspath('voice.mp3'),1,1);snd.sound.pack();s.sync_mode='AUDIO_SYNC'
s.render.use_sequencer=False
meshcache={};objs={};previous={};face=''
def mesh(g,imagefile,label):
 key=(g,imagefile)
 if key in meshcache:return meshcache[key]
 A=arrays[g];me=b.data.meshes.new(label)
 if g is ground:A=A[A[:,9]!=6]
 me.from_pydata(A[:,:3].tolist(),[],np.arange(len(A)).reshape(-1,3).tolist())
 me.update()
 mat=b.data.materials.new(label);nt=mat.node_tree;bs=nt.nodes.get('Principled BSDF')
 if imagefile:
  uv=A[:,[0,2]]+.5 if g==packet else A[:,:2]/[1.1025,1.96]+.5
  me.uv_layers.new().data.foreach_set('uv',np.asarray(uv,'f').ravel())
  nd=nt.nodes.new('ShaderNodeTexImage');nd.image=b.data.images.load(os.path.abspath(imagefile),check_existing=True);nd.image.pack()
  nt.links.new(nd.outputs[0],bs.inputs['Base Color']);nt.links.new(nd.outputs[1],bs.inputs['Alpha'])
  nt.links.new(nd.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.36
 else:
  col=me.color_attributes.new(name='Color',type='FLOAT_COLOR',domain='POINT')
  col.data.foreach_set('color',np.column_stack([A[:,6:9],np.ones(len(A))]).astype('f').ravel())
  nd=nt.nodes.new('ShaderNodeVertexColor');nd.layer_name='Color';nt.links.new(nd.outputs[0],bs.inputs[0])
 me.materials.append(mat);meshcache[key]=me;return me
class Stub:
 def use(self,i):pass
def skin(f):
 global face
 face=f+'.png';return Stub()
def shoot():
 global angle
 current(frame);stage()
def pour(a0,a1):pass
def draw(g,m=I):
 img=face if g in (person,ben) else 'Asin.png' if g is packet else ''
 label='V2 '+os.path.basename(img) if g in (person,ben) else 'Pouch' if g is packet else 'Orchard' if g in [ground,palmV,field,fresh,few] else 'Part'
 tag=(g,img);key=(tag,count[tag]);count[tag]+=1;active.add(key)
 if key not in objs:
  ob=b.data.objects.new(label,mesh(g,img,label));objs[key]=ob
  bank('ENVIRONMENT' if label=='Orchard' else 'CAST' if img and g in (person,ben) else 'PROPS' if g is packet else 'RIG AND VISUALS').objects.link(ob)
  ob.rotation_mode='QUATERNION'
  if frame>0:visible(ob,True,1)
 ob=objs[key]
 if key not in last:visible(ob,False,frame+1)
 vals=tuple(v for row in m for v in row)
 if previous.get(key)==vals:return
 previous[key]=vals
 pos,rot,scale=m.decompose();rot.make_compatible(ob.rotation_quaternion)
 ob.location=pos;ob.rotation_quaternion=rot;ob.scale=scale
 for prop in ['location','rotation_quaternion','scale']:ob.keyframe_insert(prop,frame=frame+1)
def visible(o,hide,f):
 for prop in ['hide_render','hide_viewport']:
  setattr(o,prop,hide);o.keyframe_insert(prop,frame=f)
last=set();was=None
for fi in range(2711):
 clothed=False;count=collections.Counter();active=set();render(fi)
 if was!=clothed:
  for item in root.children:visible(item,not clothed,fi+1)
  was=clothed
 for key in last-active:visible(objs[key],True,fi+1)
 last=active
for ob in [*objs.values(),torso,*root.children]:
 if ob.animation_data:
  for curve in curves(ob):
   for k in curve.keyframe_points:
    k.interpolation='CONSTANT' if curve.data_path.startswith('hide') or int(k.co.x) in ends else 'LINEAR'
s.frame_set(1)
s.camera=cam
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Niyog-Ben-v07.blend'),compress=True)
