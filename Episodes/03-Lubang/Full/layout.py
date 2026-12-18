from pathlib import Path
here=Path(__file__).resolve().parent
wh=here.parent/'Wharf'
base=(wh/'layout.py').read_text().split('actors=[]\nfor styleID')[0]
base=base.replace("(here/'scenery.py').read_text()","(here/'sets.py').read_text()").replace("lady=n==7","lady=n in (7,4)")
exec(base)
env.update(here=wh)
exec((wh/'scenery.py').read_text(),env)
s.frame_end=1350
people=[]
for styleID,name in [(7,'Lina'),(1,'Tomas'),(4,'Lina 1974'),(5,'Tomas 1974')]:
 coll(name);ac=Actor(name);people.append(ac)
 for leg in ac.legs:group('Foot contact',leg[3])
L,T,A,B=people
coll('Letters')
letter=group('Courier letter')
box(letter,(0,0,0),(.512,.018,.337),'f3dbac',.008)
pen(letter,[(-253,159),(0,-16),(254,159)],14,8,'8b5a37',bend=False)
disc(letter,0,-20,43,43,16,'a4361e')
paperNote=group('Notice')
box(paperNote,(0,0,0),(.67,.015,.84),'fbeabe',.006)
txt(paperNote,(0,-.014,.24),'WAR OVER',.101,'612622')
txt(paperNote,(0,-.014,.12),'1 9 4 5',.063,'ab3923')
for i in range(8):box(paperNote,(0,-.013,.044-.048*i),(.49,.004,.011),'94552e')
# Expose each set with stepped animation, holding the same local transforms within a shot.
state={}
def show(o,f,on):
 if state.get(o)==on:return
 if f>1:scale(o,f-1,0 if on else 1)
 scale(o,f,1 if on else 0);state[o]=on
def cue(A,*timed):
 face(A,*[(1+round(t*30),e) for t,e in timed])
cue(L,(0,'Focus'),(.54,'Blink'),(.66,'Startled'),(1.3,'Shout'),(2.1,'Worried'),(2.56,'Round'),(4.2,'Worried'),(16,'Focus'),(17.51,'Round'),(18.23,'Blink'),(18.35,'Startled'),(18.88,'Smile'),(19.34,'Delighted'),(19.9,'SideEye'),(20.24,'Worried'),(26,'Worried'),(27.56,'Shout'),(28.09,'Focus'))
cue(T,(0,'Ready'),(.74,'Focus'),(1.64,'Startled'),(2.34,'Grit'),(3.16,'Worried'),(5.45,'Focus'),(5.91,'Blink'),(6.05,'Round'),(6.4,'Worried'),(16.55,'Focus'),(17.87,'Startled'),(18.57,'Delighted'),(19.29,'Laugh'),(19.89,'Blink'),(20,'Round'),(26,'Focus'),(27.75,'Worried'))
cue(A,(0,'Focus'),(30.45,'Blink'),(30.62,'Round'),(31.1,'Startled'),(31.61,'Talk'),(32.2,'Worried'),(34.51,'Focus'),(35.34,'Round'),(36.3,'Focus'),(38.74,'Blink'),(38.9,'Worried'),(39.49,'Round'),(40.29,'Smile'),(41.12,'Blink'),(41.29,'Worried'),(43.6,'Smile'))
cue(B,(0,'Ready'),(30.54,'Focus'),(31.38,'Round'),(32.06,'Talk'),(32.69,'Focus'),(33.14,'Worried'),(34.21,'Grit'),(34.93,'Startled'),(35.76,'Talk'),(36.37,'Focus'),(37.42,'Worried'),(39.24,'Blink'),(39.4,'Smile'),(40.65,'Worried'),(42.34,'Focus'),(43.94,'Smile'))
def perform(f):
 t=(f-1)/30
 p={};stage=[]
 def place(n,x=0,y=0,z=0,rx=0,ry=0,rz=0):
  p[n]=((x,y,z),(rx,ry,rz))
 def player(ac,x,y,lean,dip,tilt,l,r,gaze=(0,0),height=0,step=0):
  stage.append(ac)
  body(ac,f,x,y,height,lean,dip+.018*sin(6*t+(1 if ac in (T,B) else 0)),tilt,[l,r],[(.177-dip*.6,.45+.08*abs(step),.185+.195*step,.023+.18*max(0,step)),(.156-dip*.7,.42+.1*abs(step),.186-.185*step,.023+.18*max(0,-step))],gaze)
 def camera(e,aim,h,r=0):
  nonlocal eye,at,size,bank
  eye=Vector(e);at=Vector(aim);size=h;bank=r
 eye=at=size=bank=None
 def a(x,y):return w(t,x,y)
 def pulse(x,y):return sin(pi*min(1,max(0,(t-x)/(y-x))))**2
 def tween(*k):return seq(t,*k)
 def hand(ac,side):
  return ac.root.location+ac.root.rotation_euler.to_matrix()@(ac.torso.location+ac.torso.rotation_euler.to_matrix()@ac.arms[side][3].location)
 def desk():
  place('Station');place('Desk')
 def pier():
  place('Wharf');place('Banca',.15+.17*sin(t),7.36+.17*cos(t),-.816+.028*sin(t*2.5),1.45*sin(t*3),cos(t*2.5),-12+2*sin(t))
 letterOn=None;postcard=False
 if t<2.86:
  place('Trail');place('Helmet',0,-.42,.018,0,0,-9)
  v=a(.2,1.7);k=pulse(.47,1.28)
  player(L,-1.37+.58*v,1.51-1.24*v,5+6*k,-.23*k- .09*v,6+10*v,hip,tween((0,rest),(.7,up),(1.56,(.54,1.23,.69,.99)),(2.68,(.52,1.32,.61,1.09))),(.032,-.044),step=sin(t*12)*pulse(.1,1.93))
  player(T,1.55-.71*v,2.2-1.75*v,-4-4*v,-.14*v,-11,tween((0,hip),(1.22,rest),(2.1,(.42,1.26,.62,.91))),hip,(-.035,-.041),step=sin(t*11)*pulse(.21,2.23))
  if t<1.27:
   u=a(-.12,1.28);camera((2.25-2.62*u,-5.2+2.93*u,7.8-7.17*u),(0,-.39,.67-.397*u),10.8-9.21*u,-9+11*u)
  else:
   u=a(1.24,2.79);camera((-.45+1.55*u,-2.25-2.96*u,.66+.67*u),(0,-.4+.73*u,.29+1.04*u),1.61+4.31*u,2-5*u)
 elif t<5.46:
  desk();place('Watch',.02,-.16,.796);place('Minute',.02,-.16,.796,0,0,-t*744);place('Hour',.02,-.16,.796,0,0,-t*64)
  place('Folder',-.61,.5,.796,0,0,4);place('Helmet',.82,.38,.804)
  u=a(2.82,4.05);v=a(4.68,5.55)
  camera((1.02*(1-u)-.5*v,-1.48+1.23*u-.56*v,3.7-1.82*u+1.15*v),(.01,-.16,.86),3.74-2.37*u+1.92*v,-22+44*a(2.86,5.46))
 elif t<9.8:
  desk();place('Folder',0,-.18,.81,0,0,-3);place('Radio',.1,.702,.79)
  player(T,.32,1.06,4-12*a(5.6,6.41),-.16*a(5.54,6.81),8, tween((5.4,hip),(5.83,(.46,1.68,.49,1.84)),(6.48,(.37,1.33,.39,1.05))),hip,(-.025,-.048))
  if t<7.09:
   u=a(5.75,7.08);camera((1.13-.89*u,-4.22+3.73*u,1.66+1.18*u),(.23+.19*u,.61-.73*u,1.78-.925*u),4.44-3.21*u,5-8*u)
  else:
   u=a(7.06,8.86);v=a(9.26,9.95);camera((.24-.67*u,-.49+.24*u,2.84-.48*u+1.85*v),(.42-.835*u,-.12-.04*u,.855),1.23+.17*u+2.83*v,-3+6*u)
 elif t<12.56 or 20.56<=t<26.16:
  return
 elif t<16.72:
  desk();place('Order',-.19,-.17,.822,0,0,5);place('Helmet',.54,.22,.812,0,0,-17)
  place('Watch',-.91,.04,.809);place('Minute',-.91,.04,.809,0,0,50);place('Hour',-.91,.04,.809,0,0,-128)
  player(L,-.44,1.23,5+6*a(15,16.3),-.12,6,hip,tween((15.39,rest),(16.12,(.51,1.42,.72,1.19)),(16.69,(.53,1.69,.43,1.84))),(.02,-.035))
  if t<15.37:
   u=a(12.42,13.97);v=a(14,15.38)
   camera((-1.95+1.83*u,-2.35+2.08*u,4.6-2.12*u),(-.18,.03+.09*v,.846),5.67-3.56*u-.68*v,-11+12*u+5*v)
  else:
   u=a(15.26,16.57);camera((1.43-2.48*u,-1.92-1.69*u,1.11+.87*u),(.5-.82*u,.06+.64*u,1.057+.62*u),1.44+2.36*u,4-9*u)
 elif t<20.56:
  desk();place('Radio',0,-.468,.793);place('Receiver',.12+.21*a(16.84,17.66),-.804,1.25)
  q=pulse(18.63,19.62)
  player(L,-.71,.71,8-13*q,-.13*pulse(17.25,18.42),5-14*q,tween((17,hip),(18.75,rest),(19.27,up),(20.25,hip)),tween((16,rest),(17.3,(.4,1.32,.56,1.14)),(18.3,hip),(19.21,up),(20.4,rest)),(.031,-.015),.18*q)
  player(T,.74,.79,-10+15*q,-.18*pulse(18.2,18.61),-9+18*q,tween((16,rest),(18,hip),(18.98,up),(20,rest)),tween((17,hip),(19.02,up),(20.32,hip)),(-.034,-.021),.38*pulse(18.51,19.38))
  if t<17.77:
   u=a(16.62,17.77);camera((-.97+1.32*u,-2.54+.59*u,1.43-.14*u),(.21,-.775,1.19),2.23-.87*u,6-9*u)
  else:
   u=a(17.72,18.71);v=a(19.66,20.63)
   camera((.31-1.39*u+.62*v,-1.94-2.98*u+1.64*v,1.23+1.16*u),(.21-.21*u-.46*v,-.79+1.21*u+.21*v,1.19+.56*u+.47*v),1.36+4.06*u-2.03*v,-3+6*u-5*v)
 elif t<30.23:
  place('Trail');postcard=True
  u=a(26.64,28.55);v=a(28.5,30.2)
  player(L,-.58-1.02*u,1.33-.98*u,6+8*u,-.06,12,hip,tween((26,rest),(27.6,up),(28.6,(.45,1.69,.71,1.84))),(.035,.024),step=sin(t*12)*pulse(26.4,28.9))
  player(T,.94+.49*u,1.72-1.14*u,-5-8*u,-.08,-9,tween((26,rest),(27.88,(.5,1.93,.58,2.23))),hip,(-.02,.02),step=sin(t*13)*pulse(26.7,28.98))
  camera((.46-1.23*u+2.51*v,-1.08-3.66*u-1.62*v,1.54-.48*u+6.98*v),(0,.04+1.85*u,.076+1.45*u),1.58+5.87*u+6.09*v,-11+14*u-8*v)
 elif t<36.33 or t>=39.84:
  pier();place('Post',-1.68,2.42,.02)
  end=t>=39.84;v=a(31.29,34.36);r=pulse(30.49,31.7)
  x=-.88+.24*v;y=.33-.46*v
  player(A,x,y,6+7*r-9*a(40,42),-.113*r,-5+16*r,hip,tween((30,rest),(31,up),(32,(.55,1.67,.84,1.81)),(34.8,(.48,1.5,.61,1.56)),(35.74,(.37,1.31,.35,1.4)),(40,rest),(42.3,hip)),(.03,.008))
  player(B,2.74-2.03*v,-.46+.46*v,-6-4*v,-.08*pulse(34.5,35.67),-7+6*sin(4*t),tween((30,rest),(32.41,(.43,1.44,.34,1.51)),(33.45,(.37,1.39,.26,1.56)),(35.04,(.47,1.54,.82,1.59)),(35.73,rest),(41.61,hip)),tween((30,hip),(33,rest),(34.95,hip),(40.18,rest),(42.34,(.45,1.82,.73,1.99)),(44.76,rest)),(-.04,.008),step=sin(t*12)*pulse(31.29,34.36))
  if not end:letterOn=True
  if t<32.1:
   u=a(30.14,31.59);camera((1.09-2.48*u,-7.32+4.11*u,6.59-4.85*u),(x,.3,1.58+.54*u),10.52-7.74*u,5-7*u)
  elif t<34.51:
   q=a(32.06,33.26);camera((3.28-2.8*q,-4.13+1.21*q,.74+1.05*q),(2.74-2.03*v,-.46+.46*v,1.46+.5*q),5.14-1.91*q,-5+8*q)
  elif t<36.33:
   u=a(34.48,36.25);camera((-.97+1.44*u,-5.12+2.18*u,1.98+1.13*u),(-.03,-.04,1.67),5.59-3.51*u,2-5*u)
  else:
   u=a(39.84,41.5);v=a(42,45);camera((1.04-1.67*u+3.15*v,-3.26-1.96*u-8.4*v,2.08-.81*u+7.16*v),(-.41+.41*u,.13+2.51*v,2.09-.55*u+.22*v),2.61+2.81*u+9.16*v,-3+5*u-2*v)
 else:
  desk();place('End',.04,-.24,.821,0,0,-4);place('Helmet',-.87,.26,.805,0,0,19)
  place('Radio',.54,.7,.8)
  u=a(36.25,37.79);v=a(38.56,39.94)
  camera((1.26-1.21*u,-2.33+2.06*u,3.57-1.42*u+2.77*v),(.036,.014,.85),4.95-3.39*u+3.71*v,11-15*u+6*v)
 for n,o in g.items():
  show(o,f,n in p)
  if n in p:
   loc(o,f,p[n][0]);rot(o,f,*p[n][1])
 for ac in people:
  show(ac.root,f,ac in stage)
  if ac in stage:
   v=eye-ac.root.location;rot(ac.root,f,0,0,degrees(atan2(v.x,-v.y))*.97)
 show(letter,f,bool(letterOn));show(paperNote,f,postcard)
 if letterOn:
  pos=hand(B,0).lerp(hand(A,1),a(34.91,35.31))
  pos+=Vector((0,-.134,.121))
  loc(letter,f,pos);rot(letter,f,-17*a(34.5,36.3),9*sin(t*6),0)
 if postcard:
  loc(paperNote,f,(0,.04,.021+.08*pulse(26.94,27.6)));rot(paperNote,f,-87+13*pulse(26.94,27.6),0,16-21*a(26.1,27.6))
 shot(f,eye,at,size,bank)
 cam['focus']=(at-eye).length;cam.keyframe_insert(data_path='["focus"]',frame=f)
for f in range(1,1351):perform(f)
for t,n in [(0,'Clearing'),(1.27,'Discovery'),(2.86,'Time'),(5.46,'File'),(7.09,'Identity'),(9.8,'Harbour insert'),(12.56,'Orders'),(15.37,'Field kit'),(16.72,'Broadcast'),(17.77,'Listeners'),(20.56,'Leaflet insert'),(26.16,'Search'),(30.23,'A generation later'),(32.1,'Courier'),(34.51,'Letter'),(36.33,'Release'),(39.84,'Return')]:s.timeline_markers.new(n,frame=round(t*30)+1)
root=here
save('Island.blend')
