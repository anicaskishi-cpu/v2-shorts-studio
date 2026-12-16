"""Outdoor station. Architecture, blocks, trees, grass, pavement and sky are geometry."""
rng=Random(331);U=rng.uniform;ch=rng.choice
coll('04  |  Hills and distance')
p=group('Valley')
box(p,(0,34,6),(150,.2,50),'76b7ed',k=5,n='Sky')
# Distant mountain silhouettes and river valley
for level in range(4):
 y=26-level*4.32
 for x in range(-36,37,4):
  z=U(3,5.79)-level*.87
  o=ball(p,(x,y,-1.86),(U(4,9),2.33,z+1.13),ch([['6f8da6','83a4b0'],['527e83','5c8c7e'],['6b9148','66833d'],['799842','8cab51']][level]),k=12,n='Ridge',N=16)
  o.rotation_euler.y=U(-.28,.28)
for x in np.arange(-15,9,1.03):
 if -5.1<x<-1.18:continue
 z=U(.54,2.6)
 box(p,(x,10.2,z*.5),(.089,.1,z),'635041')
 for i in range(3):ball(p,(x+U(-.33,.33),10+U(-.25,.25),z+U(-.3,.3)),(U(.39,.84),.49,U(.42,.85)),ch(['658137','44723c','719d39','4e813c']),k=12,N=10)
# Low iron fence, platform trim and distant rails
for j in range(-16,13):
 box(p,(j*.85,5.9,.52),(.064,.055,1.06),'254656',.004)
 for n in range(1,5):box(p,(j*.85+.17*n,5.9,.47),(.021,.022,.82),'405257')
for z in [.128,.853,.959]:box(p,(0,5.9,z),(35,.055,.046),'203949',.005)
for j in range(-9,10):box(p,(j*.83,7.3,.01),(.16,2.3,.053),'5e4531')
for j in [6.68,7.92]:box(p,(0,j,.06),(28,.08,.105),'827665')
box(p,(0,8,-.085),(35,8,.15),'93826b',k=6)
coll('05  |  Brick arcade')
p=group('Arch')
# Open barrel arch spans a 3.4 m gap between the pillars. Front, back and intrados.
X=-2.1;Y=2.86;Z=2.31;R0=1.72;R1=2.08
stone=['bba485','b9a284','c2a989','cfb996','cab08e','b69e81','c5ac91','bba382']
lime=['e2c89f','d4b990','e8cea3','e3c89e']
def wedge(q0,q1,r,rr,y,d,color,name,roof=False):
 v=[]
 for k in [y,y+d]:
  for a,rad in [(q0,r),(q0,rr),(q1,rr),(q1,r)]:
   v.append((X+rad*cos(a),k,Z+(rad*sin(a) if not roof or rad==r else 5.4-Z)))
 return obj(name,p,(0,0,0),mesh(name,v,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],False),color,0,7)
for j in range(21):
 a=j*pi/21;b1=a+pi/21
 wedge(a,b1,R0+.017,R1,Y,1.49,'574f48','Mortar')
 wedge(a+.004,b1-.004,R0,R1+.013+(j==10)*.065,Y-.087,1.61,ch(lime),'Arch stone')
 wedge(a,b1,R1-.012,R1,Y+.024,1.46,ch(stone),'Spandrel',True)
for j in range(24):
 q=j*pi/24
 for r in range(5):
  wedge(q+.003,q+pi/24-.003,R0-.009,R0+.016,Y-.08+r*.316,.305,ch(stone),'Tunnel block')
for side in [-1,1]:
 center=X+side*(R1+3)
 box(p,(center,Y+.824,2.64),(6,1.48,5.31),'51493e',k=7)
 for j in range(19):
  for i in range(7):
   w=.953
   lo=max(0,w*(i-(.5 if j%2 else 0)));hi=min(6,w*(i+1-(.5 if j%2 else 0)))
   if hi-lo<.05:continue
   x=X+side*(R1+(hi+lo)/2)
   box(p,(x,Y+.053+U(-.015,.015),.145+j*.284),(hi-lo-.019,.15,.265),ch(stone),.011,k=7,n='Limestone')
 for j in range(8):
  box(p,(X+side*1.9,Y+.686,(j+.5)*Z/8),(.365,1.56,Z/8-.012),ch(lime),.013,k=7)
 for z,w in [(.165,.50),(2.275,.523)]:
  box(p,(X+side*1.9,Y+.63,z),(w,1.79,.15),ch(lime),.01,k=7)
 box(p,(center,Y, .179),(6,.24,.343),'937e69',.016,k=7)
for z,d,h,c in [(5.2,.51,.13,'775241'),(5.37,.78,.19,'5e4335'),(5.5,1.03,.087,'ac6a46')]:
 box(p,(0,Y,z),(19,d,h),c,.015,k=8)
for x in np.arange(-8,7,.55):
 box(p,(x,Y,5.22),(.089,.81,.161),'694034',.01,k=8)
 box(p,(x,Y-.06,5.589),(.36,1.26,.079),ch(['975032','d17c4c','ab503b']),.031)
# Station name plaque, electric conduit and analog clock
def plaque(a,z,w,h,label,size):
 for off,c in [(0,'132939'),(.048,'e4c877'),(.071,'16414c')]:
  box(p,(a,2.63-off,z),(w-off*1.9,.069,h-off*1.9),c,.019)
 txt(p,(a,2.512,z),label,size,'ffefc4')
plaque(1.59,4.665,2.73,.56,'H I L L V I E W',.255)
plaque(-2.174,4.911,2.03,.464,'PLATFORM   2',.194)
for x in [.193,3.82,-4.52]:
 rod(p,(x,2.51,.13),(x,2.51,5.17),.064,'52524a',0)
 for z in [.42,2.2,3.94]:rod(p,(x,2.51,z),(x,2.51,z+.072),.079,'7b6c56',0)
for j in [0,1]:
 path(p,[(x,1.74+j*.31,5.11+.023*(x-1)**2-j*.16) for x in np.arange(-9,9,.31)],.011,'272634')
def clock(x,y,z):
 for j,(r,c) in enumerate([(.461,'172733'),(.421,'aa8249'),(.389,'f4e1af')]):
  rod(p,(x,y-.055*j,z),(x,y-.055*(j+1),z),r,c,0,N=48)
 for j in range(12):
  a=pi*j/6
  rod(p,(x+.303*cos(a),y-.172,z+.303*sin(a)),(x+.36*cos(a),y-.172,z+.36*sin(a)),.012,'41372c')
 for a,r in [(2.28,.22),(.384,.329)]:rod(p,(x,y-.19,z),(x+r*cos(a),y-.19,z+r*sin(a)),.017,ink)
 ball(p,(x,y-.193,z),.031,'a53b23')
clock(3.61,2.423,3.59)
# Poster, canopy flag and metal brackets
for x in [-4.375,2.701]:
 rod(p,(x-.511,2.3,4.29),(x+.511,2.3,4.29),.029,'51392d',0)
 for j in [-1,1]:rod(p,(x+j*.381,2.3,4.29),(x+j*.381,2.805,4.29),.02,'574832',0)
 for j,c in enumerate(['11345d','f2c765','184976']):
  box(p,(x,2.29-.019*j,3.45),(.828-.066*j,.021,1.619-.071*j),c,.004,k=8)
 for j in range(13):
  a=pi*(.11+j*.063)
  rod(p,(x+.239*cos(a),2.224,3.538+.239*sin(a)),(x+.288*cos(a),2.224,3.538+.288*sin(a)),.012,'ffc34f')
 ball(p,(x,2.218,3.547),(.161,.01,.161),'ffc152',k=1)
 flat(p,[(x-.346,3.225),(x-.087,3.57),(x+.048,3.401),(x+.191,3.492),(x+.35,3.225)],2.195,'f4efd0')
 txt(p,(x,2.185,3.056),'VALLEY',.132,'fff8ce')
 txt(p,(x,2.183,2.9),'R A I L',.073,'ffd278')
coll('06  |  Bench and ground')
p=group('Platform')
box(p,(0,-.84,-.108),(30,12.4,.19),'716854',k=6)
for j in range(-5,7):
 for i in range(-6,6):
  box(p,((i+(j%2)*.5)*1.37,j*.79,-.028),(1.358,.779,.052),ch(['bdac93','b6a993','c0ad91','c2b297','bca78f','baa993']),.008,k=6,n='Flagstone')
for x in [-3.98,4.03]:
 for j in range(5):
  box(p,(x,.684+j*.115,.506),(2.18,.106,.07),ch(['93442b','b4673b','9e472b']),.014,k=8)
 for j in range(4):
  box(p,(x,1.211+.021*j,.691+.144*j),(2.18,.066,.13),ch(['974729','ac5730','a15030']),.009,k=8)
 for d in [-.866,.866]:
  for j in [.694,1.14]:rod(p,(x+d,j,.003),(x+d,j,.495),.035,'184042',0)
  path(p,[(x+d,.59,.46),(x+d,1.165,.46),(x+d,1.287,1.2)],.04,'223938',0)
  for j in range(4):ball(p,(x+d,1.17+.021*j,.691+.144*j),.014,'534e44',N=8)
# Clustered leaf blades, scuffed paving and small wildflowers use a few shared meshes.
def batch(n,v,f,c,k=0):
 if f:obj(n,p,(0,0,0),mesh(n,v,f,False),c,0,k)
for shade in ['456123','688835','7b9d36','a6ae40','acba49','5e882c','3e622b','749738']:
 v=[];f=[]
 for i in range(86):
  x,y,r=ch([(-2.25,-.82,.52),(2.39,.168,.40),(2.36,1.56,.47),(-.51,1.661,.563),(-3.73,1.93,.86),(-1.75,-1.59,.49),(1.717,-1.92,.37),(2.41,-1.267,.52),(-4,4.42,1.067),(1.767,4.358,1.5)])
  x+=U(-r,r);y+=U(-r,r);a=U(0,2*pi);size=U(.13,.5)
  for j in range(13):
   a+=U(.51,1.61);u=cos(a);v0=sin(a);w=U(.004,.019)
   h=U(.24,1.01)*size;d=U(.031,.233);xx=x+U(-.09,.09);yy=y+U(-.09,.09)
   z0=-.007;idx=len(v)
   for t in [0,.57,1]:
    for side in [-1,1]:
     v.append((xx+d*t*t*u+v0*w*side*(1-t),yy+d*t*t*v0-u*w*side*(1-t),z0+h*t))
   f.extend([(idx,idx+1,idx+3,idx+2),(idx+2,idx+3,idx+4)])
 batch('Grass blades',v,f,shade,12)
for c in ['9b875e','7a654d','e0c9a5','857355','c39442']:
 v=[];f=[]
 for i in range(84):
  x,y=U(-3,3),U(-2,2);w=U(.007,.04);j=len(v)
  v.extend([(x+w*cos(a),y+w*.68*sin(a),U(.001,.004)) for a in [0,1.11,2.25,3.56,5]])
  f.append(tuple(range(j,j+5)))
 batch('Gravel',v,f,c,6)
for x,y in [(-2.2,-.91),(2.28,.18),(-.6,1.42),(-2,-1.59),(1.96,-1.971)]:
 for i in range(7):
  xx=x+U(-.314,.3);yy=y+U(-.2,.2);h=U(.19,.483)
  rod(p,(xx-.054,yy,.01),(xx,yy,h),.004,'54711b',0,N=5)
  ball(p,(xx,yy,h),(.039,.039,.022),ch(['fff2c4','ffe491','f6a121']),N=8)
  ball(p,(xx,yy,h+.016),.022,'f4a31b',N=8)
# A tree on the left frames the opening in the arcade.
clumps=[]
for tx,ty,rad in [(-5.73,1.9,1.31),(-6.11,6.93,1.21),(.525,7.05,.886),(4.418,.799,1.52)]:
 rod(p,(tx,ty,0),(tx+.03,ty,3.79),.16,'674938',0)
 for j in range(12):
  x,y,z=tx+U(-rad,rad),ty+U(-rad,rad),U(3.4,5.91)
  rod(p,(tx,ty,2.14),(x,y,z),.053,'654332',0)
  for i in range(3):
   ob=ball(p,(x+U(-.61,.61),y+U(-.61,.61),z+U(-.325,.325)),(.704,.695,.703),ch(['375e2c','518138','638e2a','73952c']),k=12,N=8)
   clumps.append(ob.location.copy())
for c in ['487323','8a9f37','4a7331','507924','97ad4d']:
 v=[];f=[]
 for a in clumps:
  for _ in range(23):
   u=U(-1,1);q=U(0,2*pi);r=U(.59,.92);e=sqrt(1-u*u)
   x,y,z=a+Vector((r*e*cos(q),r*e*sin(q),r*u))
   j=len(v);d=U(.025,.126);h=U(-.05,.057)
   v.extend([(x-d,y,z+h),(x,y+.028,z+.061),(x+d,y,z-h),(x,y-.069,z-.023)])
   f.extend([(j,j+1,j+2),(j,j+2,j+3)])
 batch('Tree canopy',v,f,c,12)
