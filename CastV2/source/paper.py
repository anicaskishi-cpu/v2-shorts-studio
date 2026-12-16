"""Contour drawings in the XZ plane. One unit in a drawing is 1 mm.
Each paper layer has an independent depth. The arms are a chain of flat ink strokes."""
import numpy as np
ink='1d1924'; lino='28212a';paper='fffcfc';web='e8e0d4'
def smoothline(pts,closed=True,res=6):
 p=np.array(pts,float);out=[]
 for i in range(len(p) if closed else len(p)-1):
  a,b1,c,d=[p[j%len(p) if closed else max(0,min(len(p)-1,j))] for j in [i-1,i,i+1,i+2]]
  for t in np.arange(res)/res:
   out.append(.5*(2*b1+t*((c-a)+t*((2*a-5*b1+4*c-d)+t*(-a+3*b1-3*c+d)))))
 if not closed:out.append(p[-1])
 return np.array(out)
def poly(o,P,h,c,name='Paper',style=1):
 p=np.asarray(P,float)*.001
 if (p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1)).sum()<0:p=p[::-1]
 return flat(o,p,-h*.001,c,style,name)
def curve(o,P,h,c,n='Wash',k=1):return poly(o,smoothline(P),h,c,n,k)
def disc(o,x,z,rx,rz,h,c,tilt=0,n='Dot'):
 pts=[(x+rx*cos(q),z+rz*sin(q)+tilt*cos(q)) for q in np.arange(32)*pi/16]
 return poly(o,pts,h,c,n)
def pen(o,P,h,w=8,c=ink,closed=False,bend=True):
 u=smoothline(P,closed) if bend and len(P)>2 else np.array(P,float)
 if closed:u=np.concatenate([u,u[:1]])
 v=[];f=[]
 for i,a in enumerate(u):
  d=u[(i+1)%(len(u)-1) if closed else min(i+1,len(u)-1)]-u[(i-1)%(len(u)-1) if closed else max(0,i-1)]
  e=np.array([-d[1],d[0]])/max(np.linalg.norm(d),.00001)*w*.5*(1+.064*sin(i*.66))
  for q in [a-e,a+e]:v.append((q[0]*.001,-h*.001,q[1]*.001))
  if i:f.append((i*2-2,i*2,i*2+1,i*2-1))
 return obj('Ink',o,(0,0,0),mesh('Ribbon',v,f,False),c,0,1)
def cut(o,P,h,c,w=16,offset=14,n='Silhouette',k=1):
 if offset:curve(o,[(x-offset,z-offset*.54) for x,z in P],h,ink,'Dark backing')
 curve(o,P,h+1,c,n,k);pen(o,P,h+2,w,lino,True)
def expression(p,name):
 o=group('Face / '+name,p);eye,mouth=faces[name]
 if name in ('Ready','Delighted'):eye='flat'
 if name=='Blink':eye='blink'
 if name=='Deadpan':mouth='dash'
 if name=='Smug':eye='ask'
 if name=='Delighted':mouth='grin'
 if name=='Talk':mouth='word'
 if name=='Focus':mouth='dash'
 extra(o,name)
 for j in [-1,1]:
  if eye in ('heart','sad'):continue
  if name=='Wink':eye='blink' if j==-1 else 'flat'
  if eye=='side':
   disc(o,108*j+38,22,36,39,2,ink);pen(o,[(108*j-72,56),(108*j+85,53)],3,24);continue
  x=108*j;z=32-3*j
  if eye in ('happy','shut','blink'):
   rise={'happy':38,'shut':-22,'blink':2}[eye]
   pen(o,[(x-63,z),(x-28,z+rise*.8),(x+9,z+rise),(x+43,z+rise*.56),(x+61,z-2)],4,22)
  elif eye=='rings':
   disc(o,x,z,93,95,1,ink);disc(o,x,z,80,81,2,paper);disc(o,x+6,z+3,29,34,3,ink)
  elif eye in ('dots','worry'):disc(o,x,z,33,46,2,ink)
  else:
   disc(o,x+5,z-6,40 if j<0 else 39,44,2,ink,3)
   q=(21 if eye=='angry' else 11 if eye=='focus' else -2)*j
   curve(o,[(x-86,z+37-q),(x-44,z+52-q*.5),(x+38,z+46+q*.6),(x+80,z+32+q),(x+38,z+24+q*.55),(x-49,z+25-q*.5)],3,ink)
  if eye in ('angry','focus','ask','worry'):
   factor={'angry':39,'focus':25,'ask':9,'worry':-27}[eye];z=132+((19 if j<0 else -9) if eye=='ask' else 0)
   curve(o,[(x+j*t,z+t*factor/85+y) for t,y in [(-90,-14),(-69,12),(13,25),(66,20),(86,4),(68,-4),(-21,-7)]],6,ink)
 if mouth=='dash':disc(o,-3,-116,42,16,3,ink,6)
 elif mouth=='o':disc(o,-4,-112,39,33,3,ink)
 elif mouth in ('smile','frown','line'):
  q={'smile':33,'frown':-23,'line':1}[mouth]
  curve(o,[(-68,-118+q*.6),(-16,-117),(29,-113),(72,-112+q*.9),(54,-131+q*.41),(-2,-141),(-43,-132+q*.25)],3,ink)
 elif mouth=='teeth':
  P=[(-105,-78),(-57,-65),(80,-67),(110,-88),(105,-172),(65,-186),(-81,-182),(-109,-160)]
  cut(o,P,3,'fffef4',14,1)
  pen(o,[(-110,-123),(1,-126),(109,-121)],7,9)
  for x in [-57,-2,53]:pen(o,[(x-2,-68),(x+3,-181)],7,9)
 elif mouth in ('grin','word'):
  a=1 if mouth=='grin' else .62
  curve(o,[(a*x,z) for x,z in [(-160,-76),(-50,-88),(72,-83),(155,-69),(125,-127),(67,-165),(-26,-174),(-97,-149)]],4,'261624')
  curve(o,[(a*x,z) for x,z in [(-76,-139),(-13,-144),(85,-125),(34,-154),(-22,-160)]],5,'a34950')
 else:
  w,h=(110,128) if mouth=='open' else (126,89)
  disc(o,0,-143,w,h,5,'251924')
  curve(o,[(-w*.66,-145-h*.55),(4,-144-h*.4),(w*.61,-142-h*.59),(7,-140-h*.88)],6,'bd5960')
  pen(o,[(-w*.54,-144+h*.66),(0,-142+h*.72),(w*.48,-141+h*.67)],7,15,paper)
 return o
def makeHead(h,alt):
 base=[(-409,92),(-352,236),(-177,368),(-45,413),(80,398),(258,322),(379,197),(430,44),(411,-102),(337,-238),(191,-341),(2,-392),(-151,-388),(-268,-326),(-360,-203),(-420,-45)]
 if styleID<12:base=[(x*(.96+.018*(styleID%5))+11*sin(z*.012+styleID),z*(.98+.019*(styleID%3))+7*cos(x*.014+styleID)) for x,z in base]
 elif alt:base=[(x*.979+11*sin(z*.01),z*1.014+12*cos(x*.014)) for x,z in base]
 cut(h,base,0,paper,18,33,'Ivory paper',3)
 if styleID<12:return newHair(group('Hair',h),styleID)
 hair='473036' if not alt else '35243e'
 if alt:
  pen(h,[(-425,-49),(-428,142),(-325,299),(-150,417),(64,445),(287,360),(415,174),(431,-52)],5,43)
  for j in [-1,1]:
   e=group('Earpiece',h);e.scale.x=j
   cut(e,[(389,112),(471,115),(500,24),(489,-128),(405,-175),(364,-130),(371,48)],7,'ba425b',18,7)
   pen(e,[(424,97),(433,-15),(403,-149)],10,14,'ff9761')
   disc(e,454,-21,29,76,11,'4a2639')
  curve(h,[(-355,221),(-133,410),(86,386),(307,273),(168,236),(189,268),(12,219),(52,274),(-137,222),(-97,261),(-251,207),(-225,247)],8,hair)
  for x in [-112,-42]:pen(h,[(x,335),(x+74,267)],10,17,'ffd883')
 else:
  poly(h,[(-425,95),(-383,54),(-345,149),(-340,101),(-290,212),(-159,209),(-118,189),(-55,216),(15,193),(108,210),(216,233),(285,174),(310,184),(359,92),(353,132),(426,37),(415,146),(319,246),(117,299),(-199,323),(-378,210)],4,hair)
  pen(h,[(-392,106),(-380,158),(-335,214)],5,10,'815231')
  pen(h,[(328,203),(375,156),(406,93)],5,11,'a16139')
  crown=[(-417,245),(-396,368),(-312,462),(-155,514),(-37,522),(39,495),(204,468),(333,396),(403,286),(383,215),(154,218),(-150,233)]
  cut(h,crown,7,'d78123',15,14,'Beanie',9)
  curve(h,[(-412,276),(-358,418),(-211,484),(-279,408),(-292,286)],10,'a05224')
  for i in range(-4,5):
   x=i*77;z=504-127*(i/4)**2
   pen(h,[(x,303),(x*.91-15,z-53),(.68*x-35,z-6)],11,6,'a95c27')
  cuff=[(-443,299),(-392,338),(-78,332),(96,317),(379,305),(436,282),(447,174),(381,162),(173,182),(-225,211),(-438,208)]
  cut(h,cuff,13,'e99f35',16,18,'Cuff',9)
  poly(h,[(-437,298),(-403,326),(-310,326),(-320,216),(-435,214)],16,'ba6827')
  pen(h,[(-418,310),(-238,316),(127,300),(379,287)],17,6,'ffcf6e')
  for x in range(-408,431,37):
   z=210-x*.065
   pen(h,[(x,z),(x+3,z+42),(x+6,z+81)],17,5,'b46924')
  poly(h,[(-227,338),(-96,335),(-99,199),(-236,204)],18,ink)
  poly(h,[(-217,325),(-106,320),(-111,210),(-224,215)],19,'175056')
  poly(h,[(-161,313),(-201,257),(-166,257),(-182,222),(-124,274),(-158,275),(-139,312)],20,'ffcf5a')
def makeBody(t,alt):
 coat='7d436c' if alt else '256986';shade='583354' if alt else '1b415a';shine='b46889' if alt else '468ba2'
 P=[(-277,25),(-268,337),(-245,742),(-202,997),(-131,1157),(25,1174),(160,1108),(221,902),(247,622),(276,202),(282,24),(112,1),(-120,2)]
 cut(t,P,0,coat,20,20,'Coat',9)
 poly(t,[(-270,36),(-250,552),(-204,918),(-163,1041),(-181,556),(-181,247),(-153,15)],3,shade)
 poly(t,[(214,673),(246,446),(266,64),(229,28),(210,410)],3,shine)
 pen(t,[(-272,59),(-31,40),(277,65)],4,13,shade)
 for j in range(-9,10):
  x=j*27;z=24+x*x*.00028;pen(t,[(x,z+2),(x+15,z+2)],5,4,'9cbbc2')
 pen(t,[(5,1082),(12,613),(26,54)],4,11,shade)
 for x in [-86,91]:
  pen(t,[(x,1089),(x+8,944),(x-9,836)],6,10,'ebd7b5')
  disc(t,x-9,832,12,22,6,ink)
 cut(t,[(-231,1087),(-188,1017),(8,946),(179,990),(238,1073),(158,1112),(-82,1132)],7,shade,15,3)
 pen(t,[(-217,1051),(-92,1008),(24,989),(168,1026),(213,1060)],10,12,'ecae54')
 if not alt:
  for w,c,h in [(65,ink,12),(44,'9a5536',13),(26,'bc7951',14)]:
   pen(t,[(170,1090),(48,811),(-115,534),(-198,332)],h,w,c)
  cut(t,[(-288,467),(-71,448),(-45,382),(-74,219),(-292,239),(-318,284)],16,'975231',15,6)
  cut(t,[(-306,472),(-64,459),(-57,402),(-91,365),(-267,374),(-314,405)],19,'bb784a',11,3)
  poly(t,[(-217,403),(-158,399),(-160,334),(-220,339)],22,ink)
  poly(t,[(-208,393),(-166,391),(-167,351),(-211,354)],23,'dca84e')
  for x in range(-274,-93,31):pen(t,[(x,277-.08*(x+273)),(x+15,276-.08*(x+273))],22,5,'dbac74')
 else:
  cut(t,[(-231,371),(-132,485),(127,478),(234,355),(192,225),(-146,212)],11,shade,13,3)
  for x in [-84,20,124]:poly(t,[(x-67,331),(x,403),(x-7,362),(x+29,332),(x-19,343)],14,'e9966b')
 cut(t,[(73,733),(203,744),(199,617),(146,576),(79,606)],9,shade,11,4)
 poly(t,[(91,711),(187,721),(181,633),(145,603),(98,623)],13,'eab64e')
 poly(t,[(103,684),(145,662),(180,696),(151,633),(130,638)],14,ink)
 for x,z in [(153,152),(121,151),(-120,683),(-138,698),(153,813)]:pen(t,[(x,z),(x-19,z-46)],16,4,shade)
class Actor:
 def __init__(self,n,alt=False):
  self.root=p=group(n)
  self.torso=t=group(n+' | coat',p,(0,0,.81))
  self.head=h=group(n+' | head',t,(0,-.061,1.48))
  self.look=group(n+' | gaze',h,(0,-.028,0))
  clothing=group('Wardrobe',t)
  if styleID<12:outfit(clothing,styleID)
  else:makeBody(clothing,alt)
  makeHead(h,alt)
  self.faces={q:expression(self.look,q) for q in faces}
  self.arms=[];self.legs=[]
  for j in [-1,1]:
   for leg in [False,True]:
    parent=p if leg else t
    link=group('Stroke / '+('leg' if leg else 'arm'),parent)
    start=group('Pivot',link);hinge=group('Bend',link);wrist=group('End',link)
    if leg:
     pen(wrist,[(0,8),(20*j,-2),(85*j,-15)],1,34)
    else:
     curve(wrist,[(-53,6),(-35,42),(5,49),(43,35),(52,-11),(25,-44),(-29,-45)],2,ink,'Hand')
    strips=[]
    for i in range(12):
     rr=(.016 if leg else .0215)*(1-.13*i/12)
     o=flat(link,[(-rr,0),(rr,0),(rr,1),(-rr,1)],0,ink,1,'Flexible stroke')
     strips.append(o)
    (self.legs if leg else self.arms).append((link,start,hinge,wrist,strips))
  self.pose(1,'Ready');self.act(1)
 def pose(self,f,v):
  for n,o in self.faces.items():scale(o,f,1 if n==v else 0)
 def act(self,f,head=(0,0,0),lean=0,dip=0,L=None,D=None,step=0):
  pitch,roll,yaw=head
  rot(self.head,f,0,roll+.25*pitch,0)
  loc(self.look,f,(yaw*.0037,-.028,-pitch*.003))
  rot(self.torso,f,0,lean,0);loc(self.torso,f,(0,0,.81+dip))
  for i,j in enumerate([-1,1]):
   for leg in [False,True]:
    link,start,hinge,wrist,ss=(self.legs if leg else self.arms)[i]
    if leg:
     w=(j*(.112+step),.028,.034)
     u=(j*(.116+.62*step-.74*dip)+.05*sin(R(lean*4)),.028,.416+dip*.47)
     a=(j*.104,.028,.881+dip)
    else:
     a=(j*.179,-.036,.929)
     elbow,hand=(D if j>0 else L) or ((j*.34,0,.547),(j*.303,0,.177))
     u=(elbow[0]*.91,-.039,elbow[2]*1.16)
     w=(hand[0]*.94,-.041,hand[2]*1.12)
    loc(start,f,a);loc(hinge,f,u);loc(wrist,f,w)
 def bake(self,last):
  smooth()
  for f in range(1,last+1):
   s.frame_set(f)
   if last>1:
    v=cam.location-self.root.location
    rot(self.root,f,0,0,math.degrees(math.atan2(v.x,-v.y))*.94)
   for link,start,hinge,wrist,ss in self.arms+self.legs:
    a,u,w=[o.location.copy() for o in [start,hinge,wrist]]
    ctrl=2*u-(a+w)*.5
    def interp(t):
     return (1-t)**2*a+2*t*(1-t)*ctrl+t*t*w
    for i,o in enumerate(ss):
     x=interp(i/len(ss));y=interp((i+1)/len(ss));v=y-x
     loc(o,f,x-v.normalized()*.004);rot(o,f,0,math.degrees(math.atan2(v.x,v.z)))
     key(o,'scale',f,(1,1,v.length+.008))
