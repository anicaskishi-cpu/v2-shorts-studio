import os
os.environ["NATIVE"]="1"
exec(open("solid.py").read())
s.frame_end=720
s.world=b.data.worlds.new("Daylight");s.world.color=(.14,.54,.85)
for name,pos,col,en,size in [('Window',(-3,3,4),(1,.8,.47),920,4),('Fill',(2,-4,3),(.8,.86,1),270,5)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.name=name;o.data.energy=en;o.data.color=col;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(V((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES';s.cycles.samples=12
def curves(obj,props,frames):
 obj.animation_data_create();a=b.data.actions.new(obj.name);obj.animation_data.action=a
 slot=a.slots.new(id_type=obj.id_type,name=obj.name);obj.animation_data.action_slot=slot
 bag=a.layers.new('Take').strips.new(type='KEYFRAME').channelbag(slot,ensure=True)
 for path,values in props.items():
  for c,col in enumerate(np.array(values).T):
   line=bag.fcurves.new(path,index=c);line.keyframe_points.add(len(col))
   line.keyframe_points.foreach_set("co",np.column_stack((frames,col)).astype('f').ravel())
   line.update()
def animate(obj,matrices,frames):
 vs=[];qs=[];ds=[];obj.rotation_mode="QUATERNION"
 for mat in matrices:
  v,q,d=mat.decompose()
  if qs and q.dot(qs[-1])<0:q.negate()
  vs.append(v);qs.append(q);ds.append(d)
 curves(obj,{'location':vs,'rotation_quaternion':qs,'scale':ds},frames)
poses,focus=zip(*(view(i/60) for i in range(720)))
animate(cameraob,poses,np.arange(1,721))
for i in range(0,720,4):
 cam.dof.focus_distance=focus[i];cam.dof.keyframe_insert(data_path="focus_distance",frame=i+1)
frames=[];records=[];atlas=[]
for i in range(720):
 t=i/60
 if i%2 and i!=719 and not 34<i<102 and not 4180<i<4250:
  parts=[];person(0,t);person(1,t);atlas.append(tuple(sprites));continue
 matrices=scene(t);atlas.append(tuple(sprites))
 frames.append(i+1);records.append(matrices)
for (obj,me,c,k),track in zip(meshes[static:],zip(*records)):
 if all(track[0]==q for q in track):continue
 animate(obj,track,frames)
for j in [0,1]:
 obj=next(o for o,me,c,k in meshes if k==10+j)
 pics=list(dict.fromkeys(pair[j] for pair in atlas));rows=ceil(len(pics)/5)
 sheet=Image.new('RGBA',(2400,rows*854))
 for n,f in enumerate(pics):
  im=Image.open(f).convert('RGBA')
  if not j:im=Image.alpha_composite(garment,im)
  im.paste((0,0,0,0),(0,922,720,1280));sheet.paste(im.resize((480,854),Image.Resampling.LANCZOS),(n%5*480,n//5*854))
 path='/dev/shm/v5sprites%d.png'%j;sheet.save(path)
 m=b.data.materials.new('Bean enamel');m.use_nodes=True
 for obj,me,c,k in meshes:
  if k not in (10+j,12+j):continue
  face=k<12
  while len(me.uv_layers):me.uv_layers.remove(me.uv_layers[0])
  uv=me.uv_layers.new()
  coatcolor=me.color_attributes.new(name='Base',type='FLOAT_COLOR',domain='POINT')
  mask=me.color_attributes.new(name="Front",type='FLOAT_COLOR',domain='POINT')
  for i,v in enumerate(me.vertices):
   x,y,z=v.co
   a=e(-y,.46,.71)*(1-e(hypot(.9*x,z),.63,.73)) if face else e(-y,.28,.7)*(1-e(abs(x),.84,.96))
   if face and j:a*=1-e(z,.32,.4)
   coatcolor.data[i].color=(1,.86,.76,1) if face else ((1,.74,.46,1) if not j else ((.72,.064,.012,1) if z>.41 else (.019,.097,.157,1)))
   mask.data[i].color=(a,a,a,1.)
  for i,loop in enumerate(me.loops):
   x,y,z=me.vertices[loop.vertex_index].co
   px,py=(360+166*x,322-164*z) if face else (360+107*x,687-212*z)
   uv.data[i].uv=(px/3600,(1-py/1280)/rows)
  me.materials.clear();me.materials.append(m)
 nodes=m.node_tree.nodes;link=m.node_tree.links.new
 tex=nodes.new('ShaderNodeTexImage');tex.image=b.data.images.load(path);tex.image.pack()
 offset=nodes.new('ShaderNodeVectorMath');offset.operation='ADD';link(nodes.new('ShaderNodeTexCoord').outputs['UV'],offset.inputs[0]);link(offset.outputs[0],tex.inputs[0])
 bs=nodes.get('Principled BSDF')
 mask=nodes.new('ShaderNodeVertexColor');mask.layer_name='Front'
 mix=nodes.new('ShaderNodeMixRGB');mix.inputs[1].default_value=(1,.86,.76,1)
 shirt=nodes.new('ShaderNodeVertexColor');shirt.layer_name='Base';link( shirt.outputs[0],mix.inputs[1])
 link(mask.outputs[0],mix.inputs[0]);link(tex.outputs[0],mix.inputs[2]);link(mix.outputs[0],bs.inputs[0])
 bs.inputs['Roughness'].default_value=.48
 last=-1
 for i,pair in enumerate(atlas):
  n=pics.index(pair[j])
  if last==n:continue
  if last!=-1:offset.inputs[1].keyframe_insert(data_path='default_value',frame=i)
  offset.inputs[1].default_value=(n%5/5,1-(n//5+1)/rows,0);offset.inputs[1].keyframe_insert(data_path='default_value',frame=i+1);last=n
subprocess.check_call(['ffmpeg','-loglevel','error','-y','-i','Take.wav','-t','12','-af','afade=t=out:st=11.86:d=0.14','/dev/shm/v5.wav'])
seq=s.sequence_editor_create();clip=seq.strips.new_sound('Take','/dev/shm/v5.wav',1,1);s.render.use_sequencer=False
for fr,title in [(1,'Hiwa'),(99,'Salo'),(193,'Jose'),(468,'Dulas')]:s.timeline_markers.new(title,frame=fr)
b.context.preferences.filepaths.save_version=0
s.frame_set(1);b.ops.file.pack_all();b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Pinya-V5-Test.blend'),compress=True)
