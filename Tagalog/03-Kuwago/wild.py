import bpy as b,math,random as rand,os,numpy as np
from math import *
from mathutils import Vector as V,Matrix
b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene
rand.seed(81);u=rand.uniform
vs=[];fs=[];colors=[];normals=[]
def save(name):
 d=b.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update()
 a=d.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='POINT');a.data.foreach_set('color',np.array(colors,'f').ravel());d.normals_split_custom_set_from_vertices(normals)
 d.materials.append(mat);o=b.data.objects.new(name,d);s.collection.objects.link(o)
 np.save('/tmp/'+name,np.column_stack((vs,normals,colors))[np.array(fs).flatten()].astype('f'))
 vs.clear();fs.clear();colors.clear();normals.clear();return o
mat=b.data.materials.new('Farm pigments');mat.use_nodes=True;n=mat.node_tree;attr=n.nodes.new('ShaderNodeVertexColor');attr.layer_name='Pigment';n.links.new(attr.outputs[0],n.nodes['Principled BSDF'].inputs[0])
def grid(points,ns,k,col,kind=0):
 i=len(vs);vs.extend(points);normals.extend(ns);colors.extend([(*col,kind)]*len(points))
 for j in range(len(points)-k):
  if j%k<k-1:
   a=j+i;fs.extend([(a,a+1,a+k),(a+k,a+1,a+k+1)])
def rot(a):return Matrix.Rotation(a,3,'Y')
def ell(p,r,col,ang=0,N=12,egg=0,k=0):
 v=[];ns=[];m=rot(ang)
 for j in range(N//2+1):
  a=j*2*pi/N-pi/2
  for i in range(N+1):
   q=i*tau/N;z=sin(a);w=cos(a)*(1-egg*z)
   f=[w*cos(q),w*sin(q),z]
   v.append(V(p)+m@V([x*y for x,y in zip(f,r)]));ns.append(m@V([x/y for x,y in zip(f,r)]).normalized())
 grid(v,ns,N+1,col,k)
def rod(a,b,r,col,R=None,N=8,k=0):
 if R==None:R=r
 d=V(b)-V(a);m=d.to_track_quat('Z','Y').to_matrix();v=[];ns=[]
 for p,f in [(a,0),(a,r),(b,R),(b,0)]:
  for i in range(N+1):
   q=i*tau/N;l=m@V((cos(q),sin(q),0));v.append(V(p)+l*f);ns.append(l if f else d.normalized()*(1 if p==b else -1))
 grid(v,ns,N+1,col,k)
def board(p,r,col,angle=0):
 m=rot(angle)
 for j in range(3):
  for f in [-1,1]:
   v=[];ns=[]
   for x,y in [(-1,-1),(1,-1),(-1,1),(1,1)]:
    a=[0,0,0];a[j]=f;ns.append(m@V(a));a[(j+1)%3]=x;a[(j+2)%3]=y;v.append(V(p)+m@V([q*w*.5 for q,w in zip(a,r)]))
   grid(v,ns,2,col,13)
def tint(col,a):return tuple(x*a for x in col)
wood=(.38,.128,.038);dark=(.126,.041,.015);gold=(.83,.46,.076);cream=(.96,.73,.39);red=(.72,.016,.014);green=(.046,.28,.061)
ink=(.012,.006,.009);iv=(1,.88,.67);tan=(.63,.32,.09);rose=(.73,.224,.18)
for j in range(9):
 x=(j-4)*.091;board((x,0,.35),(.09,.58,.7),tint(wood,u(.7,1.5)))
board((0,-.31,.033),(.93,.27,.068),dark)
for side in [-1,1]:
 board((.231*side,0,.786),(.552,.81,.059),(.18,.057,.022),side*.39)
 board((.231*side,-.412,.786),(.56,.045,.063),tan,side*.39)
 for j in range(8):
  y=-.37+.104*j;rod((0,y,.906),(.482*side,y,.71),.035,wood)
 for z in [.092,.59]:ell((side*.348,-.298,z),(.012,.01,.012),ink)
for j in range(7):board((0,-.01,.71+.023*j),(.8-.108*j,.52,.024),wood)
for r,y,col in [(.252,-.295,tan),(.228,-.304,dark),(.207,-.316,ink)]:ell((0,y,.374),(r,.013,r),col,N=48)
rod((0,-.29,.113),(0,-.634,.113),.025,tan)
save('House')
rod((0,0,0),(0,0,1),.079,wood,.068,18,13);save('Pole')
rod((0,0,0),(0,0,.386),.021,wood)
board((0,0,.38),(.18,.066,.067),(.135,.165,.193));rod((.049,0,.38),(.13,0,.38),.04,(.42,.44,.49));save('Hammer')
def plume(p,vec,w,col,angle=0):
 v=[];n=[];d=V(vec);m=V((cos(angle),sin(angle),0))
 for i in range(10):
  a=i/9
  for j in [-1,0,1]:
   v.append(V(p)+d*a+m*(j*w*(sin(a*pi)**.47))+V((0,.007*j*j,.009*sin(pi*a))))
   n.append(V((j*.32,-1,.14)).normalized())
 grid(v,n,3,col,14)
chest=(.88,.732,.526)
ell((0,.025,.01),(.155,.15,.253),tan,N=34)
ell((0,-.04,.0),(.141,.141,.233),chest,N=32)
for j in range(12):
 z=.211-j*.032
 for i in range(16):
  a=(i-7.5)*.185+.045*(j%2);r=.147*sqrt(1-(z/.254)**2)
  x=r*sin(a);y=-.044-r*cos(a)
  plume((x,y,z),(-.17*x,-.004,-.082),.022,tint(chest,u(.77,1.18)),a)
  if rand.random()<.41:ell((x*.93,y-.013,z-.035),(.0028,.003,.0048),dark,N=6)
for j in [-1,1]:
 for l in range(10):plume((j*.115,-.08+.019*l,.123),(j*.035,.127,-.422+.009*l),.041,tint(wood,u(.6,1.68)),1.22)
 rod((j*.068,0,-.153),(j*.078,-.063,-.277),.016,tan,.011)
 for i in range(-1,2):
  rod((j*.078,-.063,-.275),(j*.078+.027*i,-.124,-.285),.009,tan,.005)
  rod((j*.078+.027*i,-.124,-.285),(j*.077+.029*i,-.13,-.31),.005,ink,.0004)
save('Bird')
ell((0,.011,0),(.194,.155,.167),(.356,.165,.059),N=44)
for j in range(230):
 a=tau*j/230;x=.187*sin(a);z=.168*cos(a)-.048*exp(-35*sin(a)**2);r=u(.976,1.045)
 for inside,col in [(1,(.32,.108,.028)),(.91,(.951,.833,.666))]:
  v=[];ns=[]
  for h in range(15):
   q=h/14*inside*r
   for k in [-.015,.015]:
    v.append((q*(x+k*z)*(1+.21*z/.168),-.148-.012*(inside<1)-.026*q+.007*cos(4*a)*q,q*(z-k*x)))
    ns.append((x*2*q,-1,z*2*q))
  grid(v,ns,2,tint(col,u(.76,1.14)),14)
for j in [-1,1]:
 for r,y,col in [(.048,-.166,(.61,.398,.23)),(.039,-.168,(.245,.109,.037)),(.032,-.173,(.029,.013,.006)),(.026,-.18,(.004,.003,.004))]:
  ell((.071*j,y-.012,.016),(r,.011,r*1.12),col,.24*j,26)
 ell((.071*j-.008,-.203,.026),(.0055,.003,.006),iv,N=12,k=11)
 for i in range(34):plume((.016*j,-.191,.021),(j*u(.057,.105),.006,u(.030,.091)),.007,tint(iv,u(.71,1.06)))
rod((0,-.17,.012),(0,-.218,-.039),.018,(.774,.538,.27),.012,16)
rod((0,-.218,-.039),(0,-.209,-.091),.013,(.62,.376,.19),.001,14)
save('Face')
for j in range(3):
 for i in range(18):
  q=i/17;x=.076+.618*q;v=[];ns=[]
  for a in np.linspace(0,1,16):
   for k in [-1,0,1]:
    v.append((x+.25*q*a+.041*k*sin(pi*a)**.4,-.084+.37*a*(1-.4*q)-j*.056,.018*j-.086*q*q+.024*sin(pi*a)-.009*abs(k)))
    ns.append((.28*k,-.65,1))
  grid(v,ns,3,tint([cream,tan,wood][j],u(.65,1.23)),15)
save('Feathers')
# tapered muzzle and haunches
from scipy.interpolate import PchipInterpolator
prof=PchipInterpolator([-.179,-.145,-.082,.013,.083,.143,.18,.226,.248],[[0,0,-.027],[.068,.067,-.004],[.089,.092,.009],[.075,.076,.008],[.061,.061,.022],[.059,.056,.031],[.046,.045,.021],[.024,.024,.006],[.005,.004,.004]])
v=[];ns=[]
def surf(x,a):
 r,h,z=prof(x);return V((x,r*cos(a),z+h*sin(a)))
for x in np.linspace(-.179,.248,88):
 for a in np.linspace(0,tau,49):
  v.append(surf(x,a));ns.append(V((x*.95,cos(a),sin(a))).normalized())
grid(v,ns,49,(.166,.108,.071),16)
for l in range(8500):
 x=u(-.162,.228);a=u(0,tau);p=surf(x,a);no=V((0,cos(a),sin(a)));side=V((0,-sin(a),cos(a)))*.00195
 col=tint((.164,.105,.067) if sin(a)>-.37 else (.44,.343,.28),u(.48,1.8))
 end=p+no*u(.003,.008)+V((-u(.008,.026),0,-.003))
 grid([p-side,p+side,end,end],[no]*4,2,col,16)
for j in [-1,1]:
 ell((.099,j*.045,.089),(.033,.012,.043),dark,-.37,22)
 ell((.101,j*.051,.09),(.028,.009,.035),(.483,.176,.125),-.37,20)
 ell((.17,j*.048,.041),(.013,.011,.014),ink,N=20)
 ell((.174,j*.058,.046),(.003,.002,.003),iv,N=10,k=11)
 for i in range(8):rod((.218,j*.022,.008),(.25+u(-.06,.05),j*u(.065,.129),u(-.021,.055)),.00065,chest,.0001,4)
ell((.246,0,.004),(.008,.009,.007),rose)
for i in range(35):
 def tail(k):return (-.15-.011*k,.063*sin(k*.195),-.029-.052*min(1,k/8))
 rod(tail(i),tail(i+1),.009-i*.000215,(.38,.166,.111))
save('Rat')
ell((0,0,0),(.026,.017,.039),(.191,.117,.076),-.44,N=16);ell((.019,0,-.058),(.025,.012,.008),(.41,.17,.11),N=14);save('Leg')
for j in range(760):
 x=u(-8,8);y=u(1.15,12);h=u(.58,1.15)
 for l in range(7):
  a=u(0,tau);r=u(.08,.39);col=tint((.31,.445,.034),u(.48,1.44))
  grid([(x+r*cos(a)*q*q+f*.019*(1-q*.97),y+r*sin(a)*q*q,h*q) for q in [0,.55,.82,1] for f in [-1,1]],[(0,-.83,.55)]*8,2,col)
 rod((x,y,.16),(x+.08,y,h),.006,gold,N=3)
 for i in range(5):ell((x+.08+.025*i,y,h-.008*i*i),(.018,.019,.043),tint(gold,u(.85,1.32)),.68,6)
save('Rice')
for j in range(29):
 x=u(-14,14);y=u(8,11);h=u(2.6,5.4);rod((x,y,0),(x+.29,y,h),.106,dark,.064)
 for i in range(10):
  a=i*2.4
  grid([(x+.29+1.43*cos(a)*q+f*.192*sin(a)*sin(pi*q),y+1.43*sin(a)*q-f*.192*cos(a)*sin(pi*q),h+1.87*q-2.53*q*q+.31*sin(a)*q) for q in np.linspace(0,1,10) for f in [-1,1]],[(0,-.5,.87)]*20,2,tint(green,u(.43,1.17)))
save('Palms')
for i in range(12):ell((i*3-16,13.8,0),(4.7,1.66,u(1.5,4)),(.081,.232,.183),N=24)
save('Hills')
for o in s.objects:o.location={'Bird':(0,-.65,.466),'Face':(0,-.65,.772),'Rat':(1,-.4,.11),'Hammer':(-1,-.6,.1),'Feathers':(.14,-.65,.57)}.get(o.name,(0,0,0))
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Kuwago.blend'))
