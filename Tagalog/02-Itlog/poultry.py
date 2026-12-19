import bpy as b,moderngl as gl,numpy as np,sys,os
from PIL import Image
from mathutils import Vector,Matrix
b.ops.wm.open_mainfile(filepath=os.path.abspath('Bolo.blend'));s=b.context.scene;c=s.camera
ctx=gl.create_standalone_context(backend='egl');ctx.enable(gl.DEPTH_TEST)
p=ctx.program(vertex_shader="""#version 330
in vec3 pos,nor,col;in float kind;uniform mat4 M,C,L;
out vec3 P,N,B,S,Q;flat out int k;out vec2 uv;
void main(){Q=pos;uv=pos.xy/vec2(1.1025,1.96)+.5;P=(M*vec4(pos,1)).xyz;N=mat3(transpose(inverse(M)))*nor;B=col;k=int(kind);S=(L*vec4(P,1)).xyz*.5+.5;gl_Position=C*vec4(P,1);}
""",fragment_shader="""#version 330
in vec3 P,N,B,S,Q;flat in int k;in vec2 uv;out vec4 color;uniform sampler2D tex,soil,shadowMap,bg;uniform vec3 eye;uniform bool depth;uniform float ripe;
void main(){
 vec4 a=vec4(1);if(k==1){a=texture(tex,uv);if(a.a<.5)discard;}
 if(depth){color=vec4(1);return;}
 if(k==12){color=texture(tex,vec2(Q.x/.11+.5,(Q.z+.046)/.186));return;}if(k==6){color=vec4(mix(textureLod(bg,vec2(.38+P.x*.017,.54-P.z*.028),2.).rgb*vec3(.66,.92,.72),vec3(.28,.6,.57),.43),1);return;}
 vec3 n=normalize(N),v=normalize(eye-P),l=normalize(vec3(-.65,-.76,1.15));if(dot(n,v)<0.)n=-n;
 float sh=0.;
 sh=step(S.z-.0011,texture(shadowMap,S.xy).r);
 float sun=sh*max(0.,dot(l,n)),spec=pow(max(dot(n,normalize(l+v)),0.),32.);
 vec3 base=B;
 if(k==2)base=pow(texture(soil,P.xy*.39).rgb,vec3(2.2))*vec3(1.55,1.29,1.1);
 if(k==3){base*=vec3(.65,1.,1.36)*(.95+.05*cos(82.*P.z+P.x*14.));sun+=.43*sh;}
 if(k==4){base*=vec3(.74,1.14,1.);sun+=.12;base=mix(base,vec3(1.16,.55,.012),ripe);}
 vec3 rgb=base*(vec3(.32,.52,.81)*(.73+.36*n.z)+vec3(1.52,1.24,.75)*sun)+vec3(1.,.9,.66)*spec*(.12+.86*sun)*(k==2?.03:.41);
 if(k==5)rgb=vec3(.055,.115,.185)+vec3(.99,.65,.51)*smoothstep(-.14,.22,reflect(-v,n).z)+vec3(.35);
 vec3 R=reflect(-v,n);
 float band=sin(Q.x*23.+R.z*5.+R.x*2.5);
 float scratch=sin(2530.*(Q.z+.43*Q.x)+4.*sin(Q.x*32.));
 if(k==5||k==7){
 float e=.17+.105*band+.33*pow(max(0.,band),7.)+.18*smoothstep(-.07,.14,R.z)+.026*scratch;
 if(k==7)e=.64+.23*cos(19.*Q.x+R.x*3.)+.09*scratch;
 rgb=vec3(.79,.91,1.)*e+vec3(.09,.052,.019)*max(0.,-R.z);}
 if(k==8)rgb*=.78+.21*sin((Q.z+.39*Q.x)*1150.+sin(Q.x*80.)*2.)+.12*sin(1880.*Q.z+741.*Q.x);
 if(k==9)rgb=vec3(.96,.49,.105)*(.22+1.2*pow(abs(R.y),5.)+.25*sun)+.15*spec;
 if(k==10){color=vec4(vec3(.024,.36,.96)+vec3(.04,.32,.29)*(sun+.39*n.z)+.43*spec,.74);return;}if(k==11){color=vec4(B,1.);return;} if(k==1)rgb=pow(a.rgb,vec3(2.2))*vec3(.99,.96,1.);
 if(P.z>.65&&P.y>.1&&P.y<1.16&&abs(P.x-.4)<.64)rgb+=base*.31; if(k==13)rgb*=.91+.085*sin(P.z*277.+P.x*23.+2.*sin(P.x*11.))+ .045*cos(600.*P.z+6.*sin(P.x*6.));float ao=1.-.48*exp(-14.*max(P.z,0.));if(k==2)ao=1.-.54*exp(-3.*length((P.xy-vec2(.4,.44))*vec2(.62,1.)));
 rgb*=ao;rgb=mix(rgb,vec3(.22,.51,.49),.25*smoothstep(.75,9.,P.y));
 rgb=pow(max(rgb,vec3(0.)),vec3(.465));color=vec4(clamp((rgb-.38)*1.09+.38,0.,1.),1);
}""")
for i,(name,path) in enumerate([('tex','Focus.png'),('soil','forest_ground_04.jpg')]):
 im=Image.open(path).convert('RGBA').transpose(Image.Transpose.FLIP_TOP_BOTTOM);tex=ctx.texture(im.size,4,im.tobytes());tex.build_mipmaps();tex.use(i);p[name]=i
def arr(x,k,n):
 a=np.empty(len(x)*n,'f' if n==3 else 'i');x.foreach_get(k,a);return a.reshape(-1,n)
def vao(a):return ctx.vertex_array(p,[(ctx.buffer(a.astype('f').tobytes()),'3f 3f 3f 1f','pos','nor','col','kind')])
from math import *
from functools import lru_cache
V=Vector;T=lambda *v:Matrix.Translation(v);D=lambda x,y,z:Matrix.Diagonal((x,y,z,1));R=lambda a:Matrix.Rotation(a,4,'Y');I=Matrix.Identity(4)
static=[];fruit=[];knife=[];s.frame_set(1)
for o in s.objects:
 if o.type!='MESH':continue
 m=o.active_material;d=o.data;name=m.name.split('.')[0];k={'Jose':1,'Soil':2,'Leaf':3,'Saba':4,'Carbon':5,'Hone':7,'Kamagong':8,'Tanso':9}.get(name,0)
 xyz=arr(d.vertices,'co',3);nn=arr(d.vertices,'normal',3);idx=np.empty(3*len(d.loop_triangles),'i');d.loop_triangles.foreach_get('vertices',idx)
 M=np.array(o.matrix_world)
 if k in [5,7,8,9]:M=np.array(o.matrix_local) if o.parent else np.eye(4)
 if name in ['Puso','Ink']:M=np.eye(4)
 if k==1:M=np.diag([.5625,1,1,1])
 xyz=xyz@M[:3,:3].T+M[:3,3];nn=nn@np.linalg.inv(M[:3,:3])
 a=np.column_stack((xyz,nn,np.tile([*m.node_tree.nodes['Principled BSDF'].inputs[0].default_value[:3],k],(len(xyz),1))))[idx]
 if k==1:person=vao(a)
 elif k in [5,7,8,9]:knife.append(a)
 elif name=='Ink':
  if o.name.startswith('Sphere'):ball=a
  else:stick=a
 elif name=='Puso':bud=vao(a)
 elif name in ['Saba','Blossom tip']:fruit.append(a)
 elif o.hide_render:continue
 elif name=='Rib' and len(xyz)==55:stem=vao(a)
 elif k==2 or xyz[:,1].min()>1.55:static.append(a)
bunch=vao(np.concatenate(fruit));bolo=vao(np.concatenate(knife))
a=np.zeros((6,10));a[:,:3]=[(-42,12,-4),(42,12,-4),(42,12,22),(-42,12,-4),(42,12,22),(-42,12,22)];a[:,9]=6;static.append(a)
im=Image.open("trail.jpg").convert("RGB");bg=ctx.texture(im.size,3,im.tobytes());bg.build_mipmaps();bg.use(3);p["bg"]=3
ground=vao(np.concatenate(static))
models={f:vao(np.load("/tmp/"+f+".npy")) for f in "Coop Basket Fence Bush Logs Mud Dummy Egg Hen Wing Head Foot".split()}
def stage():
 draw(ground);draw(models["Fence"]);draw(models["Coop"]);draw(models["Bush"],T(-1.28,.53,0));draw(models["Bush"],T(1.53,.4,0))
def put(n,m):p[n].write(np.array(m,'f').T.tobytes())
L=Matrix.Diagonal((.32,.32,-.093,1))@V((-.65,-.76,1.15)).to_track_quat('Z','Y').to_matrix().to_4x4().inverted()@T(0,0,-1.3);put('L',L)
z=ctx.depth_texture((3072,3072));z.compare_func='';shadow=ctx.framebuffer(depth_attachment=z);p['shadowMap']=2
w=int(os.getenv('W',1080));h=w*16//9;out=ctx.simple_framebuffer((w,h));dg=b.context.evaluated_depsgraph_get()
def draw(g,m=I):put('M',m);g.render()
shadow.use();tex.use(2);put('C',L);ctx.clear();p['depth']=True;stage();p['depth']=False;out.use();z.use(2)
@lru_cache(None)
def skin(f):
 im=Image.open(f+'.png').convert('RGBA').transpose(Image.Transpose.FLIP_TOP_BOTTOM);q=ctx.texture(im.size,4,im.tobytes());q.build_mipmaps();return q
@lru_cache(None)
def prim(sphere,col):
 a=(ball if sphere else stick).copy();a[:,6:9]=col;a[:,9]=11 if max(col)>=1 else 0;return vao(a)
ink=(.013,.008,.021);gold=(1,.81,.095);blue=(.19,.91,1);rope=(.76,.39,.049)
def dot(pos,r,col=ink):draw(prim(True,col),T(*pos)@D(*([r/.041]*3)))
def line(a,b,r=.014,col=ink):
 a=V(a);b=V(b);d=b-a;draw(prim(False,col),T(*((a+b)/2))@d.to_track_quat('Z','Y').to_matrix().to_4x4()@D(r/.014,r/.014,d.length))
def E(x,a,b):
 q=min(1,max(0,(x-a)/(b-a)));return q*q*(3-2*q)
def actor(i,x,emo,pose='rest',y=-.22,lean=0,hand=None,walk=0,other=None,elev=0):
 beat=sin(t*6+i);f=sin(t*14)*walk;lift=.011*beat+.052*abs(f);m=T(x,y,.94+lift+elev)@R(lean+.024*beat+.052*f)
 if (t+i*.32)%3.57<.091:emo='Blink'
 if emo=='say':emo=['Talk','Round','Shout','Talk','Smile'][int(t*9)%5]
 skin(str(i)+emo).use(0);draw(person,m@Matrix.Rotation(pi/2,4,'X'))
 for j in [-1,1]:
  a=m@V((.124*j,-.018,.04));b=m@V((.25*j,-.04,-.412+.18*f*j));e=m@V((.278*j,-.034,-.19))
  if pose=='laugh' or (pose=='hips' and j==-1):b=m@V((.113*j,-.044,-.22));e=m@V((.346*j,-.04,-.15))
  if pose=='point' and j==1:b=m@V((.512,-.09,.1+.05*beat))
  if pose=='up':b=m@V((j*.44,-.06,.32+.055*beat))
  if pose=='scratch' and j==-1:b=m@V((-.225+.037*beat,-.065,.684));e=m@V((-.423,-.05,.268))
  if j==1 and hand is not None:b=V(hand)
  if j==-1 and other is not None:b=V(other)
  if (b-a).length>.52:e=a.lerp(b,.51)+V((j*.046,-.04,-.048))
  if elev>0 and j==1:e.x=max(e.x,x+.346)
  line(a,e);dot(e,.014);line(e,b);dot(b,.036)
def shadowAt(x,y,r):
 draw(prim(True,(.068,.031,.012)),T(x,y,.003)@D(r/.041,.56*r/.041,.077))
def hen(x,y,size=1,f=1,moving=0,peck=0,high=0,shade=0):
 a=t*14+x*2;dy=.025*abs(sin(a))*moving+.007*sin(t*5)
 m=T(x,y,high)@D(f*size,size,size)
 if high<.05:shadowAt(x,y,.237*size)
 q=m@T(0,0,dy)@R(peck*.46)
 draw(models['Hen'],q)
 for j in [-1,1]:
  draw(models['Wing'],q@T(0,0,.31)@R(.045*sin(a)+.18*moving*sin(a))@T(0,0,-.31)@D(1,j,1))
  draw(models['Foot'],m@T(.084*sin(a)*moving*j,j*.056,max(0,j*cos(a))*.064*moving))
 draw(models['Head'],q@T(.211+.04*sin(a)*moving+.068*peck,0,.612-.41*peck+.028*sin(t*6))@R(.154*sin(t*5)+.71*peck))
def egg(x,y,z,dummy=False,ang=0):
 draw(models['Dummy' if dummy else 'Egg'],T(x,y,z)@R(ang))
def basket(x,y,z,count=5):
 draw(models['Basket'],T(x,y,z))
 for k in range(count):
  egg(x+.162*cos(2.4*k),y+.118*sin(k*2.4),z+.222+.038*sin(k*5),False,.56*sin(k))
def nest(count=0):
 egg(.302,.26,.817,True,.47)
 for j in range(count):
  x,y=[(.46,.22),(.61,.34),(.2,.436),(.432,.45),(.564,.58),(.34,.61)][j];egg(x,y,.814,False,.46*cos(j*7))
shots=[(0,-.215,1.055,1.35),(.94,-.397,1.36,2.64),(1.84,.196,.987,2.23),(3.03,.406,.839,1.35),(3.97,.07,1.02,4.72),(4.87,-.51,1.41,2.36),(6.62,-.38,1.24,3.73),(8.18,.27,.45,2.39),(9.03,-.46,1.45,2.57),(10.42,.016,1.12,5.58),(12.72,-.48,1.41,2.12),(14.35,.39,.862,1.66),(15.66,.03,1.19,4.88),(17.52,-.48,1.36,2.33),(18.8,-.18,1,4.73),(20.3,.24,.416,2.87),(21.78,-.03,1.18,5.12),(23.4,-.31,1.3,3.37),(25,.11,.96,4.89),(26.77,.24,.19,1.65),(28.23,.14,.21,2.06),(29.76,.15,.23,2.5),(31.66,-.45,1.39,2.58),(33,.315,.87,2.24),(34.6,-.17,.59,2.08),(35.49,-.1,1.02,4.13),(36.75,-.45,1.4,2.35),(38.83,.06,.49,2.78),(40.26,.077,.76,4.08),(41.72,.336,.863,1.35),(43.55,.22,1.06,3.63),(45.19,.314,.984,2.54),(46.95,.393,1.012,1.9),(48.83,.38,.855,1.16),(50.23,-.33,1.2,3.79),(51.78,.22,.7,3.8),(53.23,.39,.861,2.11),(54.7,-.46,1.32,2.73),(56.08,.234,.415,2.58),(57.63,.017,1.22,5.95),(58.92,-.412,1.41,2.16),(60.33,.097,1.051,1.71),(61.24,.015,1.18,5.96),(62.32,.17,.52,3.63),(64.41,0,0,1)]
def render(num):
 global t
 t=(num-1)/30
 j=max(k for k,r in enumerate(shots) if r[0]<=t);start,x,height,dist=shots[j];u=(t-start)/(shots[j+1][0]-start);a=E(u,0,.52);sign=(-1)**j
 yard=4.87<=t<12.72 or 17.52<=t<31.66 or 36.75<=t<40.26 or 54.7<=t<57.63
 d=dist*(1+.245*(1-a)-.042*u);ang=sign*(.25-.24*u-.15*a);rise=.145+.145*sign*(1-u)
 if height<.5:rise+=.127
 if start in (3.03,14.35,33,41.72,48.83,53.23):rise=.39+.23*(1-u)
 if start==21.78 or start==62.32:rise+=.57*(1-u);d+=1.95*(1-u)
 y=-.25 if x<0 or yard else .23
 if height<.53:y=-.58 if not 26.77<=t<31.66 else -.1
 if start in (0,60.33,34.6,57.63,61.24):y=-.32
 aim=V((x,y,height));eye=aim+V((d*sin(ang),-d*cos(ang),rise*d));view=(aim-eye).to_track_quat('-Z','Y').to_matrix().transposed().to_4x4()@T(*(-eye))
 put('C',c.calc_matrix_camera(dg,x=w,y=h)@view);p['eye']=tuple(eye);p['ripe']=0.
 ctx.clear(.53,.84,.96)
 if yard:draw(ground);draw(models['Fence']);draw(models['Bush'],T(-1.21,.66,0));draw(models['Bush'],T(1.26,.45,0))
 else:stage()
 if t<4.87 or 12.72<=t<17.52 or 48.83<=t<51.78:
  q=E(t,1.73,3.31);hand=(-.206+.47*q,-.297+.503*q,1.05+.153*sin(pi*q)-.266*q)
  if t<3.61:egg(hand[0]+.035,hand[1],hand[2]+.053,True,.43*q)
  else:nest()
  actor(3,-.501,'SideEye' if t<1 else 'Focus' if t<3.6 else 'Smile','hips',hand=hand if t<3.61 else None,lean=.1*sin(t*3))
  hen(.63-.36*E(t,3,4.87),-.62,.84,-1,.74)
 elif t<12.72 or 17.52<=t<21.78:
  actor(5,-.492,'Laugh' if t<6.06 else 'say' if t<10.4 or t>17.5 else 'Smug','laugh' if t<6 else 'point' if t<10.4 else 'up',lean=.1*sin(t*(14 if t<6 else 4)))
  if t>=10.42 and t<12.72:actor(3,.43,'SideEye','hips')
  hen(.306+.18*sin(t*2),-.59,.84,-1,.64,max(0,sin(4*t))**4);hen(.78,.02,.74,-1,0,max(0,sin(3*t)))
 elif t<31.66:
  if t<26.77:
   x=-.47+.23*sin(3*t);actor(5,x,'Worried' if t<25 else 'Panic','scratch' if t>24 else 'rest',walk=.91,lean=.13*sin(t*5))
   hen(.55+.26*cos(t*3),-.42,.83,1,.85);draw(models['Logs'],T(.61,.42,0));draw(models['Bush'],T(-.83,-.15,0))
  else:
   q=E(u,.5,.98);xx=.227-.484*q;zz=.1+.276*q
   if t<28.23:draw(models['Bush'],T(.28,.14,0))
   elif t<29.76:draw(models['Logs'],T(.52,.08,0))
   else:draw(models['Mud'],T(.19,-.138,0));zz+=.026
   actor(5,-.572,'Worried','hips',lean=.31,hand=(xx-.059,-.181,zz+.04),elev=-.26)
   egg(xx,-.162,zz,False,-q)
   if t>=29.76:
    for l in range(7):dot((xx+.051*cos(l*2),-.22,zz+.049*sin(l*2)),.018,(.116,.032,.009))
 elif t<36.75:
  q=E(t,33.25,34.94);nest(4)
  x=.473-.73*q;z1=.776+.244*sin(q*pi)-.17*q
  basket(-.267,-.492,.383,3+int(q>.96));actor(3,-.42,"Smile","hips",other=(-.267,-.492,.962),hand=(x-.046,.44-.94*q,z1),lean=.153)
  if q<.96:egg(x,.44-.94*q,z1+.064)
 elif t<38.83:actor(5,-.455,'Suspicious','scratch',lean=.1*sin(t*4))
 elif t<54.7:
  if t<40.26:hen(-.61+1.16*E(t,38.72,40.5),-.567,1,1,1)
  else:
   nest(5 if t>53.23 else 0)
   jump=E(t,40.32,41.62) if t<51.78 else E(t,51.78,53.23)
   if t<53.23:
    hen(-.37+.93*jump,-.52+1.12*jump,.85,-1 if jump>.7 else 1,1-jump,.45*max(0,sin(t*4)),.747*jump+.268*sin(jump*pi))
   hen(.56,-.52,.79,-1,0,max(0,sin(t*4))**3)
 elif t<57.63:
  actor(5,-.466,'Worried','scratch',lean=.12*sin(t*3));hen(.17,-.59,.88,-1,0,.4*max(0,sin(t*5)));hen(.64,-.32,.66,-1,.51)
 else:
  nest(4);q=E(t,59.63,60.96)
  actor(5,-.442,'say' if t<61.04 else 'Laugh','point' if t<61 else 'laugh',lean=.091*sin(t*8))
  actor(3,.51,'Smug' if t<61.18 else 'Laugh','hips',y=-.54,other=(.242-.14*q,-.582,1.06))
  egg(.207-.14*q,-.58,1.132,True)
  hen(.19+.24*sin(t*2),-.846,.88,-1,.71,max(0,sin(t*6))**3)
 im=Image.frombytes('RGB',(w,h),out.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM);im.save(folder+'/%04d.jpg'%num,quality=95,subsampling=0)
folder=os.getenv('DEST','itlog')
for num in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,1933)):
 if not os.path.isfile(folder+'/%04d.jpg'%num):render(num)
