from pathlib import Path
here=Path(__file__).resolve().parent
base=here.parents[1]
root=base/'CastV2'
src=(root/'source/build.py').read_text().split('styleID=int')[0]
exec(src.replace("root=pathlib.Path(__file__).resolve().parents[1]","").replace('s.frame_end=312','s.frame_end=312'))
from math import *
# Bring in the original bakery geometry, clearing the performance area.
with b.data.libraries.load(str(base/'Locations/Blender/Bakery.blend')) as (a,d):
 d.collections=[n for n in a.collections if n[:2] in ('00','12','18','20','22','28','31','34','40','42','45','48')]
for collection in d.collections:
 s.collection.children.link(collection)
 for ob in list(collection.objects):
  if ob.type=='CAMERA':b.data.objects.remove(ob,do_unlink=True);continue
  if collection.name.startswith('45'):ob.location.x+=2.42;ob.location.y+=.27
  if collection.name.startswith('48'):ob.location.y+=1.54
  if collection.name.startswith('40'):ob.location.x-=.77
s.camera=cam
def ease(t):t=min(1,max(0,t));return t*t*(3-2*t)
def w(f,a,b):return ease((f-a)/(b-a))
def seq(f,*ks):
 for (i,x),(j,y) in zip(ks,ks[1:]):
  if f<=j:return np.array(x)+(np.array(y)-x)*w(f,i,j)
 return np.array(ks[-1][1])
actors=[]
for styleID in (7,1,4):
 name=roster[styleID][0];coll(name);ac=Actor(name);actors.append(ac)
M,N,G=actors
coll('Flying pandesal')
bread=group('Pandesal')
ball(bread,(0,0,0),(.321,.226,.222),'d98530',.012,0,'Golden bread',36)
ball(bread,(0,0,-.088),(.299,.209,.157),'f0af57',.005,0,'Crust',30)
for j in (-1,0,1):
 a=ball(bread,(j*.137,-.158,.109),(.036,.035,.123),'ffdf9d',0,1,'Scoring')
 a.rotation_euler=(R(-44),R(19),0)
random.seed(9)
for _ in range(75):
 t=random.uniform(0,tau);v=random.uniform(-.53,1.37)
 ball(bread,(.318*cos(t)*cos(v),.224*sin(t)*cos(v),.222*sin(v)),random.uniform(.005,.015),random.choice(['ffc066','f8d380','a85320']),0,1,'Crumbs',8)
# Dynamic acting controls in local XZ coordinates
rest=(.34,1.39,.31,1.04);hip=(.47,1.37,.19,1.31);up=(.52,1.88,.63,2.31)
def limb(link,f,a,u,end):
 _,l,h,k,ss=link
 for o,p in zip((l,h,k),(a,u,end)):loc(o,f,p)
 a,u,end=map(Vector,(a,u,end));c=2*u-(a+end)*.5
 def pos(t):return (1-t)**2*a+2*t*(1-t)*c+t*t*end
 for j,ob in enumerate(ss):
  x=pos(j/12);v=pos((j+1)/12)-x
  loc(ob,f,x-v.normalized()*.005);rot(ob,f,0,degrees(atan2(v.x,v.z)))
  key(ob,'scale',f,(1,1,v.length+.01))
def body(A,f,x,y,z,lean,dip,roll,arms,legs,gaze):
 loc(A.root,f,(x,y,z))
 loc(A.torso,f,(0,0,.81+dip));rot(A.torso,f,0,lean);rot(A.head,f,0,roll-lean*.38)
 loc(A.look,f,(gaze[0],-.028,gaze[1]))
 for ix,j in enumerate([-1,1]):
  ex,ez,hx,hz=arms[ix]
  limb(A.arms[ix],f,(j*.19,-.048,.92),(j*ex,-.085,ez-.81),(j*hx,-.14,hz-.81))
  kx,kz,fx,fz=legs[ix]
  limb(A.legs[ix],f,(j*.102,.021,.87+dip),(j*kx,.023,kz),(j*fx,.019,fz))
def face(A,*keys):
 for f,name in keys:A.pose(f,name)
face(M,(1,'Delighted'),(15,'Wink'),(24,'Talk'),(29,'Round'),(33,'Delighted'),(38,'Talk'),(44,'Smug'),(109,'Focus'),(117,'Grit'),(125,'Shout'),(135,'Delighted'),(192,'Startled'),(230,'Laugh'))
face(N,(1,'Ready'),(54,'Smug'),(69,'Blink'),(72,'Smug'),(80,'Grit'),(94,'Focus'),(103,'Smug'),(148,'Startled'),(155,'Focus'),(173,'Grit'),(180,'Delighted'),(192,'Startled'),(201,'Panic'),(215,'Grit'),(223,'Startled'),(235,'Deadpan'),(291,'Panic'),(298,'Blink'),(302,'Deadpan'))
face(G,(1,'Focus'),(185,'Round'),(191,'Shout'),(201,'Grit'),(208,'Smile'),(226,'Grit'),(231,'Smile'),(236,'Clench'),(241,'Smile'),(246,'Clench'),(251,'Smile'),(258,'Blink'),(261,'SideEye'),(264,'Talk'),(267,'Round'),(270,'Talk'),(274,'SideEye'),(278,'Talk'),(282,'Round'),(286,'Smug'))
def flight(t):return 4*t*(1-t) if 0<t<1 else 0
def act(f):
 sway=sin(.153*f)
 # Maya flips the bun into her palm, then throws underhand
 a=seq(f,(1,(.49,1.4,.62,1.74)),(12,(.49,1.54,.59,1.97)),(22,(.43,1.28,.6,1.53)),(30,(.45,1.32,.61,1.68)),(49,(.48,1.39,.62,1.76)),(108,(.54,1.33,.65,1.67)),(120,(.34,1.16,.23,.91)),(126,(.65,1.52,.91,1.87)),(130,(.53,2.01,.54,2.52)),(144,(.45,1.61,.66,1.7)))
 lean,dip,roll=seq(f,(1,(-4,0,3)),(12,(-8,.06,-8)),(22,(7,-.14,9)),(31,(-4,0,3)),(47,(2,-.04,-6)),(110,(-3,0,2)),(120,(-14,-.24,-7)),(128,(14,.06,-11)),(139,(4,0,-6)))
 body(M,f,-.94,0,0,lean,dip+.017*sway,roll,[seq(f,(1,hip),(25,hip),(39,up),(49,hip),(115,hip),(127,(.54,1.44,.8,1.27))),a],[(.2-dip,.46,.226,.03),(.18-dip,.44,.19,.03)],(.028,.005))
 # Captain stretches, plants and springs, then lands empty handed
 u=flight((f-169)/47);fold=flight((f-211)/16)
 nx=2.32-.75*w(f,169,196)+.34*w(f,198,216)
 lean,nd,roll=seq(f,(1,(0,0,0)),(55,(0,0,-9)),(66,(-7,.03,3)),(74,(7,-.13,-4)),(83,(-13,-.1,-14)),(92,(13,-.08,15)),(101,(-4,.04,-8)),(111,(0,0,0)),(153,(-7,-.05,7)),(161,(-9,-.07,4)),(167,(15,-.39,9)),(171,(-6,.082,1)),(175,(-14,.04,3)),(190,(-8,0,-5)),(198,(4,0,7)),(213,(-12,0,-14)),(216,(-11,-.06,-7)),(219,(-19,-.43,11)),(225,(6,.026,10)),(229,(-1,-.115,2)),(234,(-5,-.1,-5)),(290,(-4,-.06,-4)),(300,(1,-.14,4)),(312,(0,-.09,1)))
 arms=[]
 for j in (-1,1):
  arms.append(seq(f,(1,hip),(65,hip),(73,(.49,1.41,.32,1.6)),(81,up),(89,(.47,1.91,.44,2.58)),(96,(.53,1.51,.43,1.96)),(104,hip),(147,hip),(157,(.49,1.52,.6,1.94)),(166,(.54,1.31,.75,1.18)),(178,(.43,2.07,.48,2.63)),(191,(.4,2.15,.38,2.83)),(202,(.59,1.93,.84,2.1)),(210,up),(219,(.55,1.25,.79,1.1)),(231,rest),(293,rest),(302,(.46,1.34,.57,1.42))))
 if 158<=f<=234:
  # Stagger the reach, then recoil as Luz cuts across.
  reach=flight((f-174)/23)
  arms[0]+=np.array([-.04,.065,-.163,.118])*reach
  arms[1]+=np.array([.05,-.055,.112,-.093])*reach
  arms[1]+=np.array([.036,.13,-.18,.306])*flight((f-192)/13)
  arms[0]+=np.array([.016,-.08,.04,-.21])*flight((f-213)/13)
 body(N,f,nx,.15,u*.95,lean,nd+.014*sway,roll,arms,[(.18-nd*.61+.16*u,.44+.23*u,.22+.13*u,.035+.43*u),(.15-nd*.77,.45+.014*u,.22+.51*u,.035+.21*u)],(-.026,.03 if f<200 else -.01))
 # Luz crosses in front of Nico
 t=max(0,min(1,(f-179)/47))
 gx=4.44-4.27*t;gz=flight(t)*1.55
 if 179<f<201:gx+=.28*flight((f-179)/22)
 if 201<=f<226:gx-=.22*flight((f-201)/25)
 gd=seq(f,(1,0),(176,-.25),(184,.04),(224,0),(226,-.18),(228,-.35),(232,.058),(237,-.06),(244,0),(250,-.09),(257,.03),(267,0),(275,.062),(281,0))
 gl=seq(f,(1,0),(184,-20),(197,-13),(201,-6),(209,14),(224,-14),(231,6),(237,0),(255,-3),(270,6),(286,-4))
 if 191<=f<=211:
  gl=gl+7*flight((f-200)/11)-5*flight((f-191)/9)
 if 263<=f<=287:
  gd=gd+.056*flight((f-263)/8)-.04*flight((f-273)/8)
  gl=gl+6*flight((f-268)/11)
 body(G,f,gx,-.72,gz,gl,gd,5*sin(.45*f) if f>222 else -3,[seq(f,(1,rest),(182,(.49,1.6,.86,1.62)),(200,(.55,1.67,.89,1.94)),(219,up),(232,hip)),seq(f,(1,rest),(181,(.45,1.51,.75,1.25)),(209,(.52,1.55,.91,1.56)),(220,up),(233,hip),(258,hip),(268,(.45,1.32,.74,1.67)),(280,(.48,1.53,.69,1.89)),(290,hip))],[(.156+.26*flight(t)-gd*.63,.39+.26*flight(t),.16+.21*flight(t),.03+.22*flight(t)),(.16-gd*.66,.43+.12*flight(t),.166+.45*flight(t),.03+.47*flight(t))],(.018 if f>250 else -.018,0))
 # Ballistic arc with slow time at the apex
 if f<=126:
  p=M.root.location+M.torso.location+M.torso.rotation_euler.to_matrix()@Vector((a[2],-.14,a[3]-.81))
  p.z+=.246+.433*flight((f-10)/12)
  if f==126:act.launch=p.copy()
 else:
  t=1-(1-min(1,(f-126)/75))**1.65
  p=act.launch.lerp(Vector((2.12,-.94,3.59)),t)
  p.z+=1.05*flight(t)
  if f>194:
   mouth=G.root.location+G.torso.location+G.torso.rotation_euler.to_matrix()@Vector((0,-.061,1.48))
   mouth.z-=.14;mouth.y-=.34
   p=p.lerp(mouth,w(f,194,201))
 loc(bread,f,p);rot(bread,f,6*sin(f*.22),-11+360*max(0,min(1,(f-10)/12)) if f<23 else 7*sin(f*.2)+560*w(f,126,197),0)
 scale(bread,f,1-w(f,197,201))
 return p.copy(),nx
for i in range(26):
 ob=ball(None,(0,0,0),random.uniform(.015,.034),random.choice(['ffcf75','d58636','f7b745']),0,1,'Crunch',8)
 start=random.randint(198,202);a=random.uniform(0,tau)
 v=Vector((cos(a)*random.uniform(.36,1.31),random.uniform(-.8,.3),sin(a)+.5))
 radius=ob.scale.x;scale(ob,start-1,0);scale(ob,start,radius);scale(ob,start+10,.75*radius);scale(ob,start+17,0)
 for k in range(18):
  t=k/15
  loc(ob,start+k,Vector((2.24,-1.07,3.73))+v*t-Vector((0,0,1.38*t*t)))
markers={1:'Bun macro',15:'Crane dive',51:'Whip to Nico',68:'Stretch orbit',96:'Smug',109:'Wind up',127:'Follow bread',149:'Look up',158:'Launch',173:'Air time',186:'Interception',196:'Bite',206:'Miss',217:'Landing',226:'Whip left',236:'Chew',260:'Coffee?',292:'Dolly zoom'}
def direct(f,p,nx):
 if f<15:
  eye=p+Vector((-.25+.034*f,-1.87-.026*f,.55-.04*f));t=p;size=1.55+.024*f;r=-13+1.33*f
 elif f<68:
  a=w(f,15,36);q=w(f,50,58)
  eye=(-1.88+1.36*a+1.31*q,-4.67+.95*a-.49*q,4.92-3.44*a-.36*q)
  t=(-.72+3.03*q+.09*sin(f*.18),0,1.48+.5*a+.1*q);size=4.56-1.14*a+.39*q-.45*w(f,58,67);r=7-7*a-10*flight((f-50)/8)
 elif f<96:
  a=(f-68)/28;eye=(.36+3.76*a,-3.76,.58+1.11*a);t=(2.31,0,1.49);size=4.44+.52*sin(a*pi);r=-7+14*a
 elif f<109:
  eye=(2.61,-2.21,2.17);t=(2.23,0,2.265);size=2.51-.84*w(f,96,104);r=-5
 elif f<127:
  a=w(f,109,126);eye=(-2.15+1.94*a,-3.52,1.36-.83*a);t=(-.92+.45*a,0,1.58+.34*a);size=3.55+.25*a;r=-8+17*a
 elif f<149:
  a=(f-127)/22;eye=p+Vector((1.1-1.6*a,-2.15,.64-1.44*a));t=p;size=1.62+.41*a;r=18-34*a
 elif f<158:
  eye=(1.67,-2.78,1.33);t=(2.21,.05,2.15);size=2.08-.21*w(f,149,158);r=7
 elif f<173:
  a=w(f,158,172);eye=(2.69,-4.19,.5);t=(2.39,.1,1.34+.54*w(f,165,173));size=3.99+.35*a;r=-7+9*a
 elif f<196:
  a=(f-173)/23;eye=(.27+2.59*a,-4.56,1.01+1.24*a);t=(1.79+.44*w(f,184,196),-.18,2.66+.57*w(f,173,192));size=5.04-.85*a;r=7-13*a
 elif f<206:
  eye=(2.07,-3.37,3.69);t=(p.x,-.97,3.695);size=2.38-.71*w(f,196,201)+.12*flight((f-201)/5);r=-5+10*flight((f-198)/6)
 elif f<217:
  a=w(f,206,216);eye=(5.25,-3.18,2.61);t=(nx+1.48*sin(N.torso.rotation_euler.y),.1,N.root.location.z+N.torso.location.z+1.28);size=2.42+.47*a;r=11-11*a
 elif f<236:
  a=w(f,224,231);eye=(1.16,-4.61,.68);t=(1.81-1.61*a,-.69*a,1.43+.43*a);size=3.91-.51*a;r=-7*flight((f-224)/7)
 elif f<260:
  a=(f-236)/24;eye=(-.47+1.07*a,-3.41,2.42);t=(.178,-.79,2.21);size=2.37-.55*a;r=-3+6*a
 elif f<292:
  a=w(f,260,289);eye=(1.22-.96*a,-4.51,1.33+.54*a);t=(.31,-.74,1.88+.4*a);size=3.54-1.38*a;r=-5+7*a
 else:
  a=w(f,292,307);eye=(2.08,-1.62-2.58*a,2.27);t=(1.92,.07,2.16);size=1.88+.25*a;r=4-4*a
 if f in markers:s.timeline_markers.new(markers[f],frame=f)
 shake=sum(.06*exp(-.28*(f-k))*sin((f-k)*2.1) for k in (127,200,217,226) if f>=k)
 eye=Vector(eye);eye.z+=shake
 shot(f,eye,t,size,r+shake*25)
 cam['focus']=(eye-Vector(t)).length;cam.keyframe_insert(data_path='["focus"]',frame=f)
 for ac in actors:
  v=eye-ac.root.location
  ang=atan2(v.x,-v.y)
  if ac==M and f<=126:ang=0
  rot(ac.root,f,0,0,degrees(ang)*.97)
for f in range(1,313):direct(f,*act(f))
for a in b.data.actions:
 for l in a.layers:
  for st in l.strips:
   for bag in st.channelbags:
    for fc in bag.fcurves:
     for pt in fc.keyframe_points:pt.interpolation='CONSTANT' if a.name.startswith('Face /') else 'LINEAR'
root=here
save('Salo.blend')
