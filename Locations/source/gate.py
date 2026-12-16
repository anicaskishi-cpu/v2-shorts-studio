sun((7,-4,6),5.6,'ffe8c2',4)
col('10  Hills beyond the gate')
for j in range(20):
 x=U(-15,19);y=U(17,33)
 ball(x,y,-2,6,6,U(2.8,4.35),pick(['6f9576:leaf','869c68:leaf','5a8373:leaf','508071:leaf']),24)
for j in range(12):tree(pick([-2,10])+U(-1.5,1.5),U(12,18),0,U(1.3,3.1))
col('20  Limestone curtain')
rock=['a6a197:rock','979692:rock','aeaa9e:rock','a19f9d:rock','8d8a83:rock','b2afa8:rock','a5a292:rock']
rim=['c9bba0:rock','bbad99:rock','e1d1b3:rock','bcb6aa:rock']
X=1.78;Y=5.45;R=1.91;H=2.4;A=2.37
def span(z):
 return sqrt(max(0,A*A-max(z-H,0)**2))
for j in range(14):
 z=.48*j
 for side in [-1,1]:
  a=span(z) if z<4.8 else 0;d=span(z+.48) if z<4.8 else 0
  while a<10:
   end=a+U(.78,1.46)
   extr([(X+side*t,k) for t,k in [(a+.01,z+.01),(end,z+.01),(end,z+.472),(d+.01,z+.472)]],Y+U(-.035,.035),1.32,pick(rock),.019)
   a=d=end+.014
for j in range(17):
 a=pi*j/17+.004;d=pi*(j+1)/17-.004
 extr([(X+r*cos(t),H+r*sin(t)) for r,t in [(R,a),(A,a),(A,d),(R,d)]],Y-.16-U(0,.03),1.72,pick(rim),.024)
for i in [-1,1]:
 x=X+i*(R+.23)
 for j in range(5):box(x,Y+.69,.24+j*.48,.45,1.72,.47,pick(rim),.026)
 box(x,Y+.69,H-.1,.62,1.86,.20,pick(rim),.022)
for j in range(-7,9):
 x=j*1.44
 box(x,Y+.6,6.77,1.43,1.58,.21,pick(rim),.025)
 box(x,Y+.6,7.19,.77,1.28,.65,pick(rock),.026)
 box(x,Y+.6,7.57,.86,1.41,.13,pick(rim),.023)
for x in [-4.1,5.5]:
 for j in range(18):
  for i in range(14):
   mid=(i+.5*(j%2))*tau/14;z=j*.465
   extrPts=[(x+r*cos(mid+a),5.74+r*sin(mid+a),z+k) for k in [.008,.458] for r,a in [(1.78,-.22),(2.26,-.22),(2.26,.22),(1.78,.22)]]
   poly(extrPts,cubeF,pick(rock),.014)
 for k,r in [(1,2.36),(6.84,2.36),(8.4,2.39)]:
  pipe((x,5.74,k),(x,5.74,k+.22),r,pick(rim),n=28)
 for i in range(11):
  a=i*tau/11
  box(x+2*cos(a),5.74+2*sin(a),8.96,.71,.67,.84,pick(rock),.035,a)
col('24  Sun standard')
def flag(x,y,h,w):
 pipe((x-w*.67,y,h+.08),(x+w*.67,y,h+.08),.043,'784a29:wood')
 for d in [-1,1]:ball(x+d*w*.67,y,h+.08,.1,.1,.1,'d8a442:brass')
 for j in range(44):
  u=j/44-.5;v=u+1/44
  for k in range(14):
   def p(a,b):return (x+w*a,y-.057*cos(a*19+b*.09)-b*.006,h-b/14*w*(1.88-.52*abs(a)))
   poly([p(u,k),p(u,k+1),p(v,k+1),p(v,k)],[(0,1,2,3)],'f3bc4d:cloth' if j in (1,42) or k==13 else '234aa2:cloth')
 for i in range(8):
  a=i*tau/8
  extr([(x+w*r*cos(t),h-.8*w+w*r*sin(t)) for r,t in [(.14,a-.25),(.31,a),(.14,a+.25)]],y-.17,.018,'ffd677')
 pipe((x,y-.18,h-.8*w),(x,y-.14,h-.8*w),.123*w,'ffbc4b',n=32)
flag(-1.27,5.14,6.64,1.27);flag(3.54,4.19,6.2,1)
col('30  Lane and pebbles')
box(0,4,-.12,40,40,.23,'826247:soil')
def trail(y):return .42+.104*y+.26*sin(.78*y)
for j in range(2900):
 y=U(-4,9);x=U(-1.6,1.6)+trail(y);r=U(.008,.045)
 if j%11==0:r*=2.2
 ball(x,y,-.006,r,r*U(.47,1.5),r*.34,pick(['b89b78','a08a76','b5a185','927756','6c5640','75664f']),6)
col('32  Bent meadow grass')
greens=['456e25','82992c','9eb02e','528328','7da138','33582b','b1b84b','81963c']
for side in (-1,1):
 for j in range(4800):
  y=U(-4.3,7);margin=1.14+.16*cos(y*2.9)+.18*sin(y*4+side)+U(-.18,.18)
  x=trail(y)+side*(margin+U(0,3.95)**1.12)
  h=U(.17,.53)*min(1,.27+(abs(trail(y)-x)-margin)*1.95)
  for i in range(7):
   t=U(0,tau);r=U(.03,.19);dx=r*cos(t);dy=r*sin(t);u=-sin(t)*.016;v=cos(t)*.016;z=h*U(.45,1.2)
   poly([(x-u,y-v,-.015),(x+u,y+v,-.015),(x+dx*.45+u*.72,y+dy*.45+v*.72,z*.62),(x+dx*.45-u*.72,y+dy*.45-v*.72,z*.62),(x+dx+.07,y+dy,z)],[(0,1,2,3),(3,2,4)],pick(greens))
  if j%26==0:
   c=pick(['fff0c4','e6a322','f2b126','ece1c9','9487cd'])
   pipe((x,y,0),(x+.09,y,h+.09),.008,'779237',n=4)
   for i in range(5):
    ball(x+.09+.031*cos(i*tau/5),y+.031*sin(i*tau/5),h+.09,.032,.027,.017,c,6)
   ball(x+.09,y,h+.11,.022,.022,.013,'ffb21d',6)
col('35  Orchard')
tree(-4.22,1.65,0,5.9);tree(4.77,1.2,0,5.8)
col('42  Split rail fence')
for i in range(5):
 x=-1.1-.29*i;y=1.35*i+.3
 box(x,y,.6,.145,.17,1.2,'705039:timber',.014,-.13)
 for z in [.47,.93]:
  if i<4:box(x+.016,y+.68,z,.11,1.51,.14,'966737:timber',.012,.207)
  ball(x+.04,y-.091,z,.024,.022,.024,'483938:metal')
col('44  Coopered oak cask')
def cask(x,y,w):
 for j in range(22):
  a=j*tau/22
  c=pick(['a96932:timber','805232:timber','a7733c:timber'])
  for k in range(6):
   pts=[(x+r*w*cos(t),y+r*w*sin(t),z*w) for z in (k/6,(k+1)/6) for r,t in [(d,a+o) for d,o in [(.267,.004),(.324+.058*sin(pi*z),.004),(.324+.058*sin(pi*z),tau/22-.004),(.267,tau/22-.004)]]]
   poly(pts,cubeF,c)
 for z in [.065,.27,.73,.94]:
  r=w*(.337+.058*sin(pi*z))
  pipe((x,y,(z-.03)*w),(x,y,(z+.03)*w),r,'484034:metal',n=32)
 pipe((x,y,.94*w),(x,y,.99*w),.305*w,'9c673a:wood',n=24)
cask(1.39,.92,1.01);cask(1.69,1.64,.86)
col('50  Foreground')
for x,y in [(-.97,-2.35),(1.12,-2.57),(-1.19,-1.21)]:spray(x,y,.08,.38,42)
hero('Kit-Suspicious',-.18,.16,2.77)
col('27  Creepers')
for X,Y,Z in [(-1.98,4.86,6.82),(-.56,5.17,6.75),(2.4,5.24,6.8),(-2,4.6,1.76)]:
 for m in range(7):
  x=X+U(-.38,.38);z=Z
  for k in range(random.randint(3,16)):
   a=(x,Y,z);x+=U(-.064,.064);z-=.102
   pipe(a,(x,Y,z),.009,'514623',n=5)
   for side in [-1,1]:leaf((x,Y,z),-.27 if side>0 else pi+.27,U(.06,.16),.05,pick(['557421','4a7e29','a8ae3d']),U(-1,-.35))
col('12  Beyond the arch')
for j in range(49):
 x=U(-2,12);y=U(11,19)
 if 4<x<5:continue
 h=U(.6,1.76)+.19*abs(x-4.5)
 pipe((x,y,0),(x,y,.5*h),.043,'85644a')
 for i in range(6):
  w=h*(.169-i*.019);z=h*(.36+i*.12)
  for l in range(9):
   a=l*tau/9+U(-.32,.32);d=w*U(.29,.68)
   px=x+d*cos(a);py=y+d*sin(a);pz=z+U(-.085,.085)*h
   ball(px,py,pz,.57*w,.58*w,.61*w,pick(["50703b:leaf","67803d:leaf","3f653b:leaf","496939:leaf"]),8)
for x in [1.43,6.45]:ball(x,13,-.32,2.62,5.8,.65,'8cad48:leaf',24)
