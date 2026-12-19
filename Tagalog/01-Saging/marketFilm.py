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
 float ao=1.-.48*exp(-14.*max(P.z,0.));if(k==2)ao=1.-.63*exp(-13.*length(P.xy-vec2(-.23,-.65)))-.56*exp(-6.*length(P.xy-vec2(-.39,-.2)));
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
 else:static.append(a)
bunch=vao(np.concatenate(fruit));bolo=vao(np.concatenate(knife))
a=np.concatenate([x for x in static if x[0,9]==3 or x[0,9]==0]);a[:,1]+=6;a[:,0]+=1.25;a[:,2]*=1.22;static.append(a)
a=np.zeros((6,10));a[:,:3]=[(-42,12,-4),(42,12,-4),(42,12,22),(-42,12,-4),(42,12,22),(-42,12,22)];a[:,9]=6;static.append(a)
im=Image.open("trail.jpg").convert("RGB");bg=ctx.texture(im.size,3,im.tobytes());bg.build_mipmaps();bg.use(3);p["bg"]=3
stage=vao(np.concatenate(static))
def put(n,m):p[n].write(np.array(m,'f').T.tobytes())
L=Matrix.Diagonal((.32,.32,-.093,1))@V((-.65,-.76,1.15)).to_track_quat('Z','Y').to_matrix().to_4x4().inverted()@T(0,0,-1.3);put('L',L)
z=ctx.depth_texture((3072,3072));z.compare_func='';shadow=ctx.framebuffer(depth_attachment=z);p['shadowMap']=2
w=int(os.getenv('W',1080));h=w*16//9;out=ctx.simple_framebuffer((w,h));dg=b.context.evaluated_depsgraph_get()
def draw(g,m=I):put('M',m);g.render()
shadow.use();tex.use(2);put('C',L);ctx.clear();p['depth']=True;draw(stage);p['depth']=False;out.use();z.use(2)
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
def crate(x,y,z):
 for h in [z-.24,z-.164,z-.088,z-.012]:
  for side in [-1,1]:line((x-.335,y+side*.25,h),(x+.335,y+side*.25,h),.039,(.44,.18,.054));line((x+side*.31,y-.25,h),(x+side*.31,y+.25,h),.039,(.28,.115,.024))
 for j in [-1,1]:line((x+j*.29,y-.288,z-.28),(x+j*.29,y-.288,z+.02),.031,(.25,.09,.024))
 for k in range(8):line((x-.33,y-.235+k*.067,z),(x+.33,y-.235+k*.067,z),.038,(.49,.211,.058))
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
def wrap(z0,z1,tie):
 v=[];idx=[];K=80
 for j in range(23):
  u=j/22;zz=z0+(z1-z0)*u
  for l in range(K+1):
   q=l*tau/K;r=.477+.019*sin(13*q+u*3)+.012*cos(21*q-4*u)+.013*sin(7*u+q)-.39*tie*E(u,.85,.97)+.047*tie*E(u,.97,1)
   v.append((.361+r*cos(q),r*sin(q),zz+.019*sin(q*6+u),cos(q+.48*sin(13*q+3*u)),sin(q+.48*sin(13*q+3*u)),.35*cos(17*q-5*u),0,0,1,10))
   a=len(v)-1
   if j*l:idx.extend([a-K-2,a-1,a,a-K-2,a,a-K-1])
 if tie>.04:
  r=.505-.397*tie
  for j in range(22):
   def pt(k):return (.361+cos(tau*k/22)*r,r*sin(tau*k/22),z1-.035)
   line(pt(j),pt(j+1),.013,rope)
  for j in [-1,1]:line(pt(16.5),(.36+j*.102,-r-.058,z1-.126),.01,rope)
  dot(pt(16.5),.029,rope)
 g=vao(np.array(v)[idx]);ctx.enable(gl.BLEND);draw(g);ctx.disable(gl.BLEND);g.release()
shots=[
(6,-.54,1.42,2.28),(7.55,-.47,1.25,3.2),(9,.31,1.75,3.5),(10.55,-.44,1.36,2.48),(12.3,0,1.13,5.7),(14.8,-.42,1.4,2.05),(16.18,.015,1.42,5),(17.64,.19,2.16,3.92),(18.58,.05,1.57,5.3),
(19.2,-.44,1.41,2.15),(20.35,.03,1.31,5.4),(21.7,.34,1.57,3.45),(23.18,.37,1.05,1.62),(24.62,.36,1.94,2.55),(26,-.4,1.44,2.43),(27.2,.01,1.35,5.24),(29,.36,1.17,1.8),(31,.36,1.075,1.23),(32.95,.34,1.72,3.82),(35.18,.36,1.4,2.53),(36.92,.39,1.81,3.23),(38.27,.4,2.38,2.97),(39.46,.35,1.85,2.34),(41,.36,1.84,2.82),(42.83,.03,1.42,4.92),
(44.79,.26,1.2,2.12),(46.51,-.15,1.24,4.36),(47.84,.36,1.87,3.46),(50,.35,1.96,2.75),(51.25,.36,2.17,2.63),(52.3,.017,1.37,5.65),(54.25,.29,2.18,3.19),(55.3,.07,1.39,5.03),(56.32,.23,1.1,2.21),(58,-.06,1.2,3.68),(59.68,-.45,1.39,2.19),
(61.18,.19,2.12,3.92),(62.5,.053,1.53,5.17),(63.6,.35,1.95,2.95),(65.66,.36,2.06,2.58),(67.12,.055,1.5,5.22),(68.3,-.45,1.17,5.49),(70.21,-.76,1.38,2.73),(71.36,-.365,1.21,3.78),(72.74,-.38,1.52,2.47),(73.97,-.39,1.27,3.58),(75.19,.024,1.16,5.55),(76.15,-.15,.88,3.02),(77.75,.01,1.21,5.19),(79.8,-.34,1.45,2.5),(81.52,.35,1.9,3.28),(82.96,.01,1.29,5.28),(85,0,0,0)]
def render(num):
 global t
 t=(num-1)/30
 j=max(k for k,r in enumerate(shots) if r[0]<=t);start,x,height,dist=shots[j];u=(t-start)/(shots[j+1][0]-start);a=E(u,0,.48);sign=(-1)**j
 d=(dist+(.56 if x<-.24 else 0))*(1+.214*(1-a)-.047*u);ang=sign*(.21-.32*u-.13*a);rise=sign*(.175-.22*u)
 if j==len(shots)-2:d+=2.13*E(u,.22,1);rise+=.45*u
 aim=V((x,-.13 if x<.1 else 0,height));eye=aim+V((d*sin(ang),-d*cos(ang),rise*d));view=(aim-eye).to_track_quat('-Z','Y').to_matrix().transposed().to_4x4()@T(*(-eye))
 put('C',c.calc_matrix_camera(dg,x=w,y=h)@view);p['eye']=tuple(eye);p['ripe']=1. if t>=61.18 else .58*E(t,49,52.3) if t<52.3 else 0.
 ctx.clear(.53,.84,.96);draw(stage)
 poor=19.2<=t<44.79 or 52.3<=t<61.18
 cut=E(t,54.93,56.17) if 54.25<=t<61.18 else 0
 scale=1-.42*E(t,39.65,44.4) if t<44.79 else (.58 if poor else 1+.076*E(t,63.45,64.88))
 cx=.361-.146*cut;cz=1.87-.82*cut
 m=T(cx,0,cz)@R(.29*cut)@D(scale,scale,.69+.31*scale)@T(-.361,0,-1.87)
 if cut<.02:draw(stem)
 draw(bunch,m)
 if poor or 44.79<=t<45.7:
  fall=max(0,t-45.23);zz=1.09+.28*(1-scale)-min(.97,4.9*fall**2)
  draw(bud,T(cx+.22*fall,0,zz-.82*cut)@R(.06*sin(5*t)+1.56*E(fall,0,.46)))
 if t<12.3 or 19.2<=t<29 or 41<=t<44.79:
  actor(5,-.465,'Laugh' if t<6.98 else 'say' if t<12.3 or 19.2<t<26 else 'Smug' if t<27.2 else 'Worried','laugh' if t<7 else 'up' if 7.6<t<9 or 23<t<26 else 'point',lean=.093*sin(17*t) if t<7 else -.067*sin(4*t))
 elif t<14.8:
  actor(5,-.53,'Smug','hips');actor(3,.46,'SideEye',y=-.64)
 elif t<19.2 or 61.18<=t<63.6:
  openbag=t>60
  up=1-E(t,61.87,63.39) if openbag else E(t,16.39,17.98)
  tie=1-E(t,61.24,61.92) if openbag else E(t,17.96,18.54)
  z1=1.245+1.4*up;z0=.99+.149*up
  if t>=16.18:crate(-.37,-.49,.58);crate(-.37,-.49,.29)
  actor(3,-.45+.041*up,'Smile' if t<16.3 else 'Focus','hips',hand=(.361-.48+.37*tie,-.52,z1-.043) if t>=16.18 else None,y=-.55,elev=.63 if t>=16.18 else 0)
  if t>=16.18:wrap(z0,z1,tie)
 elif 44.79<=t<47.84 or 52.3<=t<61.18:
  if 54.25<=t<55.32:crate(-.42,-.29,.61);crate(-.42,-.29,.305)
  if 56.32<=t<61.18:crate(.21,0,.57);crate(.21,0,.285)
  sl=E(t,54.64,55.04) if poor else E(t,44.94,45.36)
  hand=(-.052,-.205,(2.52 if poor else 1.18)+.05-.21*sl)
  if t<46.51 or 54.25<=t<55.32:
   draw(bolo,T(*hand)@R(-1.26+1.63*sl));actor(5 if poor else 3,-.44,'Focus','hips',hand=hand,elev=.68 if poor else 0)
  elif t<52:actor(3,-.44,'Smile','hips')
  else:actor(5,-.49,'Smug' if t<55 else 'Worried' if t<59.68 else 'Sigh','hips',hand=(cx-.14,-.155,cz+.19) if cut else None,lean=.1*sin(t*4))
 elif 63.6<=t<72.74:
  x=-.32+.274*E(t,68.3,69.6);actor(3,x,"Delighted" if t>71 else "Smile","hips",y=-.62,other=(-.243,-.797,1.03) if t>71.36 else None)
  if t>=68.3:
   xx=-1.65+.88*E(t,68.3,69.99);q=E(t,70.96,71.68)
   actor(7,xx,'say' if t>70.2 else 'Delighted','point',y=-.78,walk=1-E(t,69.6,70),hand=(xx+.31+.167*q,-.83,.96+.104*q))
   skin("cash").use(0)
   for l in range(3):
    pos=(xx+.29+.163*q+l*.048,-.845-l*.003,.99+.104*q);draw(notes,T(*pos)@R(.37*l-.37)@D(1.15,1,1.22))
 elif t>=72.74:
  actor(5,-.4,'Worried' if t<75.2 else 'say' if t<77.75 else 'Smile','scratch' if t<75.2 else 'point' if t<77.74 else 'hips',lean=.07*sin(t*4))
  if t>=75.17:
   actor(3,.44,'Smile','hips',y=-.61,hand=(.22,-.74,.88));draw(bolo,T(.22,-.74,.88)@R(1.72))
 if 29.18<t<32.9:
  for side in [-1,1]:dot((cx+side*.045,-.117,1.125),.016)
  dot((cx,-.119,1.051),.024+.017*sin(13*t))
 if 35.18<t<42.83 or 47.84<t<52.3:
  for l in range(16):
   q=(t*.76+l/16)%1;z1=2.79-1.58*q if t<44 else 2.76-.91*q
   dot((cx+(.67*(max(0,1-q*5)) if t<44 else .28*sin(l*9)*q),-.42,z1),.018+.009*sin(q*pi),blue if l%2 else gold)
 if 63.6<t<68.3:
  for l in range(5):
   f=max(0,sin(t*6+l*4))**5
   if f>.02:
    a=V((cx+.255*cos(l*4),-.46,1.56+.18*l))
    for h1 in [V((.065,0,0)),V((0,0,.098))]:line(a-h1*f,a+h1*f,.006,gold)
 im=Image.frombytes('RGB',(w,h),out.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM);im.save(folder+'/%03d.jpg'%num,quality=94,subsampling=0)
v=np.array([(-.055,0,-.046),(.055,0,-.046),(.055,0,.14),(-.055,0,.14)])
a=np.zeros((6,10));a[:,:3]=v[[0,1,2,0,2,3]];a[:,4]=-1;a[:,6:9]=(.12,.58,.32);a[:,9]=12;notes=vao(a)
folder=os.getenv('DEST','full')
for num in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(181,2549)):
 if not os.path.isfile(folder+'/%03d.jpg'%num):render(num)
