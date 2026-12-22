import moderngl as gl,numpy as np,sys,json,subprocess,wave,random,os
from math import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
C=gl.create_standalone_context(backend='egl')
W,H=960,540
fb=C.simple_framebuffer((W,H));fb.use();C.enable(gl.DEPTH_TEST)
p=C.program(vertex_shader="""#version 330
uniform mat4 vp,M;
in vec3 pos;in vec3 norm;in vec2 uv;
out vec3 N,P;out vec2 U;
void main(){P=(M*vec4(pos,1)).xyz;N=normalize(mat3(M)*norm);U=uv;gl_Position=vp*vec4(P,1);}""",fragment_shader="""#version 330
uniform sampler2D tex;uniform vec3 col;uniform float mode,night;
in vec3 N,P;in vec2 U;out vec4 frag;
void main(){
vec3 n=normalize(N);float a=max(0,dot(n,normalize(vec3(-.66,.72,.58))));
vec3 v=col;float light=.65+.43*a;
if(mode>0.5){vec4 t=texture(tex,U);if(t.a<.47)discard;v=t.rgb;light=.86+.18*a;
v+=vec3(.18,.14,.12)*pow(max(0,dot(n,normalize(vec3(-.3,.45,1)))),23);}
if(mode<-.5)light=1.32;
if(mode< -1.5) light=.82+.22*U.y;
if(mode==0.) light*=.975+.025*sin(P.y*93.+sin(P.x*4.+P.z*2.)*3.);
vec3 c=v*light*mix(vec3(1.06,1.,.98),vec3(.74,.8,.99),night*(mode<-.5?0.:mode>.5?.3:1.));
vec2 q=gl_FragCoord.xy/vec2(960.,540.)-.5;
frag=vec4(c*(1.-dot(q,q)*.52),1);}""")
def mesh(data):return C.vertex_array(p,[(C.buffer(np.array(data,'f')),'3f 3f 2f','pos','norm','uv')])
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
@lru_cache(None)
def texture(f):
 im=Image.open(f+'.png').convert('RGBA').transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 o=C.texture(im.size,4,im.tobytes());o.build_mipmaps();return o
@lru_cache(None)
def color(c):return tuple(x/255 for x in bytes.fromhex(c))
def obj(x,y,z,w,h,d,c,g=box,ang=0,yaw=0,mode=0):
 a,b=cos(ang),sin(ang);j,k=cos(yaw),sin(yaw)
 p['M'].write(np.array([[w*a*j,w*b,-w*a*k,0],[-h*b*j,h*a,h*b*k,0],[d*k,0,d*j,0],[x,y,z,1]],'f'))
 if g==skin:texture(c).use();mode=1
 else:p['col'].value=color(c)
 p['mode'].value=mode;g.render()
def rod(x,y,z,X,Y,r,c='241e29'):
 obj((x+X)/2,(y+Y)/2,z,r,hypot(X-x,Y-y),r,c,box,-atan2(X-x,Y-y))
def cam(x,y,z,X,Y):
 f=np.array([X-x,Y-y,-z]);f/=np.linalg.norm(f);s=np.cross(f,[0,1,0]);s/=np.linalg.norm(s);u=np.cross(s,f)
 m=np.eye(4);m[:3,:3]=[s,u,-f];m[:3,3]=-m[:3,:3]@[x,y,z]
 pr=np.array([[1.72,0,0,0],[0,3.058,0,0],[0,0,-1.002,-.2],[0,0,-1,0]])
 p['vp'].write((pr@m).T.astype('f').copy())
tl=json.load(open('time.json'));starts=[i[0] for i in tl]
w=wave.open('voice.wav');amp=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f')/32768
def scene(t):
 i=max(0,np.searchsorted(starts,t)-1)
 start,d,s,sc,em,line,src=tl[i];a=t-start
 if sc=='stall' and t>189:sc='clinic'
 if sc=='bus' and 221<t<225:sc='lobby'
 if sc=='memory' and 441<t<447:sc='tv'
 if sc=='past' and 494<t<502:sc='tv'
 if sc=='past' and 510<t<514:sc='letter'
 if sc=='past' and 528<t<535:sc='bag'
 night=sc in ['night','grave','wake','room','party','table','memory','letter','call'] or sc=='cake' and t>140
 p['night'].value=float(night);fb.clear(.19,.28,.39)
 both=sc in ['tv','lobby','bag']
 female=sc in ['stall','home','cake','clinic','night','bus','past','memory']
 child=sc=='tv'
 x=(-.72 if s=='e' else .72) if both else (-.64 if sc in ['grave','wake','cake','letter','table','office','night'] else .15)
 focus=x if s!='n' or not both else 0
 wide=(both and (s=='n' or i%3==0)) or sc in ['wake','grave','table','cake','letter','office'] and i%2==0
 u=(a%5)/5;v=u*u*(3-2*u);dist=(5.65 if wide else 3.45)+.64*cos(t*.69)
 if child and s=='m':dist-=.24
 if t>595:dist+=.5*(t-595)
 if sc=='cake':dist=max(dist,4.85)
 if sc=='table':Y=1.37
 Y=(1.47 if wide else 1.94)+.07*sin(.6*t)
 if child and s=='m':Y-=.49
 if not wide:Y+=.15
 cam(focus+.74*sin(t*.39),Y+.25+.29*cos(t*.38),dist,focus*(.45 if wide else .93),Y)
 brown='754731';ink='332431';gold='e6ae52';iv='ffe2b0'
 outside=sc in ['grave','beach','stall','lobby']
 city=sc in ['office','lobby','party','bus']
 obj(0,2,-10,40,20,.1,'293452' if night else ('86cbea' if city else 'f4c682'),mode=-2)
 obj(0,-.09,-2,40,.18,26,'526456' if sc=='grave' else 'd9ac75' if sc=='beach' else 'a57856' if not city else '657488')
 R=random.Random(52)
 if city:
  for j in range(13):
   X=j*1.38-8;h=R.uniform(2,7)
   obj(X,h/2,-7,1.32,h,1,R.choice(['456580','7d95ad','55798e']))
   for k in range(1,9):
    if .64*k<h:obj(X,.64*k,-6.48,1.07,.25,.05,R.choice(['ffbf64','ffeac1']) if night else 'b0d8e9',mode=-1)
  for j in range(-5,6):obj(j*1.42,2,-2.9,.085,6,.15,ink)
  for y in [.46,3.2]:obj(0,y,-2.9,20,.1,.2,ink)
 elif outside:
  obj(-4,4,-8,1.6,1.6,1,'fff7be',orb,mode=-1)
  for j in range(15):
   X=R.uniform(-10,10);Z=R.uniform(-7,-3)
   obj(X,.5,Z-1,6,R.uniform(2,5),2,'4d7270' if night else '719977',orb)
   if sc!='beach':
    obj(X,1.55,Z,.25,3.1,.27,brown)
    obj(X,3,Z,2.4,2.6,2,R.choice(['386252','5c864b','2b5449']),orb)
  if sc=='beach':obj(0,.18,-5,22,.2,7,'3899bd')
 else:
  wall='bb875f' if not night else '644557'
  if sc=='clinic':wall='94c3c2'
  obj(0,2,-3.6,22,8,.1,wall)
  for j in range(-14,15):obj(j*.54,2,-3.5,.018,7,.025,'65413a' if sc!='clinic' else 'e5efe9')
  for h in [.2,1.15,3.48]:obj(0,h,-3.4,20,.09,.1,brown)
  obj(-1.85,2.23,-3.29,2.65,2,.15,ink);obj(-1.85,2.23,-3.2,2.48,1.83,.07,'203455' if night else 'ffda9c',mode=-1)
  for j in range(5):obj(-3+j*.57,2.23,-3.1,.046,1.89,.06,brown)
  obj(-1.85,2.23,-3.08,2.52,.055,.04,brown)
  for j in [-1,1]:
   for k in range(4):obj(-1.85+j*(1.24-.119*k),2.22,-3+k*.015,.19,2.3,.13,'985046' if k%2 else 'ba6851')
  obj(1.6,.55,-2.45,2.6,1.1,.67,brown)
  for j in range(3):
   obj(1.6,.22+j*.32,-2.08,2.41,.29,.08,'a76035');obj(1.6,.22+j*.32,-2,.09,.07,.08,gold,orb)
  obj(1.9,1.53,-2.4,.08,.84,.08,gold);obj(1.9,1.98,-2.4,.72,.54,.72,'ffb55d',mode=-1)
  obj(.81,2.48,-3.32,1.16,1.32,.13,gold);obj(.81,2.48,-3.21,1.04,1.2,.12,iv)
  obj(.81,2.5,-3.1,.91,.91,.1,'RafiSmile',skin)
  if sc=='clinic':
   for w,h in [(.23,.7),(.7,.23)]:obj(-1,2.6,-1.9,w,h,.1,'d52b3c')
 for j in range(-8,9):obj(j*.62,.001,0,.009,.005,12,'493846')
 if sc=='grave':
  for X,Z in [(1,-.12),(-2.6,-2),(3.1,-2)]:
   obj(X,.17,Z,1.45,.34,1,'7f8791');obj(X,.76,Z,1.12,1.2,.44,'b1b8bf');obj(X,1.3,Z,1.12,.82,.44,'b1b8bf',orb)
   obj(X,1.13,Z+.24,.13,.59,.055,'594c43');obj(X,1.21,Z+.24,.44,.1,.06,'594c43')
   for j in range(12):obj(X+R.uniform(-.42,.42),.4+R.random()*.18,Z+.42,.15,.1,.13,R.choice(['faf2dc','f28e61','ecb743']),orb)
  for j in range(78):
   xx=R.uniform(-4,4);yy=(R.random()*5-5.8*t)%5
   obj(xx,yy,R.uniform(-2,1),.004,.13,.005,'afc2cd',box,-.12)
 if sc=='bus':
  for j in [-2,-.6,.8,2.2]:obj(j,1,-.85,1.32,1.85,.4,'435074');obj(j,1.9,-.82,1.23,.35,.42,'b9c2be')
 if sc=='tv':
  obj(0,1.41,-1.6,1.2,.93,.62,ink);obj(0,1.41,-1.26,1.06,.75,.08,'78bad6',mode=-1)
  for j in range(3):obj(-.29+.29*j,1.2,-1.18,.47,.4+.14*(j%2),.13,'538a5a',orb)
  obj(0,.5,-1.6,1.46,.97,.63,brown)
 if sc=='stall':
  for j in range(-6,7):obj(j*.44,3.08,0,.44,.36,2,iv if j%2 else 'b74129')
  for j in [-1,1]:obj(2.18*j,1.5,0,.09,3,.09,brown)
 def actor(name,X,K,active,dir):
  E=em if active else 'Worried' if sc=='lobby' else 'Smile'
  if E=='Sigh':E='Worried'
  if sc=='lobby' and not active and name=='Rafi':E='SideEye'
  quiet=s=='n' or sc in ['past','memory','letter'] or not active
  A=int(t*44100)
  val=np.abs(amp[A:A+1800]).mean()
  if (t+X)%3.64<.115 and E not in ['Cry','Sigh']:E='Blink'
  elif not quiet and val>.043 and int(t*8)%3!=0:E+=('1' if val<.105 else '2')
  yaw=dir*.32+.12*sin(t*1.53)
  b=.022*sin(t*3.5)+(.025*sin(t*8) if active else 0)
  obj(X,.017,0,K*1.03,.022,K*.63,'392f33',orb)
  for g in [-1,1]:
   rod(X+g*.11*K,.92*K,0,X+g*.15*K,.04,.041*K)
   obj(X+g*.17*K,.05,0,.19*K,.1*K,.15*K,'241e29',orb)
  obj(X,(1.29+b)*K,0,1.28*K,1.28*K,K,'Kid' if K<1 else name,skin,.018*sin(t*2),yaw)
  obj(X+.022*sin(t*2),(2.24+b)*K,.06,1.3*K,1.3*K,K,name+E,skin,.055*sin(t*1.7)+(-.11 if E=='Cry' else 0),yaw)
  for g in [-1,1]:
   phone=sc in ['office','night','party','home','cake','call','clinic','beach'] and g==-1
   on=g==dir and active
   xx=.36;yy=.94+b
   if phone:xx=.42;yy=2.08+b
   elif sc in ['room','letter','grave','table','memory']:xx=.15;yy=1.23+b
   elif on and sc not in ['grave','wake','night']:xx=.68+.08*sin(4*t);yy=1.45+.23*sin(t*3.7)
   if sc=='lobby' and name=='Luz' and g==1 and 289<t<296:xx=1.31;yy=1.73+b
   ex=X+g*K*(.47 if phone else xx*.6+.19);ey=K*(1.54 if phone else 1.14+max(0,yy-1)*.31)
   hx=X+g*xx*K;hy=K*yy
   rod(X+g*.2*K,K*1.62,.23,ex,ey,.043*K);rod(ex,ey,.23,hx,hy,.043*K)
   if phone:obj(hx,hy,.29,.154,.33,.069,'171b28',box,.17)
   obj(hx,hy,.34,.123*K,.13*K,.12*K,'241e29',orb)
  if sc in ['grave','room','letter','memory']:
   obj(X,1.31,.31,.32,.23,.045,iv if sc in ['grave','letter'] else ink,box,.11)
 if both:
  actor('Luz',-.72,1,s!='m',1);actor('Rafi',.72,.71 if child else 1,s=='m',-1)
 else:actor('Luz' if female else 'Rafi',x,1,True,1)
 if sc in ['cake','table','stall','letter','party','office','wake','past']:
  obj(0,.85,.57,4.3,.14,1.13,'7d4227')
  for X in [-1.65,1.65]:obj(X,.4,.57,.17,.84,.15,brown)
  if sc=='office':
   obj(.23,1.26,.57,1.09,.72,.055,'404551');obj(.23,1.26,.62,.12,.12,.03,iv,orb)
  elif sc=='wake':
   for j in range(4):obj(.63,1+j*.16,.78,2.4+.13*(j%2),.18,.91,iv if j!=1 else gold)
   for j in range(13):obj(.72+R.uniform(-1,1),1.66,.85,.18,.13,.16,'fff6d5',orb)
  elif sc in ['past','letter']:
   for j in range(16):obj(.48+R.uniform(-.31,.46),.96,.8+R.random()*.22,.12,.054,.12,gold,orb)
   obj(.11,.96,.68,.67,.045,.43,iv)
  else:
   for X in [-.72,.72]:
    obj(X,.95,.66,.71,.091,.66,'fff1cb',orb)
    if sc=='stall':
     for j in range(6):obj(X+R.uniform(-.25,.25),1.05+R.random()*.1,.69,.21,.13,.19,'dfa63b',orb)
   if sc=='cake':
    for j in range(4):obj(.45,1.03+.084*j,.66,.68,.091,.56,iv if j%2 else 'c75857')
    obj(.45,1.45,.66,.045,.33,.05,'f7814a')
    if t<172:obj(.45,1.67,.66,.093,.16+.035*sin(17*t),.08,'ffbf45',orb,mode=-1)
   if sc=='table':
    for j in [1.12,1.39,1.66]:obj(.72,j,-.12,.81,.096,.12,brown)
    for X in [.34,1.1]:obj(X,1.08,-.12,.085,1.32,.09,brown)
 return fb.read(components=3)
if len(sys.argv)>1:
 for t in sys.argv[1:]:Image.frombytes('RGB',(W,H),scene(float(t))).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save('/dev/shm/test'+t+'.jpg')
else:
 pipe=subprocess.Popen('ffmpeg -v error -y -f rawvideo -s 960x540 -pix_fmt rgb24 -r 12 -i - -vf vflip -threads 3 -preset veryfast -crf 17 -pix_fmt yuv420p /dev/shm/mama.mp4'.split(),stdin=subprocess.PIPE)
 for i in range(7200):
  if i%360==0:print(i,flush=True)
  pipe.stdin.write(scene(i/12))
 pipe.stdin.close();assert pipe.wait()==0
