coll('The wind')
flyer=group('Paper • catch')
box(flyer,(0,0,0),(.57,.009,.72),'ffe7b8',.004)
for j in [-1,1]:
 txt(flyer,(0,-.009*j,.208),'WAR OVER',.086,'441f26').rotation_euler.z=0 if j==1 else pi
 txt(flyer,(0,-.009*j,.088),'1 9 4 5',.062,'ae3924').rotation_euler.z=0 if j==1 else pi
 for k in range(7):box(flyer,(0,-.008*j,.014-k*.041),(.46-.14*(k==6),.003,.012),'905737')
pages=[]
for i in range(35):
 p=group('Drift')
 box(p,(0,0,0),(.275,.009,.405),'ffebbc')
 for k in range(3):box(p,(0,-.006,.1-.037*k),(.19,.004,.013),'734834')
 pages.append(p)
face(L,(1,'Ready'),(12,'Blink'),(15,'Round'),(28,'Startled'),(67,'Focus'),(85,'Grit'),(90,'Shout'),(100,'Startled'),(110,'Blink'),(114,'Round'),(136,'Smile'),(146,'Delighted'),(157,'Laugh'))
face(T,(1,'Focus'),(7,'Startled'),(17,'Shout'),(37,'Round'),(74,'Grit'),(88,'Startled'),(108,'Round'),(124,'Blink'),(127,'Smile'),(141,'Delighted'),(152,'Laugh'))
def arc(q):return 4*q*(1-q) if 0<q<1 else 0
def draw(f):
 u=(f-1)/30
 j=arc((f-85)/26)
 x=-.89+.48*w(f,74,101)-.21*w(f,114,139)
 y=-.07-.32*w(f,76,100)
 lean,dip,tilt=seq(f,(1,(-6,0,3)),(15,(6,-.09,10)),(23,(-8,.044,-12)),(33,(3,0,-5)),(67,(6,0,11)),(84,(-14,-.29,-9)),(92,(12,.045,8)),(100,(4,.01,-8)),(111,(11,-.24,12)),(116,(0,.02,-7)),(124,(6,0,12)),(139,(-5,-.053,8)),(148,(-8,.06,-11)),(163,(1,.01,4)))
 hand=seq(f,(1,hip),(18,rest),(29,(.56,1.48,.62,1.76)),(64,(.55,1.58,.77,1.84)),(85,(.61,1.36,.79,1.54)),(96,(.43,2.04,.53,2.64)),(101,(.54,2.09,.73,2.55)),(113,(.43,1.51,.62,1.76)),(121,(.46,1.53,.58,1.84)),(137,(.44,1.51,.49,1.68)),(151,(.51,2.05,.69,2.38)),(168,(.59,1.67,.78,1.97)))
 other=seq(f,(1,rest),(23,hip),(76,hip),(86,(.59,1.5,.8,1.65)),(96,(.64,1.65,.92,1.56)),(118,rest),(136,hip),(152,up),(168,(.65,1.93,.89,2.12)))
 body(L,f,x,y,.664*j,lean,dip+.012*sin(u*7),tilt,[other,hand],[(.21-dip,.43+.04*j,.22+.25*j,.036+.25*j),(.161-dip,.46+.16*j,.195+.11*j,.032+.16*j)],(.043,.039 if f<100 else -.037 if f<140 else .012))
 tx=1.14-.35*w(f,9,24)+.22*w(f,75,90)-.36*w(f,106,132)
 td=seq(f,(1,.01),(11,-.24),(21,.04),(29,-.01),(85,-.04),(97,-.15),(115,0),(137,-.11),(145,.02),(166,-.03))
 jump=arc((f-138)/19)
 body(T,f,tx,.32,.39*jump,-9*sin(u*4)-3,td+.025*sin(u*8),-7+9*cos(u*6),[seq(f,(1,hip),(11,(.44,1.52,.66,1.68)),(20,(.59,1.99,.83,2.36)),(34,(.49,2.08,.68,2.53)),(76,hip),(90,rest),(118,(.51,1.42,.62,1.77)),(147,up),(164,hip)),seq(f,(1,rest),(14,hip),(77,hip),(91,up),(121,hip),(139,rest),(146,up),(163,(.59,1.82,.78,2.12)))],[(.19-td,.44,.195+.11*jump,.027+.12*jump),(.22-td,.43,.241,.031+.24*jump)],(-.03,.035 if f<105 else -.019))
 for A in actors:
  for link in A.arms+A.legs:
   for ob in link[-1]:
    ob.scale.x=1.73;ob.keyframe_insert(data_path='scale',frame=f)
 p=(f-36)/27
 plane=Vector((-2.47+5*p,5.28-6*p,6.79-.8*p))
 for name in ['Plane','Rotor-1','Rotor1']:
  z=g[name];t=-1 if name=='Rotor-1' else 1
  z.location=plane+(Vector((0,0,0)) if name=='Plane' else Vector((t*.95,-1.16,.01)))
  z.keyframe_insert(data_path='location',frame=f)
  if name!='Plane':rot(z,f,0,73*f)
 for i,a in enumerate(pages):
  q=(f-45-i*.94)/76;scale(a,f,.001+.999*w(f,48+i*.47,53+i*.47))
  loc(a,f,(-3.3+(i*1.47)%6.3+.38*sin(8*q+i),.87+(i*2.72)%3.69, max(.036,6.1-6.1*q+sin(q*7+i)*.32)))
  rot(a,f,41*sin(7*q+i) if a.location.z>.04 else 90,29*cos(11*q+i) if a.location.z>.04 else 0,57*sin(9*q+i))
 if f<96:
  v=(96-f)/33
  pp=Vector((.33-.47*sin(v*5.8),-.63+1.37*v,3.66+2.23*v+.11*sin(v*8)))
  angles=(-12+43*sin(v*7),-16+31*sin(v*9),24*sin(v*6))
 else:
  pp=None;angles=(-11+10*w(f,102,117),-16+25*w(f,101,122)-29*w(f,136,155),-6)
 r=0
 if f<=36:
  a=w(f,1,29);v=w(f,31,38)
  eye=(-1.4+2.21*a,-6.84+2.18*a,2.69-1.87*a)
  target=(.08,0,1.69+.33*a+2.31*v);H=7.65-2.35*a;r=-5+8*a-11*v
 elif f<=62:
  a=(f-37)/25;eye=plane+Vector((3.5-6.7*a,-6.31+1.43*a,-3.85+3.2*a));target=plane;H=10.9-4.85*a;r=17-31*a
 elif f<=81:
  a=(f-63)/18;eye=pp+Vector((1.18-2*a,-2.29,.15+1.13*a));target=pp;H=2.15-.76*sin(pi*a);r=22-43*a
 elif f<=111:
  a=w(f,82,111);eye=(-1.69+2.6*a,-5.19,.74+.87*a);target=(-.33+.48*a,-.2,1.63+.88*j);H=5.35-.62*a;r=-7+12*a
 elif f<=139:
  a=w(f,112,139);eye=(-.17-1.19*a,-3.45,2.57-.55*a);target=(x+.31,-.45,2.16+.69*dip);H=3.43-.75*a;r=4-8*a
 else:
  a=w(f,140,168);eye=(1.21-2.35*a,-4.82-1.33*a,1.06+.88*a);target=(.07,.03,1.89);H=4.84+1.22*a;r=-5+8*a
 eye=Vector(eye)
 for ac in actors:
  v=eye-ac.root.location
  rot(ac.root,f,0,0,degrees(atan2(v.x,-v.y))*.984)
 hit=L.root.location+L.root.rotation_euler.to_matrix()@(L.torso.location+L.torso.rotation_euler.to_matrix()@Vector((hand[2],-.14,hand[3]-.81)))
 if f>=81:
  end=hit+Vector((.067,-.085,.245))
  pp=end if f>=96 else pp.lerp(end,w(f,84,96))
 scale(flyer,f,.00001+.99999*w(f,53,59))
 loc(flyer,f,pp);rot(flyer,f,*angles)
 shot(f,eye,target,H,r,{1:'Distant engine',37:'Flyby',63:'Follow the leaflet',82:'Spring',112:'Read',140:'Relief'}.get(f,''))
 cam['focus']=(eye-Vector(target)).length;cam.keyframe_insert(data_path='["focus"]',frame=f)
for f in range(1,169):draw(f)
boat=g['Banca']
for f in range(1,169):
 t=f/30;loc(boat,f,(.4+.13*sin(t),7.38+.145*cos(t),-.818+.03*sin(3*t)));rot(boat,f,1.57*sin(3*t+.6),.72*cos(t*3),-12+1.6*sin(t))
# Additional boat angle is shot on the same set, after the action on the timeline.
s.frame_end=240
for f in range(169,241):
 t=(f-169)/71;u=t*t*(3-2*t)
 a=.26+.42*t
 eye=Vector((-.16-7.47*cos(a),7.68-3.19*sin(a),4.83-3.29*t))
 target=Vector((-.75-.68*t,7.38,-.12+.48*t))
 shot(f,eye,target,11.26-1.48*u,-4+6*u,'Outrigger' if f==169 else '')
 cam['focus']=(target-eye).length;cam.keyframe_insert(data_path='["focus"]',frame=f)
 loc(boat,f,(.4+.13*sin(3.2+2.4*t),7.38+.145*cos(3.2+2.4*t),-.818+.035*sin(9.6+7.2*t)))
 rot(boat,f,1.58*sin(10.2+7.2*t),.84*cos(9.6+7.2*t),-12+1.6*sin(3.2+2.4*t))
for p in pages+[flyer]:
 scale(p,168,1)
 scale(p,169,0)
