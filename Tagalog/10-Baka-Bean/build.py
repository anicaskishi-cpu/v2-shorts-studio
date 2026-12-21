import bpy as b,numpy as np,random,os,sys,subprocess,json
from math import *
from mathutils import Vector as V,Matrix as M
from functools import lru_cache
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.fps=60;s.render.resolution_x=1080;s.render.resolution_y=1920;s.frame_end=900;s.render.resolution_percentage=100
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
from PIL import Image
import functools
pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice.mp3','-t','15','-ac','1','-ar','24000','-f','f32le','-']),np.float32).reshape(900,400)
amp=np.sqrt(np.convolve(np.mean(pcm**2,1),[.16,.5,.28,.06],mode='same'))
# Viseme landmarks checked against the spoken phrase gaps
phon=[(0,'bakit'),(.32,'mo'),(.48,'naman'),(.78,'pinuputol'),(1.36,'ang'),(1.47,'sungay'),(1.81,'niyan'),(2.12,''),(2.55,'eh'),(2.78,''),(3.04,'gusto'),(3.33,'mo'),(3.45,'bang'),(3.59,'ikaw'),(3.81,'ang'),(3.91,'masuwag'),(4.37,''),(4.765,'subukan'),(5.24,'niya'),(5.52,''),(5.74,'ay'),(6.16,''),(6.29,'mang'),(6.51,'daks'),(6.86,''),(7.06,'tulong'),(7.7,''),(8,'o'),(8.25,''),(8.46,'ano'),(8.72,'ngayon'),(9.07,'mang'),(9.43,'jose'),(10.24,''),(11.28,'pero'),(11.6,'bakit'),(11.9,'nga'),(12.1,'ba'),(12.28,'tinatanggal'),(12.98,'ang'),(13.12,'sungay'),(13.46,'ng'),(13.61,'ilang'),(13.97,'mga'),(14.13,'baka'),(14.48,''),(15.1,'')]
def mouth(t):
 a=amp[min(899,round(t*60))]
 for (start,word),(end,_) in zip(phon,phon[1:]):
  if start<=t+.017<end:break
 if not word or a<.022:return 'rest'
 j=min(len(word)-1,int((t+.017-start)/(end-start)*len(word)));c=word[j]
 if c in 'bpm' and (a<.13 or not j):return 'rest'
 if c in 'ou' or t>7 and t<7.53:return 'oh' if a>.133 else 'o'
 if c in 'iey':return 'wide' if a>.085 else 'small'
 return 'open' if a>.19 else 'ah' if a>.128 else 'mid' if a>.065 else 'small'
@lru_cache(None)
def sprite(j,ang,emo,m):
 folder='../07-Niyog/faces/' if j else '../09-Niyog/stripped/'
 for em in (emo,'Ready'):
  for mo in (m,'mid' if m=='wide' else m,'rest','ah'):
   f=folder+str(ang)+('_3' if j else '_5')+em+'_'+mo+'.png'
   if os.path.isfile(f):return f
@lru_cache(72)
def load(f):
 im=Image.open(f).convert('RGBA')
 if 'stripped' in f:im=Image.alpha_composite(garment,im)
 arr=np.array(im);arr[922:]=0
 tex=ctx.texture(im.size,4,arr.tobytes());tex.build_mipmaps();return tex
garment=Image.open('Barong.png').convert('RGBA')
def person(j,t):
 global base,group
 group='Jose' if j else 'Daks'
 f=min(1,max(0,(t-5.94)/1.21));hit=e(t,7.11,7.22);bounce=sin(pi*e(t,7.22,7.55))
 walk=e(t,6.07,8.21);wave=sin(t*13)*sin(pi*walk);laugh=sin(24*t)*e(t,7.9,8.39)*(1-e(t,10.78,11.2))
 x=.88+2.24*f-.031*sin(pi*e(t,5.68,5.94)) if j else -.84+2.92*walk
 y=.04 if j else -.41-.25*sin(walk*pi)
 wind=e(t,5.73,5.859)*(1-e(t,5.931,6.046));crush=sin(pi*hit)
 zz=1+(.5*9.81*1.21**2*f*(1-f)-.295*hit+.164*bounce-.13*wind if j else .082*abs(wave)+.022*laugh)
 lean=(-.105*e(t,4.66,5.22)+.09*e(t,5.34,5.7)+.235*wind+1.5*pi*(f+.042*sin(f*pi))+.13*bounce if j else .063+.032*sin(t*5)+.055*laugh+.11*sin(pi*walk))
 q=1+.009*sin(6*t+j)+(.17*sin(pi*e(t,5.94,6.24))-.13*wind-.22*crush if j else .025*laugh)
 root=T(x,y,zz)@R(lean)@Z(.11*sin(t*1.84))@D(1/q**.47,1,q)
 base=root
 speak=(t<2.55 or 4.74<=t<7.99)==bool(j)
 mo=mouth(t) if speak else 'rest'
 if j:
  em='Worried' if t<1.27 else 'Suspicious' if t<2.56 else 'SideEye' if t<4.46 else 'Smug' if t<5.57 else 'Startled' if t<7.18 else 'Worried'
  ang=-1 if t<4.78 or 5.49<t<6.03 else 0
  if 5.95<t<7.06 and mo=='rest':mo='oh'
 else:
  em='Smile' if t<2.57 else 'Focus' if t<3.76 else 'Ready' if t<6 else 'Smug' if t<8 else 'Smile' if t<10.19 else 'Laugh' if t<11.2 else 'Focus'
  ang=1 if t<3.26 or 5<t<8.64 else 0
 if any(abs(t-r)<.055 for r in ([.45,2.27,4.61,5.86,7.18,7.43,9.8] if j else [1.92,3.01,4.44,6.1,8.32,9.23,11.27])):em='Blink'
 sprites[j]=sprite(j,ang,em,mo)
 part('V2',(0,0,0),(.566,.003,1.01),white,10+j,'box')
 for d in [-1,1]:
  a=V((.088*d,.021,-.4));foot=V((.14*d+.23*wave*(not j)*d+.18*d*sin(pi*f)*j,.011,-.966+.155*max(wave*d,0)*(not j)+.22*max(0,d*sin(17*t))*j*sin(pi*f)))
  knee=(a+foot)/2+V((.014*d+.112*sin(pi*f)*j,-.01,0))
  bar(a,knee,.018,ink);bar(knee,foot,.017,ink);part('Knee',knee,(.019,)*3,ink)
  part('Shoe',foot+V((d*.04,-.032,0)),(.081,.102,.032),ink,2,'coat')
  a=V((d*.134,.016,.058));end=V((d*.275,-.07,-.356));mid=V((d*.26,-.04,-.16))
  if j:
   up=1-e(t,4.35,4.84)+e(t,5.55,5.98)
   end=V((d*.152,-.086,-.19)).lerp(V((d*(.417+.05*sin(9*t+d)),-.096,.28+.151*sin(t*5+d))),up)
   if d==-1:end.z-=.28*(1-e(t,1.16,2.1))
   mid=V((d*.349,-.047,-.125+.22*up))
  elif d==1:
   end=V((.487,-.077,.254+.045*sin(t*4)-.63*e(t,3.54,5.43)+.044*wave));mid=V((.37,.012,-.062-.13*e(t,4,5)))
  else:
   arm=e(t,2.56,3.32)-e(t,4.03,4.6)+e(t,8.11,8.77)-e(t,9.28,9.93)
   end.z+=.61*arm+.19*wave;end.x-=.2*arm;mid.x-=.12*arm
  bar(a,mid,.016,ink);bar(mid,end,.016,ink);part('Joint',mid,(.017,)*3,ink)
  part('Hand',end,(.049,.05,.054),ink,2);part('Thumb',end+V((.037*d,0,.023)),(.022,.026,.028),ink)
  if not j and d==1:
   base=root@T(*end)@R(.67+.105*sin(t*4)+1.48*e(t,1.24,2.54)+.25*e(t,4,5.6)+.41*e(t,6.71,7.65))@Z(-.31)
   for side in [-1,1]:
    bar((0,0,-.09),(.056*side,0,.303),.031,'983228',2,'Grip','cube')
    bar((.056*side,0,.303),(0,0,.412),.022,steel,3,'Joint','cube')
    bar((0,0,.412),(.125*side,0,.643),.033,steel,3,'Blade','cube')
    bar((.125*side,0,.643),(.061*side,0,.69),.026,steel,3,'Blade','cube')
   part('Pivot',(0,0,.417),(.054,.053,.054),gold,3);base=root
sprites=[None,None]
dust=[(u(-3,5),u(-.9,3),u(0,4),u(.001,.008)) for _ in range(100)]
straw=[(u(-1,1),u(-1,1),u(1,4)) for _ in range(65)]
def scene(t):
 global init,parts,base,group
 parts=[];person(0,t);person(1,t)
 global bend
 group='Bull';r=e(t,5.21,5.91);a=.042*sin(3*t)+.77*e(t,5.31,5.74)-1.12*e(t,5.79,6.03)+.52*e(t,6.03,6.57)-.23*e(t,11.5,14.6)
 bend=a
 base=T(-1.06+.49*r,.42,0)@Z(-.36)
 part('Cattle',(0,0,0),(1,1,1),'602f22',4,'cow')
 base=base@T(.46,0,1.04)@R(a)@T(-.46,0,-1.04)
 for d in [-1,1]:
  part('Eye',(1.17,d*.167,1.375),(.041,.034,.036*(1-.87*sin(pi*e(t,13.2,13.38)))),ink)
  part('Catchlight',(1.18,d*.196,1.383),(.007,)*3,white,5)
  part('Muzzle',(1.436,d*.04,1.191),(.089,.102,.078),'a96554')
  part('Nostril',(1.51,d*.077,1.208),(.023,.027,.019),ink)
  for j in range(8):
   f=j/8;g=(j+1)/8
   def horn(q):return (1.033+.166*q*q,d*(.119+.225*q),1.49+.296*q*q+.026*sin(q*pi))
   bar(horn(f),horn(g),.082-.074*f,['f4d898','edc987','d3a76a','bf8542','95552d','622d22','341a20',ink][j],6,'Horn')
 group='Air';base=I
 for k in range(11):
  a=tau*k/11+.1;r=e(t,5.831,6.086);l=.093*sin(pi*r)+.00002
  part('Spark',(.658+(.145+r*.38)*cos(a),-.303,.995+(.119+r*.4)*sin(a)),(.014*l/.093,.007,l),'ffde76',5,'cone',R(pi/2-a))
 for j in range(17):
  a=j*7.2;r=e(t,5.831,6.32);l=.018*sin(pi*r)+.00001
  part('Impact dust',(.652+(.33+r*.65)*cos(a),-.14,1.105+(.25+r*.7)*sin(a)),(l,l,l),'eea155',5)

 for x,y,z,r in dust:part('Mote',(x+.16*sin(t+x),y,z+.18*cos(x+t)),(r,)*3,'ffbe60',5)
 dt=min(.96,max(0,t-7.09))
 for x,y,z in straw:box((3.08+x*(.1+dt*1.46),y*dt,max(.01,.36+z*dt-4.905*dt*dt)),(.008,.007,.095),'ffbe48',8,R(dt*11+x*5))
 init=False;return parts
scene(0)
def camera(t):
 f=min(1,max(0,(t-5.94)/1.21));a=e(t,.06,1.43);j=e(t,2.47,2.65);k=e(t,4.65,4.83);l=e(t,5.39,5.99)
 def v(*args):return V(args)
 def mix(a,b,f):return a.lerp(b,f)
 point=mix(v(-.16,-.453,1.473),v(.855,0,1.02+.39*e(t,1.43,2.49)),a)
 point=mix(point,v(-.842,-.41,1.12+.382*e(t,2.69,4.62)),j)
 point=mix(point,v(.786,.03,1.42),k)
 point=mix(point,v(.74+2.23*f-.61*(1-e(t,5.94,6.48)),.04,1.14+6.76*f*(1-f)-.43*e(t,7,7.46)),l)
 dist=1.46+1.64*a-1.23*e(t,1.43,2.49)+.96*j-1.15*e(t,2.71,4.6)+.45*k-.34*e(t,4.87,5.42)+3.72*l-1.05*e(t,7.1,7.98)
 angle=-.07+.23*a-.29*j+.23*e(t,2.65,4.65)-.37*k+.51*f
 shake=.049*exp(-abs(t-7.15)*14)+.073*exp(-abs(t-5.94)*17)
 point+=v(.006*sin(t*8)+shake*sin(66*t),0,.007*cos(7*t)+shake*cos(t*79))
 tilt=e(t,7.89,8.68);push=e(t,8.64,11.23);turn=e(t,11.24,11.85);orbit=e(t,11.78,14.92)
 point=mix(point,v(2.09,-.399,1.13+.304*push),tilt)
 point=mix(point,v(-.26+.97*orbit,.38-.31*orbit,.99+.42*orbit),turn)
 dist=(1-tilt)*dist+tilt*(2.95-1.3*push)
 dist=(1-turn)*dist+turn*(4.72-2.54*orbit)
 angle=(1-tilt)*angle+tilt*(.12-.3*push)
 angle=(1-turn)*angle+turn*(-.06+.86*orbit)
 point.z+=.008*sin(t*6)
 eye=point+v(dist*sin(angle),-dist*cos(angle),-.17*dist+.37*f*(1-tilt))
 eye.z=max(.46,eye.z);return eye,point,dist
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
p=ctx.program(vertex_shader=vert,fragment_shader=open('shader').read());shadow=ctx.program(vertex_shader=vert,fragment_shader='''#version 330
in vec3 Q;flat in int k;uniform sampler2D jose,daks;
void main(){if(k>=10){vec2 uv=vec2(Q.x,-Q.z)*.5+.5;if((k==11?texture(jose,uv):texture(daks,uv)).a<.51)discard;}}''')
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
main=ctx.vertex_array(p,[(buf,'3f 3f 3f 1f 1f','pos','nor','col','id','kind')],ib);sv=ctx.vertex_array(shadow,[(buf,'3f 24x 1f 1f','pos','id','kind')],ib)
L=D(.21,.25,-.068)@V((-.53,1,.54)).to_track_quat('Z','Y').to_matrix().to_4x4().inverted()@T(-1,0,-1)
put(shadow,'VP',L);put(p,'L',L);p['shad']=1
depth=ctx.depth_texture((1280,1280));depth.compare_func='';sf=ctx.framebuffer(depth_attachment=depth)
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
 for pr in (p,shadow):pr["jose"]=5;pr["daks"]=6
 load(sprites[1]).use(5);load(sprites[0]).use(6)
 tr.write(np.array(a,'f').transpose(0,2,1).copy().tobytes());tr.use(0);ctx.enable(gl.DEPTH_TEST);sf.use();sf.clear();sv.render()
 fb.use();fb.clear(1,.579,.398);depth.use(1);p['eye']=tuple(m.translation);put(p,'VP',M(((3.16049,0,0,0),(0,1.777778,0,0),(0,0,-1.0002,-.020002),(0,0,-1,0)))@m.inverted());main.render()
 clr.build_mipmaps(0,5);clr.use(2);zbuf.use(3);ctx.disable(gl.DEPTH_TEST);out.use();post['focus']=d;post['blur']=.058*(sin(pi*e(t,2.47,2.65))-sin(pi*e(t,4.65,4.83))+.52*sin(pi*e(t,11.24,11.85)));quad.render(vertices=3);return out.read()
from PIL import Image
if sys.argv[1:]:
 for a in sys.argv[1:]:Image.frombytes('RGB',(w,h),render(int(a))).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save('/tmp/v'+a+'.jpg',quality=96)
elif not os.getenv('BAKE'):
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','60','-i','-','-vf','vflip','-c:v','libx264','-threads','3','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','/dev/shm/beanraw.mp4'],stdin=-1)
 for i in range(900):
  dat=render(i);proc.stdin.write(dat)
  if i in [0,87,172,235,302,353,366,391,457,595,850]:Image.frombytes('RGB',(w,h),dat).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(f'Frame{i}.jpg',quality=97)
  if i%30==0:print(i,flush=True)
 proc.stdin.close();assert proc.wait()==0
