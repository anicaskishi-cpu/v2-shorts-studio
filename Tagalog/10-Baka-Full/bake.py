exec(open("build.py").read().split("import moderngl")[0])
s.world=b.data.worlds.new("Apricot");s.world.color=(.53,.217,.136)
for name,pos,col,en,size in [('Window',(-3,3,4),(1,.44,.13),920,4),('Fill',(2,-4,3),(.8,.86,1),270,5)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.name=name;o.data.energy=en;o.data.color=col;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(V((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES';s.cycles.samples=12
necks=[]
for k0 in (4,12,13,14):
 o=next(o for o,me,c,k in meshes if k==k0)
 basis=o.shape_key_add(name='Basis');key=o.shape_key_add(name='Neck');key.slider_min=-1;necks.append(key)
 for pt in key.data:
  x,y,z=pt.co;ang=e(x,.42,.87)*e(z,.65,.96);pt.co=V((.46,0,1.04))+R(ang)@(pt.co-V((.46,0,1.04)))
strike=o.shape_key_add(name='Hind kick',from_mix=False)
for pt in strike.data:
 x,y,z=pt.co;v=(1-e(z,.04,.84))*(1-e(x,-.57,-.14));pt.co+=V((-.938*v,.28*v,.94*v*v))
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
poses,focus=zip(*(view(i/60) for i in range(5130)))
animate(cameraob,poses,np.arange(1,5131))
for i in range(0,5130,4):
 cam.dof.focus_distance=focus[i];cam.dof.keyframe_insert(data_path="focus_distance",frame=i+1)
frames=[];records=[];atlas=[]
for i in range(5130):
 t=i/60
 if i%5 and i!=5129 and not 343<i<377 and not 4670<i<4710:
  parts=[];person(0,t);person(1,t);atlas.append(tuple(sprites));continue
 matrices=scene(t);atlas.append(tuple(sprites))
 frames.append(i+1);records.append(matrices)
 for key,val in zip(necks+[strike],bend+[kick]):
  key.value=val;key.keyframe_insert(data_path='value',frame=i+1)
for (obj,me,c,k),track in zip(meshes[static:],zip(*records)):
 if all(track[0]==q for q in track):continue
 animate(obj,track,frames)
for k in (15,16,17):
 o=next(o for o,me,c,tag in meshes if tag==k)
 for i,pt in enumerate(o.data.vertices):
  f=(i//32)/80.;delta=pt.co-shaft(f)
  pt.co=shaft(f)+delta*([1,.84,.62][k-15])
  if k<17 and delta.x>0 and f<.72:pt.co.x-=delta.x*2
for j in [0,1]:
 obj=next(o for o,me,c,k in meshes if k==10+j)
 pics=list(dict.fromkeys(pair[j] for pair in atlas));rows=ceil(len(pics)/5)
 sheet=Image.new('RGBA',(2400,rows*854))
 for n,f in enumerate(pics):
  im=Image.open(f).convert('RGBA')
  if not j:im=Image.alpha_composite(garment,im)
  im.paste((0,0,0,0),(0,922,720,1280));sheet.paste(im.resize((480,854),Image.Resampling.LANCZOS),(n%5*480,n//5*854))
 path='/tmp/sprites%d.png'%j;sheet.save(path)
 me=b.data.meshes.new('V2 performance');me.from_pydata([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[],[(0,1,2,3)]);me.update();obj.data=me
 uv=me.uv_layers.new()
 for l,(x,y) in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[l].uv=(x/5,y/rows)
 m=b.data.materials.new('Ink and ivory');m.use_nodes=True;me.materials.append(m);nodes=m.node_tree.nodes;link=m.node_tree.links.new
 tex=nodes.new('ShaderNodeTexImage');tex.image=b.data.images.load(path);tex.image.pack()
 offset=nodes.new('ShaderNodeVectorMath');offset.operation='ADD';link(nodes.new('ShaderNodeTexCoord').outputs['UV'],offset.inputs[0]);link(offset.outputs[0],tex.inputs[0])
 bs=nodes.get('Principled BSDF');link(tex.outputs[0],bs.inputs[0]);link(tex.outputs['Alpha'],bs.inputs['Alpha']);bs.inputs['Roughness'].default_value=.78
 last=-1
 for i,pair in enumerate(atlas):
  n=pics.index(pair[j])
  if last==n:continue
  if last!=-1:offset.inputs[1].keyframe_insert(data_path='default_value',frame=i)
  offset.inputs[1].default_value=(n%5/5,1-(n//5+1)/rows,0);offset.inputs[1].keyframe_insert(data_path='default_value',frame=i+1);last=n
seq=s.sequence_editor_create();clip=seq.strips.new_sound('Take',os.path.abspath('Take.wav'),1,1);s.render.use_sequencer=False
for fr,title in [(1,'Tool'),(87,'Jose'),(154,'Daks'),(285,'Challenge'),(352,'Hit'),(357,'Launch'),(430,'Hay'),(481,'Reaction'),(677,'Orbit'),(1740,'Clash'),(2261,'Calf'),(3240,'Anatomy'),(3690,'Vet'),(4180,'Polled'),(4680,'Kick'),(4815,'Mud')]:s.timeline_markers.new(title,frame=fr)
s.frame_set(1);b.ops.file.pack_all();b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Sungay-BeanFull.blend'),compress=True)
