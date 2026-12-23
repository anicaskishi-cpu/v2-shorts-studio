import moderngl as gl,numpy as np,sys,json,subprocess,random,os,bisect
from math import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from pathlib import Path
C=gl.create_standalone_context(backend='egl')
W=int(os.getenv('W','1080'));H=W*16//9
fb=C.simple_framebuffer((W,H));C.enable(gl.DEPTH_TEST)
mirror=C.texture((W//4,H//4),3);mf=C.framebuffer([mirror],C.depth_renderbuffer(mirror.size))
p=C.program(vertex_shader="""#version 330
uniform mat4 vp; uniform float flip;
in vec3 pos,norm;in vec2 uv;in vec4 c0,c1,c2,shade;
out vec3 N,P;out vec2 U;flat out vec4 S;
void main(){mat3 M=mat3(c0.xyz,c1.xyz,c2.xyz);P=M*pos+vec3(c0.w,c1.w,c2.w);N=normalize(mat3(normalize(c0.xyz),normalize(c1.xyz),normalize(c2.xyz))*norm);U=uv;S=shade;gl_Position=vp*vec4(P.x,P.y*flip,P.z,1);}""",fragment_shader="""#version 330
uniform sampler2DArray faces;uniform sampler2D reflec;uniform float tm,flip;uniform vec2 res;uniform vec3 eye,sun,sky;
in vec3 N,P;in vec2 U;flat in vec4 S;out vec4 frag;
void main(){
float k=S.w;vec3 c=S.rgb,n=normalize(N);vec3 v=normalize(eye-P);
vec3 l=normalize(vec3(-.73,.83,.55));float d=max(0.,dot(n,l));
vec3 col=c*(vec3(.47,.49,.61)+d*sun*.77+.135*max(n.y,0.));
float edge=1.-abs(dot(v,n));
if(k>=1.){
 vec4 a=texture(faces,vec3(U,k-1.));if(a.a<.51)discard;
 vec2 f=(U-.5)*vec2(2.72,2.83);
 float strip=exp(-155.*pow(abs(f.x-.66+.17*f.y*f.y),2.)-3.*f.y*f.y);
 float shine=exp(-pow(abs(f.x+.39)*6.,2.)-pow(abs(f.y-.51)*11.,2.));
 col=a.rgb*(vec3(.54,.56,.7)+sun*(.27+.27*d)-.12*smoothstep(.64,1.,length(f)));
 col+=smoothstep(.14,.49,max(a.r,max(a.g,a.b)))*(vec3(.32,.39,.47)*strip+shine*.23+vec3(.28,.16,.06)*smoothstep(.64,1.,-f.x));
}else if(k==-1.)col=c*1.23;
else if(k==-2.||k==-3.){
 if(flip<0.)discard;
 vec2 q=P.xz;bool water=k==-3.;
 float r=sin(14.*q.x+6.*sin(1.8*q.y))+sin(32.*q.y+4.*sin(q.x*3.));
 vec2 uv=gl_FragCoord.xy/res;
 if(water){r=sin(6.*length(q)+tm*3.)*sin(q.y*19.+tm)+sin(q.y*29.-tm*3.+sin(q.x*7.));uv+=vec2(.003,.011)*r;}
 vec2 g=abs(fract(q*.63)-.5);
 float crack=smoothstep(.493,.5,max(g.x,g.y));
 col=mix(c*(water?1.+r*.065:1.-crack*.31+.044*r),texture(reflec,uv).rgb,water?.51:.235);
 col+=sun*vec3(.24,.21,.12)*max(0.,sin(q.x*1.55-q.y*.56))*(water?.54:1.);
}else if(k==-4.){
 col=mix(sky,vec3(1.,.77,.52),smoothstep(-.1,.3,1.-U.y*1.46));
}else if(k==-5.){col+=vec3(.37,.29,.16)*edge+vec3(.54)*pow(max(0.,dot(reflect(-l,n),v)),16.);}
else if(k==-6.){col=c*(.65+.38*d);}
else col+=vec3(.09,.13,.22)*edge*edge;
float fog=smoothstep(9.,36.,length(P-eye));col=mix(col,sky,.46*fog);
vec2 q=gl_FragCoord.xy/res-.5;frag=vec4(col*(1.-.35*dot(q,q)),1.);}""")
p['faces']=0;p['reflec']=1
pool=[]
def mesh(data):
 buf=C.buffer(reserve=64*3500)
 va=C.vertex_array(p,[(C.buffer(np.array(data,'f')),'3f 3f 2f','pos','norm','uv'),(buf,'4f 4f 4f 4f/i','c0','c1','c2','shade')])
 pool.append((buf,va,[]));return len(pool)-1
def grid(fn,n,m):
 data=[]
 for i in range(n):
  for j in range(m):
   for u,v in [(0,0),(1,0),(1,1),(0,0),(1,1),(0,1)]:
    x,y=(i+u)/n,(j+v)/m
    data.append([*fn(x,y),x,y])
 return data
cube=[]
for i in range(3):
 for d in [-1,1]:
  cube+=grid(lambda x,y:[*np.roll([x-.5,y-.5,d*.5],i),*np.roll([0,0,d],i)],1,1)
box=mesh(cube)
def ball(u,v):
 x,y=2*pi*u,pi*(v-.5);a=[cos(x)*cos(y),sin(y),sin(x)*cos(y)];return [i*.5 for i in a]+a
orb=mesh(grid(ball,14,9))
skin=mesh(grid(lambda x,y:[x-.5,y-.5,.12-.34*((x-.5)**2+(y-.5)**2),1.6*x-.8,1.6*y-.8,1],20,20))
panel=mesh(grid(lambda x,y:[x-.5,y-.5,0,0,0,1],1,1))
def cyl(u,v):
 a=u*pi*2;return [.5*cos(a),v-.5,.5*sin(a),cos(a),0,sin(a)]
tube=mesh(grid(cyl,16,1))
imgdir=Path('/dev/shm/ep5')
sz=416
atlas=C.texture_array((sz,sz,670),4);atlas.use(0)
@lru_cache(None)
def portrait(file):
 im=Image.open(imgdir/(file+'.png')).convert('RGBA').resize((sz,sz),Image.Resampling.LANCZOS).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 i=portrait.cache_info().currsize
 atlas.write(im.tobytes(),viewport=(0,0,i,sz,sz,1));return i+1
@lru_cache(None)
def color(c):return tuple(x/255 for x in bytes.fromhex(c))
def obj(x,y,z,w,h,d,c,g=box,ang=0,yaw=0,k=0):
 a,b=cos(ang),sin(ang);j,l=cos(yaw),sin(yaw)
 if g==skin:k=portrait(c);c='ffffff'
 pool[g][2].append((w*a*j,w*b,-w*a*l,x,-h*b*j,h*a,h*b*l,y,d*l,0,d*j,z,*color(c),k))
def rod(x,y,z,X,Y,r,c='211924',k=0):
 obj((x+X)/2,(y+Y)/2,z,r,hypot(X-x,Y-y),r,c,tube,-atan2(X-x,Y-y),k=k)
def cam(x,y,z,X,Y):
 f=np.array([X-x,Y-y,-z]);f/=np.linalg.norm(f);s=np.cross(f,[0,1,0]);s/=np.linalg.norm(s);u=np.cross(s,f)
 m=np.eye(4);m[:3,:3]=[s,u,-f];m[:3,3]=-m[:3,:3]@[x,y,z]
 pr=np.array([[3.45,0,0,0],[0,1.940625,0,0],[0,0,-1.002,-.2],[0,0,-1,0]])
 p['vp'].write((pr@m).T.astype('f').copy())
tl=json.load(open('time.json'));starts=[j[0] for j in tl];mouth=np.load('mouth.npy')
def e(a,b,t):
 u=min(1,max(0,(t-a)/(b-a)));return u*u*(3-2*u)
gold='e5a34c';ink='201927';iv='fff3d4';red='9f2730';jet='152037';jade='35e9bb'
def dot(x,y,z,r,c,k=0):obj(x,y,z,r,r,r,c,orb,k=k)
def disk(x,y,z,r,c,k=-5):obj(x,y,z,r,r,.06,c,orb,k=k)
def ring(x,y,z,r,c=gold,k=-1,n=30):
 for j in range(n):
  a=2*pi*j/n;obj(x+r*cos(a),y+r*sin(a),z,.036,6.36*r/n,.045,c,box,a,k=k)
def shadow(x,z,r):
 for m,c in [(1,'464252'),(.74,'282333')]:obj(x,.009,z,.95*m*r,.018,.52*m*r,c,orb,k=-6)
def pal(x,y,z,w,h):
 for g in [-1,1]:
  X=x+g*w/2
  obj(X,y+h*.5,z,.18*w,h,.29*w,'494965')
  for v in [0,.12,.91,1]:
   obj(X,y+h*v,z,.26*w,.076*h,.36*w,'394562')
   obj(X,y+h*v+.04,z,.27*w,.022,.37*w,gold,k=-5)
 obj(x,y+h,z,w*1.63,.37,.47,'203751')
 obj(x,y+h+.21,z,1.73*w,.07,.53,gold,k=-5)
 for g in [-1,1]:obj(x+g*.71*w,y+h+.32,z,w*.49,.18,.49,'26354d',box,.29*g)
 obj(x,y+.53*h,z-.14,w*.86,h*.95,.24,'384662')
 for j in range(7):obj(x+(j-3)*w*.11,y+h*.48,z,.026,h*.76,.055,'172337')
 ring(x,y+h*.56,z+.13,.25*w);disk(x,y+h*.56,z+.11,.35*w,'172234')
def temple(t):
 for x in range(-12,13,3):
  obj(x,4,-7,.65,9,.65,red,tube)
  for y in [.24,4.5,6.3]:obj(x,y,-7,.81,.15,.81,gold,k=-5)
  obj(x,4,-7.6,2.65,7,.22,'331f34')
  for j in range(5):obj(x+j*.45-1,3,-7.4,.09,5,.16,'aa4d2d')
  obj(x,3,-7.1,1.22,1.22,.23,'f9ac32',box,.785,k=-5)
 for y in [5.8,6.4]:obj(0,y,-6.9,26,.32,.88,'a72e22')
 for g in [-1,1]:
  for j in range(4):
   X=g*3.52;Z=2-2*j
   obj(X,3,Z,.48,6,.48,'91212c',tube)
   for y in [.15,.48,4.6]:obj(X,y,Z,.6,.15,.61,gold,k=-5)
   obj(X-g*.6,4.1,Z,.49,.75,.49,'ff5126',orb,k=-1)
   obj(X-g*.6,4.6,Z,.03,.78,.03,gold)
   for h in [3.78,4.41]:obj(X-g*.6,h,Z,.4,.06,.4,gold,k=-5)
def tower(t,street):
 for j in range(17):
  X=(j-8)*2.13;h=5+3*sin(j*17)
  obj(X,h/2-1,-13,2,h+5,2,'3b6282')
  for n in range(7):obj(X,n*.74,-11.95,1.81,.24,.056,'ffcf80' if (n+j*3)%5==0 else '83aace',k=-1)
 for j in range(-6,7):
  obj(j*1.68,3,-5,.087,12,.19,ink)
  obj(j*1.68+.055,3,-4.98,.018,12,.23,gold,k=-5)
 for y in [.25,3.8,6.65]:obj(0,y,-5,25,.12,.19,jet)
 for g in [-1,1]:
  for j in range(7):obj(g*(3+j*.16),3,-3,.108,8,.19,'97572c')
  vase=g*2.48;obj(vase,.41,-2,.65,.79,.65,'403751',tube)
  for j in range(14):
   A=sin(j*6.67)
   obj(vase+.32*A,1.19,-2+.23*cos(j*17),.22,1+.4*cos(j),.17,'408b58' if j%2 else '87b63e',orb,-A*.72)
  for j in range(3):
   X=g*(1.9+.3*j)
   obj(X,5,-2,.024,3,.024,gold)
   dot(X,3.4+.32*j,-2,.26,'ffe2a7',-1)
 if street:
  obj(0,2.65,-4.49,5.5,6,.45,'183048')
  obj(0,1.94,-4.21,3.1,3.96,.21,'0b1422')
  for g in [-1,1]:
   X=g*(.74+1.43*e(451,453,t))
   obj(X,1.94,-4.06,1.48,3.88,.16,'ad8451',k=-5)
   obj(g*1.58,2,-3.81,.08,4,.18,gold,k=-1)
  obj(0,4.11,-3.9,3.23,.14,.18,gold,k=-1)
  for g in [-1,1]:
   X=g*3.85;Z=.25
   obj(X,.63,Z,2.31,.83,4.26,'1a202a',orb,k=-5)
   obj(X,.98,Z-.38,1.83,1,2.56,'233340',orb,k=-5)
   obj(X,.6,Z+1.96,1.04,.43,.12,ink)
   for j in range(-5,6):obj(X+j*.08,.6,Z+2.05,.028,.34,.04,'ccc7aa',k=-5)
   for q in [-1,1]:
    obj(X+q*.75,.7,Z+1.76,.39,.14,.23,iv,k=-1)
    for z in [-1.12,1.12]:obj(X+q*.94,.38,Z+z,.34,.78,.78,ink,orb)
 else:
  obj(0,.9,-2.29,3.58,.13,1.32,'483440')
  for g in [-1,1]:obj(g*1.27,.42,-2.3,.55,.84,1.01,jet)
  obj(.93,1.73,-2.46,1.36,1.23,.09,jet)
  obj(.93,1.73,-2.38,.07,1.06,.07,gold)
  for j in range(4):obj(-.14*j,1+j*.044,-2,.6,.04,.44,iv,yaw=.19*j)
  obj(-1.13,1.32,-2,.035,.84,.035,gold)
  obj(-1.13,1.77,-2,.65,.31,.49,'efa44a',k=-1)
def dragon(t,x,y,z,u):
 for j in range(46):
  a=j/45;X=x+1.47*sin(7*a+t*.85);Y=y+a*3.6;Z=z+.58*cos(a*7+t)
  dot(X,Y,Z,.15+a*.49,gold,-5)
  dot(X,Y+.21,Z,.1+a*.17,'ffcd51',-1)
  if j%3==0:obj(X,Y+.19,Z,.13,.47,.12,'ffa524',box,.62,k=-1)
 obj(X,Y,Z+.27,.91,.63,.83,gold,orb,k=-5)
 obj(X,Y-.17,Z+.72,.64,.37,.58,'fac355',orb,k=-5)
 for g in [-1,1]:
  rod(X+g*.24,Y+.11,Z,X+g*.49,Y+.71,.067,iv,-1)
  dot(X+g*.22,Y+.01,Z+.66,.136,red,-1)
  dot(X+g*.13,Y-.12,Z+.96,.073,ink)
  rod(X+g*.23,Y-.2,Z+.85,X+g*.88,Y+.09,.024,gold,-1)
def world(t,sc):
 global water,office,street
 water=sc in ('W','M','U','N','V','CRACK')
 office=sc in ('O','K','P','B','Q','F','H','Z','X','J','A','E')
 street=sc in ('S','D','L','BOW','S2','G','PALM','END')
 R=random.Random(37)
 sky=(.12,.49,.77) if water or office else (.24,.51,.77) if street and t<425 else (.16,.16,.31)
 p['sky'].value=sky;p['sun'].value=(1.05,.95,.88) if street or office else (1.1,.96,.78)
 obj(0,0,-22,100,62,.1,ink,panel,k=-4)
 obj(0,-.05,0,80,.1,80,'197b9f' if water else '876253' if not office and not street else '8094ae',k=-3 if water else -2)
 if water:
  dot(-4.7,5,-14,3,'fff1c1',-1)
  for j in range(23):obj(R.uniform(-19,19),0,-14+R.random(),6,R.uniform(2,5),3,'447492',orb)
  for j in range(9):
   X=(j-2)*3.73;Z=-4-.28*j
   if j<2:
    for k in range(13):obj(X+R.uniform(-1.7,1.7),.3,Z+R.uniform(-1,1),1,.78,.56,'404b63',box,k*.42)
   else:pal(X,.03,Z,2.1,4.7)
  if sc=='CRACK':
   for j in range(12):
    if t>536+j*.42:rod(.12*sin(j*4),4.72-j*.35,-4.38,.12*sin((j+1)*4),4.37-j*.35,.075,'ffbc51',-1)
 elif office or street:tower(t,street)
 else:temple(t)
 if sc=='Y' or sc=='BOW' or sc=='N' and t>301:dragon(t,0,.1,-1.85,1)
 if sc=='Y':
  for j in range(46):
   X=R.uniform(-4,4);Z=R.uniform(-5,-2)
   obj(X,.51,Z,.34,1.5+sin(t*6+j),.4,'ff7226' if j%2 else 'ffbf39',orb,.18*sin(t+j),k=-1)
  obj(0,1.23,-.6,1.68,2.52,.31,gold,k=-5)
  obj(0,1.23,-.41,1.17,2.42,.15,red)
 if not office:
  for j in range(58):
   dot(R.uniform(-3,3),(.49*t+j*1.388)%5,R.uniform(-3,1),.015+.014*sin(t+j),'ffca63',-1)
names=dict(G='Jun',S='Bea',I='Maya',L='Tala',D='Kiko',F='Ben',A='Rafi',B='Nico')
colors=dict(G='ece4d9',S='df5360',I='107577',L='e9903b',D='263a61',F='282135',A='602838',B='23293b')
def actor(id,x,z=0,y=0,scale=1,knee=0,pose='',walk=0,face=None):
 global t,i,sp,sc
 male=id not in 'SIL';g=1 if x<0 else -1;active=id==sp
 r=scale;b=.018*sin(t*3.2+x)+.038*abs(sin(walk)) if walk else .016*sin(t*3.2+x)
 L=.66-.54*knee;B=y+(L+b)*r
 if y<.5:shadow(x,z,r)
 def item(dx,dy,dz,w,h,d,c,m=box,a=0,k=0):
  obj(x+dx*r,B+dy*r,z+dz*r,w*r,h*r,d*r,c,m,a,k=k)
 for q in [-1,1]:
  fx=x+(.147*q+q*.19*sin(walk))*r
  fy=y+.058*r+max(0,.1*q*cos(walk))*r*bool(walk)
  rod(x+q*.112*r,B+.07*r,z,fx,fy,.052*r)
  obj(fx,fy,z,.228*r,.113*r,.19*r,ink,orb)
 robe=colors[id] if pose!='king' else '932533'
 item(0,.45,0,.57,.99,.42,robe,orb)
 item(0,.34,0,.524,.67,.367,robe)
 if not male or id=='D':
  item(0,.12,.01,.635,.52,.43,robe,orb)
  item(0,-.022,.02,.603,.063,.396,gold,k=-5)
 item(0,.24,.03,.562,.088,.39,jet)
 item(0,.24,.237,.119,.073,.05,gold,k=-5)
 for q in [-1,1]:
  item(.088*q,.718,.206,.052,.34,.026,gold if id in 'LD' or pose=='king' else jet,a=-q*.64)
 for j in range(3):item(0,.37+.086*j,.227,.029,.03,.02,gold,orb,k=-5)
 if id in 'GIL':item(0,.54,.254,.093,.12,.06,jade,orb,k=-1)
 tilt=.044*sin(2.6*t+x)+.045*sin(6*t)*active
 E='Focus'
 if id=='A':E='Panic' if sc in ('K','O','A','E') else 'Grit'
 if id=='I':E='Worried'
 if id=='G':
  if sc in ('U','W','Z','O'):E='Startled'
  if sc=='M':E='Worried' if i not in [32,47] else 'Cry'
  if sc=='V':E='Cry'
  if sc=='PALM':E='Startled'
  if sc=='END':E='Grit'
 if id=='S' or id=='F':E='Startled' if t>425 else 'Worried'
 if id=='L':E='Smile' if i in [48,49,50] else 'Worried'
 if id=='D' and t>527:E='Ready'
 if pose=='bow':tilt=-.18*g
 if pose=='avoid':tilt=-.47
 if (t+x*2)%3.41<.102:E='Blink'
 lip=mouth[min(55099,int(t*100)+2)] if active and pose!='bow' else 0
 head=face or names[id]
 dx=.27*e(343,344,t) if pose=='avoid' else 0
 obj(x+dx*r,B+(1.31-.15*(pose=='bow'))*r,z+.067*r,1.45*r,1.45*r,1.29*r,head+E+str(lip),skin,tilt,g*.31+.09*sin(t*2))
 if pose=='king' or id=='D':
  item(0,1.77,.115,.64,.11,.33,gold,k=-5)
  for j in [-1,0,1]:item(j*.22,1.89,.16,.11,.22-.065*abs(j),.13,gold,a=.785,k=-5)
  item(0,1.79,.32,.112,.121,.05,red,orb)
 if id=='D':
  item(0,1.041,.258,.284,.063,.06,'fff4cb',orb)
  item(0,.985,.249,.16,.19,.042,'dad5c4',orb)
 for q in [-1,1]:
  h=.34*q;v=.08+.049*sin(4*t+q)
  if walk:h+=q*.18*sin(walk);v+=.16*abs(sin(walk))
  if active and q==g:h=.55*q;v=.64+.16*sin(3*t)
  if pose=='hands':h=.35*q;v=.93+.05*sin(5*t)
  if pose=='pill' and q==1:
   f=e(67.4,69.5,t);h=.62-.62*f;v=.72+.53*f
   if t<69.56:
    for n in [-1,1]:item(h+n*.056,v+.102,.34,.085,.085,.083,'160e24',orb)
  if pose=='hit' and q==1:h=.51+.58*e(117,122,t);v=1.3
  if pose=='catch' and q==-1:h=-.51;v=1.27
  if pose=='touch' and q==1:h=.44+.73*e(294,298,t);v=.54+.91*e(294,298,t)
  if pose=='reach':h=-.75+.16*q;v=.79+.25*q
  if pose=='bow':h=.07*q;v=.65
  if pose=='give' and q==1:h=.78;v=.91
  if pose=='king' and q==1:
   h=.38;v=.5
   item(h,v+.46,.36,.105,1.37,.08,'130f20')
   item(h,v+.15,.37,.45,.06,.09,gold,k=-5)
  ex=.42*q+(h-.39*q)*.32;ey=(v+.69)*.5-.11
  rod(x+.239*q*r,B+.717*r,z+.128*r,x+ex*r,B+ey*r,.061*r,ink)
  rod(x+ex*r,B+ey*r,z+.129*r,x+h*r,B+v*r,.062*r,ink)
  item(h,v,.156,.133,.13,.14,ink,orb)
  if pose=='give' and q==1:
   item(h,v+.06,.23,.27,.29,.073,'a67852',orb)
   for j in range(-1,2):item(h+j*.064,v+.086,.28,.03,.098,.02,'ff1818',k=-1)
   ring(x+h*r,B+(v+.274)*r,z+.27*r,.093*r,gold,-5,18)
def render(u):
 global t,i,sp,sc
 t=u;i=max(0,bisect.bisect_right(starts,t)-1)
 a,d,sp,sc,_,txt,_=tl[i];l=t-a
 for _,_,ar in pool:ar.clear()
 world(t,sc)
 focus=(0,1.43,5.14);subjects={}
 def put(id,x,z=0,y=0,r=1,k=0,pose='',walk=0,face=None):
  actor(id,x,z,y,r,k,pose,walk,face);subjects[id]=(x,y+(1.75-.51*k)*r,3.27*r+z)
 tx=0
 if sc in ('T','C','R'):
  put('D',0,-.4)
  for j in range(9):
   g=1 if j%2 else -1;X=g*(1.15+.33*(j//2));Z=1.15-(j//2)*1.41
   if j==8:X=0;Z=-3.9
   if t<10:
    br=e(4+j*.34,5.63+j*.34,t)
    for k in range(6):obj(X+br*.5*sin(k),.23+k*.348*(1-br),Z+.27*br*cos(k),.52,.34,.48,'737586',box,br*k)
   up=e(10+j*.21,13.1+j*.21,t);lid=e(19+j*.39,20.86+j*.39,t)
   if up>0:
    obj(X,1.15-2.46*(1-up),Z,.99,2.42,.68,gold,k=-5)
    obj(X,1.15-2.46*(1-up),Z+.35,.86,2.26,.045,ink)
    obj(X+lid*.87,1.15-2.46*(1-up),Z+.47,.92,2.37,.145,'e6a336',yaw=lid*1.48,k=-5)
    if lid<.05:
     for u in [-1,1]:
      obj(X+u*.398,1.15-2.46*(1-up),Z+.56,.045,2.27,.04,'ffec83',k=-1)
      obj(X,1.15+u*.91-2.46*(1-up),Z+.56,.86,.07,.05,'8c391c')
     obj(X,1.15-2.46*(1-up),Z+.56,.48,.48,.05,'80301c',box,.785)
     disk(X,1.15-2.46*(1-up),Z+.61,.31,gold)
    if lid>.4:actor('D',X,Z+.47+lid*.62,0,.84,face=['Ben','Sol','Nico'][j%3])
  if i in [1,2,4]:focus=(0,1.05,8.55+1.25*sin(t*.79))
 elif office:
  fight=sc in ('F','H','Z','X','J','A')
  kneel=1-e(72.4,77,t)+e(388,390,t)
  if sc=='K':kneel-=.31*sin(l*pi/d)
  px=-.77;gx=.81
  if sc=='F':px-=1.53*sin(pi*l/d)
  if sc=='F' and i==20:px=-.77
  if sc in ('H','Z','X','J','A'):px=-.77-.55*(1-e(116.7,121,t))
  put('A',px,0,0,1,kneel,'pill' if sc=='P' else 'hit' if fight and sc!='F' else 'hands' if sc in ('B','Q') else '')
  put('G',gx,0,0,1,0,'avoid' if sc=='J' and t<346 else 'catch' if sc in ('J','A') else 'hands' if i in [7,8] else '')
  put('I',1.78,-1.17,0,.96,.68)
  if i in [7,10,12,14,17,21,24,57,63]:focus=subjects['G' if i in [7,24,57] else 'A']
  if sc in ('J','H','Z','X'):focus=(.06,1.79,4.77)
  if sc in ('B','Q','F','A'):
   for j in range(56):
    b=j*.58+t*(3 if sc!='A' else -5)
    rr=.64+(e(355,382,t)*1.7 if sc=='A' else .1)
    dot(px+rr*cos(b),.16+(j*.074+t*.7)%2.65,rr*sin(b),.04+.08*(j%4==0),'340f4c' if j%3 else 'c354ff',-1)
  if sc in ('A','J','B','Z','X','H','F'):
   v=min(t,122) if t<330 else 122+max(0,t-333)
   for j in range(45):
    X=sin(j*13.6)*2.38
    obj(X,(j*.38+v*.47)%3.76,-.52+cos(j)*1.24,.18 if j%4 else .28,.074 if j%4 else .345,.021,iv if j%4==0 else '88cce4',box,v*2+j,yaw=j,k=-5)
  if sc=='A':
   for j in range(36):
    b=j*.66-t*6;dot(.38+cos(b)*j*.029,1.91+sin(b)*j*.029,.44,.061,gold,-1)
 elif water:
  put('G',3.8 if sc=='CRACK' else .68-1.1*e(167,171,t) if sc=='U' else (3.8 if sc=='CRACK' else .68),0,0,1,0,'reach' if sc=='U' else '',t*11 if sc=='U' else 0)
  if sc!='CRACK' and (t>156 and t<322):
   put('L',-.69,-.1,.16+.046*sin(t*2),1-e(319,322,t)*.99,0,'touch' if sc=='N' else '')
  if sc=='W' and i==27:focus=(.12,2.24,10.75-5*e(144,159,t))
  if sc=='CRACK':focus=(0,2.48,.96)
  if sc=='V':focus=subjects['G']
  for j in range(2):
   rr=.24+(t*.45+j*.36)%1.1
   for n in range(34):
    w=n*2*pi/34;obj(.65+rr*cos(w),.025,rr*sin(w),.016,.008,.19*rr,'89dee9',yaw=-w,k=-1)
 elif sc=='Y':
  put('G',0,.35,.31,1,.8,'king');focus=(0,1.67,5.9+1.45*cos(l*.49))
 else:
  if sc in ['S','D']:
   put('S',-.56);put('B',.69,-.32)
   if sc=='D':
    put('F',1.85,2.24)
    for j in range(9):
     X=(j%3-1)*1.68;Z=-1-j//3*.99
     y=7*(1-e(432+j*.49,434+j*.49,t))
     if t<439:obj(X,y+3,Z,.09,7,.09,gold,k=-1)
     actor('D',X,Z,y,.84,face=['Kiko','Nico','Ben'][j%3])
    focus=(0,2.15,8.7)
    if i==70:focus=subjects['F']
  else:
   for j in range(9):
    X=(-1 if j%2 else 1)*(1.14+j*.087);Z=.8-j*.38
    if j==8:X=-.69;Z=.15
    if j!=8:actor('D',X*(1 if sc=='BOW' else 1.71),Z-1.35,0,.92,e(462.7+j*.09,464.5+j*.09,t),'bow' if t>463 else '',face=['Nico','Ben','Sol','Kiko'][j%4])
   put('D',-.69 if sc!='L' else -2.4,.15,0,1,e(462.74,464.03,t),'give' if sc=='PALM' else '')
   walk=e(451,456,t)
   put('G',.55,-3.21*(1-walk),0,1,0,'',t*9 if walk<1 else 0)
   put('I',1.72,-2.55)
   put('S',-2.87 if t>492 else -1.77+.51*e(458,462,t),1.18)
   if sc=='L':focus=(0,1.42,6)
   if sc=='BOW':focus=(0,1.5,8.46)
   if sc=='S2':focus=subjects['S'] if l<6 or l>14 else (0,1.6,8.4)
   if sc=='PALM':focus=(.09,1.24,1.78) if t>509 else (0,1.35,4.57)
 if sp in subjects and sc not in ('BOW','PALM') and not (sp=='L' and sc=='V'):
  focus=subjects[sp]
 if i==90:focus=subjects['G']
 X,Y,D=focus
 if D<3 and sc not in ['PALM','CRACK']:D+=.64
 Z=D+.18*cos(t*1.21)+.36*(1-e(0,1.07,l))
 eye=(X+.55*sin(t*.58),Y+.25*sin(t*.67)+(.98 if D>6 else -.08),Z)
 if sc in ('D','BOW') and sp=='-':eye=(X+.78*cos(t),4.8,Z)
 if sc=='S2' and t<476:eye=(X-.4,Y+.08,Z)
 if sc=='CRACK':eye=(0,2.48,1.6-1.38*e(535,542,t))
 if sc=='PALM' and t>509:eye=(.09,1.25,1.69)
 p['eye'].value=eye;p['tm'].value=t
 cam(*eye,X,Y)
 for buf,va,ar in pool:
  if ar:buf.write(np.array(ar,'f'))
 for flip,target in [(-1,mf),(1,fb)]:
  target.use();target.clear(.22,.44,.65);p['flip'].value=flip;p['res'].value=target.size
  if flip==1:mirror.use(1)
  for buf,va,ar in pool:
   if ar:va.render(instances=len(ar))
 return fb.read(components=3)
if len(sys.argv)>1:
 for s in sys.argv[1:]:Image.frombytes('RGB',(W,H),render(float(s))).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save('/dev/shm/ep'+s+'.jpg')
else:
 vf="vflip,subtitles=Final.srt:force_style='FontName=Open Sans ExtraBold,FontSize=11,Bold=1,PrimaryColour=&H004BE3FF,OutlineColour=&H00120D1F,Outline=0.94,MarginV=46,MarginL=12,MarginR=12,Shadow=0.28',fade=in:d=0.22,fade=out:st=549.7:d=.8".replace('d=.8','d=0.8')
 cmd=f'ffmpeg -v error -y -f rawvideo -s {W}x{H} -pix_fmt rgb24 -r 30 -i - -i Mix.m4a -vf'.split()+[vf]+'-threads 3 -c:v libx264 -preset veryfast -crf 18 -maxrate 6700k -bufsize 9600k -pix_fmt yuv420p -c:a copy -movflags +faststart /dev/shm/Gabriel-Ep05.mp4'.split()
 if os.getenv('TAIL'):
  vf=vf.replace('vflip,','vflip,setpts=PTS+16046,')+',setpts=PTS-16046'
  cmd=cmd[:cmd.index('Mix.m4a')-1]+['-vf',vf]+cmd[cmd.index('-threads'):-1]+['/dev/shm/tail.mp4']
 pipe=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for j in range(16046 if os.getenv('TAIL') else 0,16516):
  if j%300==0:print(j,flush=True)
  pipe.stdin.write(render(j/30))
 pipe.stdin.close();assert pipe.wait()==0
