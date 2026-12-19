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
in vec3 P,N,B,S,Q;flat in int k;in vec2 uv;out vec4 color;uniform sampler2D tex,soil,shadowMap,bg;uniform vec3 eye;uniform bool depth;uniform float ripe,night;
void main(){
 vec4 a=vec4(1);if(k==1){a=texture(tex,uv);if(a.a<.5)discard;}
 if(depth){color=vec4(1);return;}
 if(k==6){vec2 q=vec2(P.x,P.z);float h=smoothstep(.2,11.,q.y);vec3 day=mix(vec3(1.,.73,.43),vec3(.16,.61,.86),h);vec3 sky=mix(day,mix(vec3(.21,.33,.62),vec3(.024,.043,.149),h),night);float r=length(q-vec2(2.8,5.6));sky+=vec3(.87,.84,.56)*(1.-smoothstep(.76,.79,r)+.29*exp(-r*.72));sky+=night*step(.998,fract(sin(dot(floor(q*7.),vec2(15.84,75.13)))*1456.1))*.65; color=vec4(sky,1.);return;}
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
 if(k==13)rgb*=.91+.085*sin(P.z*277.+P.x*23.+2.*sin(P.x*11.))+ .045*cos(600.*P.z+6.*sin(P.x*6.));float ao=1.-.48*exp(-14.*max(P.z,0.));if(k==2)ao=1.-.54*exp(-3.*length((P.xy-vec2(.4,.44))*vec2(.62,1.)));
 if(k==14||k==16) rgb*=.97+.087*sin(3600.*Q.x+800.*Q.z+sin(147.*Q.y)*7.); if(k==15)rgb*=(.91+.075*sin(1760.*Q.y+330.*Q.x))*(1.-.56*smoothstep(.35,.7,sin(70.*Q.y+Q.x*9.)));
 rgb*=ao;rgb=mix(rgb,vec3(.22,.51,.49),.25*smoothstep(.75,9.,P.y));
 rgb*=mix(vec3(1.14,.94,.77),vec3(.23,.42,.78),night);rgb=pow(max(rgb,vec3(0.)),vec3(.465));color=vec4(clamp((rgb-.38)*1.09+.38,0.,1.),1);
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
 elif k==2:static.append(a)
bunch=vao(np.concatenate(fruit));bolo=vao(np.concatenate(knife))
a=np.zeros((6,10));a[:,:3]=[(-62,18,-4),(62,18,-4),(62,18,22),(-62,18,-4),(62,18,22),(-62,18,22)];a[:,9]=6;static.append(a)
ground=vao(np.concatenate(static))
models={f:vao(np.load("/tmp/"+f+".npy")) for f in "House Pole Hammer Bird Face Feathers Rat Leg Rice Palms Hills".split()}
def stage():
 draw(ground);draw(models["Hills"]);draw(models["Palms"]);draw(models["Rice"])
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
def actor(i,x,emo,pose='rest',y=-.22,lean=0,hand=None,walk=0,other=None,elev=0,look=0):
 beat=sin(t*6+i);f=sin(t*14)*walk;lift=.011*beat+.052*abs(f);m=T(x,y,.94+lift+elev)@R(lean+.024*beat+.052*f)
 if (t+i*.32)%3.57<.091:emo='Blink'
 if emo=='say':emo=['Talk','Round','Shout','Talk','Smile'][int(t*9)%5]
 skin("faces/"+str(round(max(-3,min(3,(look-angle)*3))))+"_"+str(i)+emo).use(0);draw(person,m@Matrix.Rotation(pi/2,4,'X'))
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
Z=lambda a:Matrix.Rotation(a,4,'Z')
def owl(x,y,z,f=0,yaw=0,turn=0,roll=0):
 m=T(x,y,z)@Z(yaw)@R(roll)
 draw(models['Bird'],m);draw(models['Face'],m@T(0,-.035,.301)@Z(turn)@R(.118*sin(t*4)))
 for j in [-1,1]:
  draw(models['Feathers'],m@T(.139*j,.007,.106)@D(j,1,1)@R(1.31*(1-f)+f*(.83*sin(13*t)+.06))@D(.63+.37*f,1,1))
def rat(x,y,z=.101):
 shadowAt(x,y,.174);draw(models['Rat'],T(x,y,z+.014*sin(t*29))@R(.056*sin(26*t)))
 for j in [-1,1]:
  for k in [-1,1]:draw(models['Leg'],T(x+j*.091+.017*j*k*sin(t*28),y+k*.047,z-.041)@R(-.44*j*k*sin(t*28)))
def house(z):
 if z>.018:draw(models['Pole'],T(.39,.28,0)@D(1,1,z))
 draw(models['House'],T(.39,.28,z))
def talk():return ['Talk','Round','Shout','Talk','Smile'][int(t*9)%5]
def camera(x,y,z,d,ang,rise,fov=51):
 global angle
 angle=ang;aim=V((x,y,z));eye=aim+V((d*sin(ang),-d*cos(ang),rise*d));view=(aim-eye).to_track_quat('-Z','Y').to_matrix().transposed().to_4x4()@T(*(-eye))
 C=c.calc_matrix_camera(dg,x=w,y=h);C[1][1]=1/tan(radians(fov/2));C[0][0]=C[1][1]*h/w
 put('C',C@view);p['eye']=tuple(eye);ctx.clear(.16-.136*n,.61-.567*n,.86-.711*n);stage()
def render(num):
 global t,n
 t=(num-1)/30;e=lambda a,b:E(t,a,b);n=e(24,30)-e(52,55)
 p['night']=n;p['ripe']=0.;sway=sin(t*3)
 def shot(a,b,x,z,d,y=0,r=.1,fov=51):
  q=e(a,a+min(.69,(b-a)*.6));l=(t-a)/(b-a);camera(x,y,z,d*(1+.4*(1-q)-.067*l),(-1)**int(a*3)*(.39-.52*q-.18*l),r+.12*(1-l),fov)
 if t<3.81:
  x=-1.86+1.06*t;d=3.2-2.33*e(0,.65)+.52*e(2.35,3.7);camera(x,.43,.138,d,.7-.95*e(0,2),.74*(1-e(0,.95))+.07,65);rat(x,.43);rat(x-.82,.86)
 elif t<17.51:
  if t<5.2:shot(3.81,5.2,-.398,1.39,1.81)
  elif t<6.92:shot(5.2,6.92,.26,1.037,1.64,-.12)
  elif t<8.44:camera(0,0,1.04,2.63+2*e(7,8.4),.42-.91*e(7,8.45),.53*e(7,8.42),57)
  elif t<10.47:shot(8.44,10.47,-.555,1.37,1.73,-.41,-.14)
  elif t<12.78:shot(10.47,12.78,-.25,1.15,3.47,-.32)
  elif t<14.75:shot(12.78,14.75,.34,.94,1.97)
  else:shot(14.75,17.51,-.54,1.27,2.51,-.31)
  house(.525)
  if t<8.44:
   q=sin(13*t)*.54;hand=(-.095,-.356,1.068+.1*cos(t*13));draw(models['Hammer'],T(*hand)@R(1.14+q));actor(3,-.47,'Focus','hips',hand=hand,look=.74)
  else:actor(5,-.538,'Laugh' if t<9.66 else talk() if t<14.4 else 'Smug','laugh' if t<9.66 else 'point',y=-.39,lean=.076*sin(t*8),look=.75-.58*e(14,16))
 elif t<23.12:
  q=e(19.15,22.5);z=.56+1.88*q
  if t<19.23:shot(17.51,19.23,-.444,1.43,1.55,-.24)
  else:camera(.07+.25*q,0,1.06+1.47*q,2.7+1.33*q,.53-q,.45*q-.17,59)
  house(z);actor(3,-.44,'Smile','hips',hand=(.02+.306*e(20.3,21.9),-.116+.33*e(20.3,21.9),min(1.53,z+.345)),look=.64)
 elif t<35.47:
  if t<25:shot(23.12,25,.39,2.75,3.94,0,-.26)
  elif t<27.62:shot(25,27.62,.39,2.81,.91,-.14)
  elif t<29.07:shot(27.62,29.07,.4,3.14,1.23,-.72)
  elif t<32.95:camera(.39,0,2.4,2.11+3.11*e(29.07,30.6),-.51+.91*e(29,33),-.24,60)
  else:shot(32.95,35.47,.39,3.11,1.13,-.69,-.13)
  house(2.44)
  if t>=27.62:owl(.39,-.28,2.87,0,0,.44*sin(t*2))
  elif t>25:
   for j in [-1,1]:dot((.39+.071*j,-.056,2.835),.024,gold);dot((.39+.071*j,-.078,2.835),.011)
 elif t<46.24:
  q=e(43.48,44.97);z=2.64-2.22*q+1.64*e(45.18,46.26);x=.2+1.05*(t-45);y=3.96+.51*sin(t*2)
  if t<38.74:camera(x,y,z+.11,2.16+.44*sin(t*2),-.08+.91*e(35.47,38.74),-.08,64)
  elif t<41.22:camera(x+.28,y,2.39,2.55,.87,.61,67)
  elif t<43.41:camera(.19+(t-45)*.57,.44,.14,.96,-.29+.46*e(41,43),.18,58)
  else:camera(x,.44,z,1.73+.54*(1-q),.52-.84*q,.21,65)
  if t<41.22:owl(x,y,z,1,.54,.26*sway,.14*sway)
  if t>=43.41:owl(x,.44,z,1,.2,.31*sway,.18*sway)
  if t>=41.22:rat(.19+(t-45)*(.57 if t<45 else 1.05),.44,max(.105,z-.314) if t>45 else .106)
 elif t<54.7:
  if t<48.24:shot(46.24,48.24,.39,3.175,1.24,-.68)
  elif t<50.86:shot(48.24,50.86,.39,2.97,2.42,-.35,-.21)
  else:camera(.3,1.4,1.54,4.87,.69-.98*e(50.8,54.7),.74-.82*e(51,54.5),65)
  house(2.44);owl(.39,-.28,2.87,0,0,.44*sin(t*2.45))
 else:
  if t<56.5:shot(54.7,56.5,-.405,1.35,2.36,-.5)
  elif t<58.32:shot(56.5,58.32,.34,2.82,3.14,-.15,-.25)
  elif t<59.31:shot(58.32,59.31,-.41,1.45,1.52,-.47)
  elif t<61.87:shot(59.31,61.87,0,1.21,3.43,-.51)
  elif t<64.77:shot(61.87,64.77,.439,1.41,1.72,-.64,-.1)
  else:camera(0,0,1.47,3.14+2.09*e(64.77,65.75),.26,.09,61)
  house(2.44);owl(.39,-.28,2.87,0,0,sway*.57)
  actor(5,-.442,'Suspicious' if t<58.32 else talk() if t<61.87 else 'Startled' if t<64.55 else 'Laugh','scratch' if t<58 else 'point',y=-.44,look=.87)
  actor(3,.438,'Smile' if t<61.87 else talk() if t<64.55 else 'Laugh','hips' if t<64.55 else 'laugh',y=-.64,look=-.8+.62*e(62,63))
 image=Image.frombytes('RGB',(w,h),out.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM);image.save(folder+'/%04d.jpg'%num,quality=94,subsampling=0)
folder=os.getenv('DEST','owlframes')
for i in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,1973)):render(i)
