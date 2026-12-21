import bpy as b,numpy as np,random,os,sys,subprocess,json
from math import *
from mathutils import Vector as V,Matrix as M
from functools import lru_cache
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.fps=60;s.render.resolution_x=1080;s.render.resolution_y=1920;s.frame_end=480;s.render.resolution_percentage=100
I=M.Identity(4);T=lambda *a:M.Translation(a);D=lambda *a:M.Diagonal((*a,1));R=lambda a:M.Rotation(a,4,'Y');X=lambda a:M.Rotation(a,4,'X');Z=lambda a:M.Rotation(a,4,'Z')
def e(t,a,d):
 u=min(1,max(0,(t-a)/(d-a)));return u*u*(3-2*u)
rng=random.Random(37);u=rng.uniform
ink='171328';boot='382331';gold='e7a342';skin='fff0d8';white='fff6e5';steel='adbacc';denim='224473';orange='ed4816'
def rgb(c):return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
@lru_cache(None)
def material(c,k):
 m=b.data.materials.new(c+str(k));m.use_nodes=True;n=m.node_tree.nodes.get('Principled BSDF');n.inputs[0].default_value=(*(a**2.2 for a in rgb(c)),1);n.inputs['Metallic'].default_value=.8 if k==3 else 0;n.inputs['Roughness'].default_value=.27 if k==3 else .84;m.diffuse_color=n.inputs[0].default_value
 if k==5:n.inputs['Emission Color'].default_value=m.diffuse_color;n.inputs['Emission Strength'].default_value=5
 return m
@lru_cache(None)
def shape(typ):
 if typ=='cow':
  me=b.data.meshes.new('Steer');me.from_pydata(vs,[],fs);me.update();o=b.data.objects.new('smooth',me);s.collection.objects.link(o);o.modifiers.new('Sculpt','SUBSURF').levels=2;b.context.view_layer.update();mesh=b.data.meshes.new_from_object(o.evaluated_get(b.context.evaluated_depsgraph_get()));b.data.objects.remove(o,do_unlink=True);return mesh
 if typ=='cube':
  b.ops.mesh.primitive_cube_add();o=b.context.object;mod=o.modifiers.new('Edges','BEVEL');mod.width=.064;mod.segments=2;b.ops.object.modifier_apply(modifier=mod.name)
 elif typ=='box':b.ops.mesh.primitive_cube_add();o=b.context.object
 elif typ=='cone':b.ops.mesh.primitive_cone_add(vertices=20,radius1=1,radius2=.035,depth=2);o=b.context.object
 else:
  b.ops.mesh.primitive_uv_sphere_add(segments=40 if typ=='head' else 20,ring_count=26 if typ=='head' else 12);o=b.context.object
  if typ in ('head','coat'):
   for v in o.data.vertices:v.co=[copysign(abs(q)**(.73 if typ=='head' else .57),q) for q in v.co]
 me=o.data;b.data.objects.remove(o,do_unlink=True);return me
exec(open('model.py').read().split('def horns')[0])
@lru_cache(None)
def model(typ,c,k):
 me=shape(typ).copy()
 for f in me.polygons:f.use_smooth=typ not in ['cube','box']
 me.materials.append(material(c,k));return me
meshes=[];anim=[];parts=[];group='Barn';base=I
def part(name,pos,dim,c,k=0,typ='ball',rot=I):
 mat=base@T(*pos)@rot@D(*dim)
 if init:
  me=model(typ,c,k);o=b.data.objects.new(group+' • '+name,me);s.collection.objects.link(o);meshes.append((o,me,c,k))
  if k in (1,2,3,4,6) and group!='Barn':
   if len(me.materials)==1:me.materials.append(material(ink,0));me.materials[1].use_backface_culling=True
   mod=o.modifiers.new('Navy silhouette','SOLIDIFY');mod.thickness=-.024;mod.use_flip_normals=True;mod.material_offset=1
  o.matrix_world=mat
 parts.append(mat)
def bar(a,d,r,c,k=1,name='trim',typ='ball'):
 q=V(d)-V(a);part(name,(V(a)+V(d))/2,(r,r,q.length*.5+(r*.57 if typ=='ball' else 0)),c,k,typ,q.to_track_quat('Z','Y').to_matrix().to_4x4())
def box(p,d,c,k=0,rot=I):part('beam',p,d,c,k,'box',rot)
init=True
for j in range(-25,26):box((j*.356,0,-.065),(.176,12,.064),rng.choice(['854634','a15836','84452d','703829']),8)
for j in range(-15,18):
 for h in [0,.45,.9,3.25,3.7,4.15,4.6]:box((j*.59,4.5,h),(.287,.09,.214),rng.choice(['5c3130','66362c','854432']),8)
for j in range(-4,6):
 xx=j*2.25
 box((xx,4.23,2.44),(.108,.17,2.5),'482433',8)
 for h in [1.12,1.38,2.77,3.05]:box((xx,4.43,h),(1.15,.065,.073),'602e25',8)
 for m in [-1,1]:bar((xx,4.19,2.92),(xx+m*.84,4.19,3.82),.079,'452531',8,'brace','box')
 box((xx,1.5,4.42),(.114,4,.12),'562b25',8)
 for h in [.72,1.03]:box((xx,2.91,h),(1.131,.065,.045),'9c5635',8)
 box((xx,2.94,.68),(.071,.072,.68),'693228',8)
 bar((xx,4,3.9),(xx,4,2.55),.011,ink,0)
 part('Lantern',(xx,4,2.37),(.088,.09,.155),'ffbc54',5,'coat')
 for h in [2.21,2.53]:box((xx,4,h),(.12,.12,.027),'422530')
box((0,1,4.71),(13,5,.105),'3a2031',8)
for j in range(14):
 x0=u(-12,14);part('Ridge',(x0,u(9,15),-.86),(u(2,5),3,u(1.8,3.1)),'ad5961',9)
for j in range(68):
 x0=u(-6,8);h=u(.9,1.9);part('Cypress',(x0,7,h/2),(.26,.3,h*.57),'703639',9,'cone')
for j in range(5):
 box((-2+j*1.6,3.52,.38),(.55,.39,.38),'b57629',8)
for j in range(6):
 a=j*pi/3;part('Hay bale',(3.13+.49*cos(a),.11+.32*sin(a),.21),(.46,.49,.243),'d38320',8)
for j in range(680):
 x0=u(-1,1);y0=u(-.69,.69);z0=.57-.32*(x0*x0+y0*y0)+u(-.13,.09)
 box((3.16+x0,.11+y0,z0),(.009,.013,u(.06,.23)),rng.choice(['eba031','ffd362','bc6321','e39632']),8,R(u(-1.46,1.46))@X(u(-.8,.8)))
for j in range(180):
 box((u(-2,4.2),u(-1,2.8),.01),(.004,.004,u(.02,.134)),'de9a44',8,R(pi/2)@X(u(-2,2)))
static=len(parts);stat=parts;init=True
def person(j,t):
 global base,group
 group='Jose' if j else 'Daks'
 launch=e(t,5.56,5.88);f=min(1,max(0,(t-5.94)/1.21));hit=e(t,7.12,7.24);bounce=sin(pi*e(t,7.24,7.54))
 y=.04 if j else -.41;x=.87+2.23*f if j else -.84
 zz=1.0+(.5*9.81*1.21**2*f*(1-f)-.26*hit+.157*bounce if j else 0)
 lean=(-.09*e(t,4.77,5.22)+.14*launch+1.5*pi*f+.16*bounce if j else .08+.027*sin(t*5))
 yaw=(-.38+.29*e(t,4.57,4.99) if j else .27)
 q=1+.012*sin(6*t+j)+(.13*sin(pi*e(t,5.9,6.29))-.12*sin(pi*launch)-.15*sin(pi*hit) if j else 0)
 root=T(x,y,zz)@R(lean)@Z(yaw)@T(0,0,-1)@D(1,1,q);base=root
 width=.169 if j else .308
 for d in [-1,1]:
  p=d*(.104 if j else .145);a=p+.075*d+.145*d*sin(f*pi)
  bar((p,0,.9),(a,0,.1),.034 if j else .046,ink)
  for h,wid,dep,col in [(.105,.102,.164,boot),(.042,.111,.175,ink),(.166,.087,.089,'6f3927')]:part('Work boot',(a,-.044,h),(wid,dep,.051 if h!=.042 else .037),col,2,'coat')
  for h in [.12,.155]:bar((a-.053,-.141,h),(a+.053,-.141,h),.008,'d68e46',2)
 part('Tailored body',(0,0,1.157),(width,width*.74,.331),orange if j else 'eed4a0',2,'coat')
 if j:
  part('Denim',(0,-.006,1.038),(.175,.13,.223),denim,2,'coat')
  for d in [-1,1]:
   part('Suspender',(d*.102,-.113,1.328),(.026,.018,.13),denim,2,'cube',R(d*.11))
   part('Rivet',(d*.09,-.14,1.213),(.017,.012,.017),gold,3)
  part('Pocket',(0,-.141,1.112),(.073,.012,.053),'30639d',2,'coat')
  part('Belt',(0,-.008,.979),(.18,.14,.042),'4a2420',2,'coat')
  box((0,-.151,.975),(.05,.011,.035),gold,3);box((0,-.164,.975),(.032,.005,.019),boot)
 else:
  for d in [-1,1]:
   part('Collar',(d*.078,-.19,1.393),(.075,.021,.056),white,2,'cube',R(d*.44))
   for n in range(9):
    h=.94+.047*n
    part('Gold thread',(d*.138,-.215,h),(.014,.006,.022),'b28244',2,'ball',R((-1)**n*.58))
   bar((.105*d,-.223,.93),(.105*d,-.223,1.37),.004,'a16b30')
  for n in range(6):part('Button',(0,-.231,1+.065*n),(.012,.01,.012),gold,3)
 for d in [-1,1]:
  a=V((width*.92*d,0,1.364));end=V((d*(width+.067),-.136,.949));m=V((d*(width+.11),-.031,1.17))
  if j:
   up=1-e(t,4.5,4.84)+e(t,5.62,5.98)
   end=V((d*.165,-.101,1.025)).lerp(V((d*.496,-.122,1.36+.17*sin(t*5+d))),up)
   m=V((d*.35,-.054,1.16+.15*up))
  elif d==1:end=V((.476,-.132,1.26+.057*sin(t*4)));m=V((.437,0,1.095))
  else:end.z+=.49*e(t,2.61,3.41)-.4*e(t,4.15,4.69)
  for l,r in [(a,m),(m,end)]:bar(l,r,.037 if j else .044,orange if j else 'ecd19e',2)
  part('Elbow',m,(.039,)*3,orange if j else 'ecd19e',2)
  part('Mitten',end,(.065,.064,.074),ink,1);part('Thumb',end+V((d*.052,-.017,.027)),(.035,.043,.046),boot,1)
  if not j and d==1:
   base=root@T(*end)@R(.64+.12*sin(t*4)+1.69*e(t,1.24,2.54))@Z(-.37)
   for side in [-1,1]:
    bar((0,0,-.095),(.057*side,0,.307),.031,'983228',2,'Grip','cube')
    bar((.057*side,0,.307),(0,0,.422),.022,steel,3,'Joint','cube')
    bar((0,0,.418),(.125*side,0,.65),.033,steel,3,'Blade','cube')
    bar((.125*side,0,.65),(.061*side,0,.69),.026,steel,3,'Blade','cube')
   part('Pivot',(0,0,.417),(.054,.053,.054),gold,3);base=root
 head=root@T(0,-.007,1.735+.009*sin(8*t))@R(.09*sin(t*4))@Z(.16*sin(3*t));base=head
 part('Head',(0,0,0),(.31,.272,.266),skin,1,'head')
 for d in [-1,1]:
  part('Ear',(.301*d,0,0),(.052,.04,.081),'ebbd96',1)
  if not j:
   for n in range(4):part('Silver tuft',(.29*d,-.055,.043*n),(.046,.117,.091),'aaa8aa',1,'ball',R(.33*d))
 if j:
  part('Hair',(0,.028,.192),(.326,.294,.125),ink,1,'head')
  for n in range(8):
   a=n*.078-.29
   part('Spikes',(a,-.052,.262-1.26*a*a),(.104,.204,.164+.032*sin(n)),ink,1,'cone',R(.72))
  for n in range(4):part('Fringe',(.16-.091*n,-.186,.189),(.07,.082,.087),ink,1,'cone',R(-2.25))
 panic=j and t>5.58;smirk=j and 4.52<t<5.59
 blink=max(0,1-abs((t+.6*j)%2.18-1.2)*14)
 for d in [-1,1]:
  part('Eye',(.106*d,-.266,.007),(.022 if not panic else .033,.012,.008+(.023+.022*panic)*(1-blink)),ink)
  a=.083+(.029 if panic else 0);tilt=(.03 if smirk else -.015 if panic or j else .019)
  bar((.05*d,-.275,a-tilt),(.157*d,-.252,a+tilt),.015,ink,0)
 bar((0,-.279,.012),(-.011,-.279,-.028),.006,ink,0);bar((-.011,-.279,-.028),(.012,-.279,-.027),.006,ink,0)
 if not j:
  for d in [-1,1]:
   part('Moustache',(.065*d,-.278,-.061),(.089,.027,.032),ink,0,'ball',R(d*.19))
   part('Silver moustache',(.064*d,-.29,-.057),(.084,.024,.027),white,0,'ball',R(d*.19))
 lev=amp[min(479,int(t*60))] if (j and (t<2.55 or t>4.74)) or (not j and 2.55<=t<4.74) else 0
 z=-.092 if j else -.12
 part('Mouth',(0,-.277,z),(.05+.017*smirk-.014*panic,.012,.008+.039*lev+.038*panic),ink,0,'ball',R(-.31*smirk))
 part('Lip',(0,-.287,z-.022*lev),(.033,.005,.001+.015*lev),'c85852')
amp=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice.mp3','-t','8','-ac','1','-ar','12000','-f','f32le','-']),np.float32).reshape(480,-1)
amp=np.clip(np.std(amp,1)*6,0,1)
dust=[(u(-3,5),u(-.9,3),u(0,4),u(.001,.008)) for _ in range(100)]
straw=[(u(-1,1),u(-1,1),u(1,4)) for _ in range(65)]
def scene(t):
 global init,parts,base,group
 parts=[];person(0,t);person(1,t)
 global bend
 group='Bull';r=e(t,5.21,5.91);a=.042*sin(3*t)+.62*e(t,5.26,5.68)-.8*e(t,5.68,5.99)+.43*e(t,6.04,6.68)
 bend=a
 base=T(-1.06+.49*r,.53,0)@Z(-.31)
 part('Cattle',(0,0,0),(1,1,1),'602f22',4,'cow')
 base=base@T(.46,0,1.04)@R(a)@T(-.46,0,-1.04)
 for d in [-1,1]:
  part('Eye',(1.17,d*.167,1.375),(.041,.034,.036),ink)
  part('Muzzle',(1.436,d*.04,1.191),(.089,.102,.078),'a96554')
  part('Nostril',(1.51,d*.077,1.208),(.023,.027,.019),ink)
  for j in range(8):
   f=j/8;g=(j+1)/8
   def horn(q):return (1.033+.166*q*q,d*(.119+.225*q),1.49+.296*q*q+.026*sin(q*pi))
   bar(horn(f),horn(g),.082-.074*f,['f4d898','edc987','d3a76a','bf8542','95552d','622d22','341a20',ink][j],6,'Horn')
 group='Air';base=I
 for x,y,z,r in dust:part('Mote',(x+.16*sin(t+x),y,z+.18*cos(x+t)),(r,)*3,'ffbe60',5)
 dt=max(0,t-7.09)
 for x,y,z in straw:box((3.08+x*(.1+dt*1.46),y*dt,max(.01,.36+z*dt-4.905*dt*dt)),(.008,.007,.095),'ffbe48',8,R(t*11+x*5))
 init=False;return parts
scene(0)
def camera(t):
 f=min(1,max(0,(t-5.94)/1.21));a=e(t,.06,1.43);j=e(t,2.47,2.65);k=e(t,4.65,4.83);l=e(t,5.39,5.99)
 def v(*args):return V(args)
 def mix(a,b,f):return a.lerp(b,f)
 point=mix(v(-.155,-.408,1.531),v(.855,0,1.02+.39*e(t,1.43,2.49)),a)
 point=mix(point,v(-.842,-.41,1.12+.382*e(t,2.69,4.62)),j)
 point=mix(point,v(.786,.03,1.42),k)
 point=mix(point,v(.74+2.23*f-.49*(1-e(t,5.91,6.46)),.04,1.16+6.76*f*(1-f)-.43*e(t,7,7.46)),l)
 dist=1.37+1.68*a-1.23*e(t,1.43,2.49)+.96*j-1.15*e(t,2.71,4.6)+.45*k-.34*e(t,4.87,5.42)+3.72*l-1.05*e(t,7.1,7.98)
 angle=-.07+.23*a-.29*j+.23*e(t,2.65,4.65)-.37*k+.51*f
 shake=.049*exp(-abs(t-7.15)*14)+.022*exp(-abs(t-5.94)*15)
 point+=v(.006*sin(t*8)+shake*sin(66*t),0,.007*cos(7*t)+shake*cos(t*79))
 eye=point+v(dist*sin(angle),-dist*cos(angle),-.17*dist+.37*f)
 eye.z=max(.21,eye.z);return eye,point,dist
cam=b.data.cameras.new('32 mm');cameraob=b.data.objects.new('Continuous',cam);s.collection.objects.link(cameraob);s.camera=cameraob;cam.lens=32;cam.dof.use_dof=True;cam.dof.aperture_fstop=2
def view(t):
 eye,target,d=camera(t);m=T(*eye)@(target-eye).to_track_quat('-Z','Y').to_matrix().to_4x4()
 return m,d
import moderngl as gl
ctx=gl.create_standalone_context(backend='egl')
vert="""#version 330
uniform float bend;uniform mat4 VP;uniform sampler2D tr;in vec3 pos,nor,col;in float id,kind;
out vec3 N,P,Q,C;flat out int k;
void main(){int j=int(id);mat4 m=mat4(texelFetch(tr,ivec2(0,j),0),texelFetch(tr,ivec2(1,j),0),texelFetch(tr,ivec2(2,j),0),texelFetch(tr,ivec2(3,j),0));
vec3 q=pos;if(int(kind)==4){float a=bend*smoothstep(.42,.87,q.x)*smoothstep(.65,.96,q.z);q.xz=mat2(cos(a),-sin(a),sin(a),cos(a))*(q.xz-vec2(.46,1.04))+vec2(.46,1.04);}P=(m*vec4(q,1)).xyz;Q=pos;N=transpose(inverse(mat3(m)))*nor;C=col;k=int(kind);gl_Position=VP*vec4(P,1);}
"""
p=ctx.program(vertex_shader=vert,fragment_shader=open('shader').read());shadow=ctx.program(vertex_shader=vert,fragment_shader='#version 330\nvoid main(){}')
def put(pr,n,m):pr[n].write(np.array(m,'f').T.tobytes())
tr=ctx.texture((4,len(meshes)),4,dtype='f4');tr.use(0)
@lru_cache(None)
def geom(me):
 me.calc_loop_triangles();ii=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',ii)
 return np.array([(*v.co,*v.normal) for v in me.vertices]),ii
verts=[];idx=[];count=0
for j,(o,me,col,k) in enumerate(meshes):
 a,ix=geom(me);verts.append(np.column_stack((a,np.tile([*rgb(col),j,k],(len(a),1)))));idx.append(ix+count);count+=len(a)
buf=ctx.buffer(np.vstack(verts).astype('f').tobytes());ib=ctx.buffer(np.concatenate(idx).astype('i').tobytes())
main=ctx.vertex_array(p,[(buf,'3f 3f 3f 1f 1f','pos','nor','col','id','kind')],ib);sv=ctx.vertex_array(shadow,[(buf,'3f 24x 1f 4x','pos','id')],ib)
L=D(.21,.25,-.068)@V((-.53,1,.54)).to_track_quat('Z','Y').to_matrix().to_4x4().inverted()@T(-1,0,-1)
put(shadow,'VP',L);put(p,'L',L);p['shad']=1
depth=ctx.depth_texture((2048,2048));depth.compare_func='';sf=ctx.framebuffer(depth_attachment=depth)
w=int(os.getenv('W','1080'));h=w*16//9
clr=ctx.texture((w,h),4);zbuf=ctx.depth_texture((w,h));zbuf.compare_func='';fb=ctx.framebuffer([clr],zbuf);out=ctx.simple_framebuffer((w,h))
post=ctx.program(vertex_shader="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0,1);}
""",fragment_shader=open('post').read())
post['im']=2;post['dep']=3;quad=ctx.vertex_array(post,[])
def render(i):
 t=i/60;m,d=view(t);a=stat+scene(t)
 shadow["bend"]=bend;p["bend"]=bend
 tr.write(np.array(a,'f').transpose(0,2,1).copy().tobytes());tr.use(0);ctx.enable(gl.DEPTH_TEST);sf.use();sf.clear();sv.render()
 fb.use();fb.clear(1,.579,.398);depth.use(1);p['eye']=tuple(m.translation);put(p,'VP',M(((3.16049,0,0,0),(0,1.777778,0,0),(0,0,-1.0002,-.020002),(0,0,-1,0)))@m.inverted());main.render()
 clr.build_mipmaps(0,5);clr.use(2);zbuf.use(3);ctx.disable(gl.DEPTH_TEST);out.use();post['focus']=d;post['blur']=.058*(sin(pi*e(t,2.47,2.65))-sin(pi*e(t,4.65,4.83)));quad.render(vertices=3);return out.read()
from PIL import Image
if sys.argv[1:]:
 for a in sys.argv[1:]:Image.frombytes('RGB',(w,h),render(int(a))).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save('/tmp/v'+a+'.jpg',quality=96)
elif not os.getenv('BAKE'):
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','60','-i','-','-vf','vflip','-c:v','libx264','-threads','3','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','/dev/shm/rawtake.mp4'],stdin=-1)
 for i in range(480):
  dat=render(i);proc.stdin.write(dat)
  if i in [0,87,172,235,302,391,457]:Image.frombytes('RGB',(w,h),dat).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(f'Frame{i}.jpg',quality=97)
  if i%30==0:print(i,flush=True)
 proc.stdin.close();assert proc.wait()==0
if os.getenv("BAKE"):
 s.world=b.data.worlds.new("Apricot");s.world.color=(.53,.217,.136)
 for name,pos,col,en,size in [('Window',(-3,3,4),(1,.44,.13),920,4),('Fill',(2,-4,3),(.8,.86,1),270,5)]:
  b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.name=name;o.data.energy=en;o.data.color=col;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(V((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler()
 s.render.engine='CYCLES';s.cycles.samples=12
 o=next(o for o,me,c,k in meshes if k==4)
 basis=o.shape_key_add(name='Basis');key=o.shape_key_add(name='Neck');key.slider_min=-1
 for pt in key.data:
  x,y,z=pt.co;ang=.68*e(x,.42,.87)*e(z,.65,.96);pt.co=V((.46,0,1.04))+R(ang)@(pt.co-V((.46,0,1.04)))
 prior={}
 def keys(obj,mat,fr):
  v,q,d=mat.decompose();obj.rotation_mode='QUATERNION'
  if obj in prior and prior[obj].dot(q)<0:q.negate()
  prior[obj]=q.copy();obj.location=v;obj.rotation_quaternion=q;obj.scale=d
  for prop in ['location','rotation_quaternion','scale']:obj.keyframe_insert(data_path=prop,frame=fr)
 for i in range(480):
  mat,cam.dof.focus_distance=view(i/60);keys(cameraob,mat,i+1);cam.dof.keyframe_insert(data_path='focus_distance',frame=i+1)
  if i%3 and i!=479:continue
  for (obj,me,c,k),mat in zip(meshes[static:],scene(i/60)):keys(obj,mat,i+1)
  key.value=bend/.68;key.keyframe_insert(data_path='value',frame=i+1)
 seq=s.sequence_editor_create();clip=seq.strips.new_sound('Take',os.path.abspath('Take.wav'),1,1);s.render.use_sequencer=False
 for fr,title in [(1,'Tool'),(87,'Jose'),(154,'Daks'),(285,'Challenge'),(357,'Launch'),(430,'Hay')]:s.timeline_markers.new(title,frame=fr)
 s.frame_set(1);b.ops.file.pack_all();b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Sungay-Take01.blend'),compress=True)
