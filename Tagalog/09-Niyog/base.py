import bpy as b,moderngl as gl,numpy as np,sys,os
from PIL import Image
from mathutils import Vector,Matrix
b.ops.wm.open_mainfile(filepath=os.path.abspath('../03-Kuwago/Bolo.blend'));s=b.context.scene;c=s.camera
ctx=gl.create_standalone_context(backend='egl');ctx.enable(gl.DEPTH_TEST)
p=ctx.program(vertex_shader="""#version 330
in vec3 pos,nor,col;in float kind;uniform mat4 M,C,L;uniform float openBag;
out vec3 P,N,B,S,Q;flat out int k;out vec2 uv;
void main(){Q=pos;if(int(kind)==21)Q.xy*=1.+openBag*1.74*exp(-pow(abs((Q.z-.409)*17.),2.));uv=pos.xy/vec2(1.1025,1.96)+.5;P=(M*vec4(Q,1)).xyz;N=mat3(transpose(inverse(M)))*nor;B=col;k=int(kind);S=(L*vec4(P,1)).xyz*.5+.5;gl_Position=C*vec4(P,1);}
""",fragment_shader="""#version 330
in vec3 P,N,B,S,Q;flat in int k;in vec2 uv;out vec4 color;uniform sampler2D sack,tex,soil,shadowMap,bg;uniform vec3 eye;uniform bool depth;uniform float ripe,night;
void main(){
 vec4 a=vec4(1);if(k==1){a=texture(tex,uv);if(a.a<.5)discard;}
 if(depth){color=vec4(1);return;}
 if(k==6){vec2 q=vec2(P.x,P.z);float h=smoothstep(.2,11.,q.y);vec3 day=mix(vec3(1.,.73,.43),vec3(.16,.61,.86),h);vec3 sky=mix(day,mix(vec3(.21,.33,.62),vec3(.024,.043,.149),h),night);float r=length(q-vec2(2.8,5.6));sky+=vec3(.87,.84,.56)*(1.-smoothstep(.76,.79,r)+.29*exp(-r*.72));sky+=night*step(.998,fract(sin(dot(floor(q*7.),vec2(15.84,75.13)))*1456.1))*.65; color=vec4(sky,1.);return;}
 vec3 n=normalize(N),v=normalize(eye-P),l=normalize(vec3(-.65,-.76,1.15));if(dot(n,v)<0.)n=-n;
 float sh=0.;
 sh=step(S.z-.0011,texture(shadowMap,S.xy).r);
 float sun=sh*max(0.,dot(l,n)),spec=pow(max(dot(n,normalize(l+v)),0.),32.);
 vec3 base=B;
 if(k>=20){sun=max(0.,dot(l,n));}
 if(k==27){base*=.91+.053*sin(Q.z*4.+Q.x*210.)+.043*cos(Q.y*420.);base*=1.-.29*smoothstep(.93,1.,sin(Q.x*72.+Q.z*3.)*cos(Q.z*19.));}
 if(k==28){float radial=length(Q.xy);float fold=sin(radial*288.+Q.y*10.+sin(atan(Q.y,Q.x)*3.)*.63);base*=.88-.31*smoothstep(.54,1.,fold)+.047*sin(Q.x*640.);base=mix(base,vec3(.11,.39,.03),smoothstep(.905,.99,radial/.196));}
 if(k==29)base=pow(texture(soil,Q.xz*.72).rgb,vec3(1.84))*vec3(1.2,.85,.54);
 if(k==30){base*=.93+.064*sin(Q.z*65.+sin(Q.x*19.));base*=1.-.38*smoothstep(.6,1.,cos(51.*Q.z+sin(Q.x*9.+Q.y*11.)));base*=1.+.09*sin(Q.x*180.+sin(Q.z*40.));}
 if(k==31){base=pow(texture(sack,vec2(Q.x*.87+.5,Q.z+.5)).rgb,vec3(2.2))*(.96+.04*sin(57.*Q.x+9.*Q.z));}
 if(k==32){base*=.89+.087*sin(220.*Q.z+25.*Q.y)+.052*cos(156.*Q.x+sin(Q.z*16.)*7.);}
 if(k==33){base*=.86+.095*sin(83.*Q.x+17.*Q.y)+.059*sin(47.*Q.y-15.*Q.x);}
 if(k==20){
 float g=fract(sin(dot(floor(Q*224.),vec3(17.,93.,33.)))*933.71);
 base=mix(vec3(.09,.43,.021),vec3(1.15,.55,.015),ripe);base=mix(base,vec3(1.,.85,.09),.17+.14*sin(Q.z*4.+Q.x*2.));base*=.97+.056*g;
 if(g>.987)base*=.61;
 }
 if(k==21){vec2 a=vec2(Q.x+0.5,Q.z+.5);float u=fract(a.x*3.);float r=fract(a.y*62.);float j=fract(sin(dot(floor(a*vec2(61.,62.)),vec2(7.,63.)))*424.5);
 float ink=float(u>.053&&u<.95&&r>.23&&r<.79&&j>.2);
 if(a.y>.72&&a.y<.79)ink=step(.14,fract(a.x*15.));
 if(a.y>.33&&a.y<.59&&a.x<.61)ink=.43+.31*sin(16.*a.x+12.*a.y)+.18*j;
 base=vec3(.94,.864,.695)*(1.-.73*ink)*(.91+.09*cos(47.*Q.x));}
 if(k==22){base*=.92+.08*sin(31.*Q.x+Q.z*11.);}
 if(k==24) base*=.73+.27*fract(sin(dot(floor(Q*43.),vec3(32.,31.,81.)))*323.);
 
 if(k==2){base=mix(B,pow(texture(soil,P.xy*.39).rgb,vec3(2.2))*vec3(1.55,1.29,1.1),.72);sun=.24+.64*sun;}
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
 if(k==25){rgb=vec3(.41,.73,.74)+spec*.66;color=vec4(rgb,.53);return;}
 if(k==26)rgb=base*(.6+.72*sun)+vec3(.6)*spec;
 rgb*=ao;rgb=mix(rgb,vec3(.22,.51,.49),.25*smoothstep(.75,9.,P.y));
 if(k==36){
 float wood=1.-step(B.r*.96,B.g);
 vec3 bark=B*(.93+.072*sin(47.*P.z+sin(8.*P.x))+.041*cos(119.*P.z));
 rgb=mix(B*vec3(.70,1.12,.68)*(.76+.8*sun+.14*n.z),bark*(.74+.61*sun),wood);
 rgb=mix(rgb,vec3(.13,.39,.38),.43*smoothstep(2.,18.,P.y));}
 if(k==37)rgb=mix(B*(.71+.32*sun+.07*sin(P.z*8.+P.x*5.)),vec3(.18,.49,.64),.16);
 if(k==38)rgb=B*vec3(.67,1.02,.72)*(.7+.58*sun);
 if(k==35){vec3 N=normalize(n);if(N.y>0.)N=-N;rgb=B*(vec3(.32,.36,.43)+vec3(1.,.98,.94)*max(0.,dot(N,normalize(vec3(-1.,-.46,.36)))));}
 rgb*=mix(vec3(1.14,.94,.77),vec3(.23,.42,.78),night);rgb=pow(max(rgb,vec3(0.)),vec3(.465));color=vec4(clamp((rgb-.38)*1.09+.38,0.,1.),1);
}""")
for i,(name,path) in enumerate([('tex','../03-Kuwago/Focus.png'),('soil','../03-Kuwago/forest_ground_04.jpg')]):
 im=Image.open(path).convert('RGBA').transpose(Image.Transpose.FLIP_TOP_BOTTOM);tex=ctx.texture(im.size,4,im.tobytes());tex.build_mipmaps();tex.use(i);p[name]=i
def arr(x,k,n):
 a=np.empty(len(x)*n,'f' if n==3 else 'i');x.foreach_get(k,a);return a.reshape(-1,n)
def vao(a):
 g=ctx.vertex_array(p,[(ctx.buffer(a.astype('f').tobytes()),'3f 3f 3f 1f','pos','nor','col','kind')])
 if os.getenv("BUILD"):arrays[g]=a
 return g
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
 if k==1:
  person=vao(a)
  # Keep identical UVs and give the legs their own depth behind the hem.
  cards=[]
  for low,high,depth in [(-.98,0,-.028),(0,.98,.009)]:
   for ii,jj in [(0,0),(1,0),(1,1),(0,0),(1,1),(0,1)]:
    cards.append([1.1025*(ii-.5),[low,high][jj],depth,0,0,1,1,1,1,1])
  ben=vao(np.array(cards))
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
def put(n,m):p[n].write(np.array(m,'f').T.tobytes())
L=Matrix.Diagonal((.32,.32,-.093,1))@V((-.65,-.76,1.15)).to_track_quat('Z','Y').to_matrix().to_4x4().inverted()@T(0,0,-1.3);put('L',L)
depthTex=ctx.depth_texture((3072,3072));depthTex.compare_func='';shadow=ctx.framebuffer(depth_attachment=depthTex);p['shadowMap']=2
w=int(os.getenv('W',1080));h=w*16//9;out=ctx.simple_framebuffer((w,h));dg=b.context.evaluated_depsgraph_get()
def draw(g,m=I):put('M',m);g.render()
@lru_cache(48)
def skin(f):
 im=Image.open(f+'.png').convert('RGBA').transpose(Image.Transpose.FLIP_TOP_BOTTOM);q=ctx.texture(im.size,4,im.tobytes());q.build_mipmaps();return q
@lru_cache(48)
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
 emo=expression(t,i,emo)
 skin(("stripped/" if i==5 else "../07-Niyog/faces/")+str(round(max(-3,min(3,(look-angle)*3))))+"_"+str(i)+emo).use(0);draw(ben if i==5 else person,m@Matrix.Rotation(pi/2,4,'X'))
 if i==5:costume(m)
 for j in [-1,1]:
  a=m@V((.124*j,-.018,.04));b=m@V((.25*j,-.04,-.412+.18*f*j));e=m@V((.278*j,-.034,-.19))
  if pose=='laugh' or (pose=='hips' and j==-1):b=m@V((.113*j,-.044,-.22));e=m@V((.346*j,-.04,-.15))
  if i==5 and pose=="laugh" and (320<=frame+1<=390 or 2520<=frame+1<=2689):b.x+=.035*j;b.z+=.075
  if pose=='point' and j==1:b=m@V((.512,-.09,.1+.05*beat))
  if pose=="stop" and j==-1:b=m@V((-.53,-.16,.28));e=m@V((-.33,-.09,.098))
  if pose=='up':b=m@V((j*(.42+.084*sin(t*15+i)),-.095,.38+.058*beat))
  if pose=="scratch" and j==1:b=m@V((.277+.022*beat,-.065,.622));e=m@V((.468,-.05,.271))
  if j==1 and hand is not None:b=V(hand)
  if j==-1 and other is not None:b=V(other)
  if (b-a).length>.52:e=a.lerp(b,.51)+V((j*.046,-.04,-.048))
  if i==5:
   a.y-=.031;e.y-=.045
   if other is not None and j==-1:e=m@V((-.162,-.185,-.135))
   if not (j==1 and hand is not None or j==-1 and other is not None):b.y-=.045
  if elev>0 and j==1:e.x=max(e.x,x+.346)
  line(a,e);dot(e,.014);line(e,b);dot(b,.036)
def shadowAt(x,y,r):
 draw(prim(True,(.068,.031,.012)),T(x,y,.003)@D(r/.041,.56*r/.041,.077))
Z=lambda a:Matrix.Rotation(a,4,'Z')
im=Image.open('Asin.png').convert('RGB').transpose(Image.Transpose.FLIP_TOP_BOTTOM)
label=ctx.texture(im.size,3,im.tobytes());label.build_mipmaps();label.use(3);p['sack']=3
