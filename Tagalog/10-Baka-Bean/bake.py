exec(open("build.py").read().split("import moderngl")[0])
s.world=b.data.worlds.new("Apricot");s.world.color=(.53,.217,.136)
for name,pos,col,en,size in [('Window',(-3,3,4),(1,.44,.13),920,4),('Fill',(2,-4,3),(.8,.86,1),270,5)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.name=name;o.data.energy=en;o.data.color=col;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(V((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler()
s.render.engine='CYCLES';s.cycles.samples=12
o=next(o for o,me,c,k in meshes if k==4)
basis=o.shape_key_add(name='Basis');key=o.shape_key_add(name='Neck');key.slider_min=-1
for pt in key.data:
 x,y,z=pt.co;ang=.78*e(x,.42,.87)*e(z,.65,.96);pt.co=V((.46,0,1.04))+R(ang)@(pt.co-V((.46,0,1.04)))
prior={}
def keys(obj,mat,fr):
 v,q,d=mat.decompose();obj.rotation_mode='QUATERNION'
 if obj in prior and prior[obj].dot(q)<0:q.negate()
 prior[obj]=q.copy();obj.location=v;obj.rotation_quaternion=q;obj.scale=d
 for prop in ['location','rotation_quaternion','scale']:obj.keyframe_insert(data_path=prop,frame=fr)
atlas=[]
for i in range(900):
 mat,cam.dof.focus_distance=view(i/60);keys(cameraob,mat,i+1);cam.dof.keyframe_insert(data_path='focus_distance',frame=i+1)
 matrices=scene(i/60);atlas.append(tuple(sprites))
 if i%3 and i!=899 and not 340<i<380:continue
 for (obj,me,c,k),mat in zip(meshes[static:],matrices):keys(obj,mat,i+1)
 key.value=bend/.78;key.keyframe_insert(data_path='value',frame=i+1)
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
for fr,title in [(1,'Tool'),(87,'Jose'),(154,'Daks'),(285,'Challenge'),(352,'Hit'),(357,'Launch'),(430,'Hay'),(481,'Reaction'),(677,'Orbit')]:s.timeline_markers.new(title,frame=fr)
s.frame_set(1);b.ops.file.pack_all();b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Sungay-Bean15.blend'),compress=True)
