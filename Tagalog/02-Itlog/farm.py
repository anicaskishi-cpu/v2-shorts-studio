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
# raised coop, lapped timber walls and tiled gables
for x in [-.24,1.04]:
 for y in [.16,1.13]:
  board((x,y,.88),(.096,.105,1.76),dark)
  for z in [.55,1.37,1.61]:ell((x,y-.055,z),(.012,.007,.012),(.07,.062,.06))
for j in range(13):
 x=-.24+j*.107;board((x,.65,.573),(.103,1.14,.076),tint(wood,u(.7,1.2)))
 board((x,1.15,1.15),(.104,.055,1.21),tint(wood,u(.45,.85)))
for side in [-1,1]:
 for j in range(8):board((.4+.64*side,.69,.72+j*.12),(.055,1.01,.108),tint(wood,u(.75,1.3)))
 for j in range(16):
  y=-.09+j*.096;col=tint((.57,.084,.029),u(.7,1.13))
  board((.4+.403*side,y,1.931),(.947,.103,.06),col,side*.49)
  rod((.4,y,2.182),(.4+.854*side,y,1.73),.044,col,.05,10)
 board((.4+.415*side,-.147,1.92),(.989,.084,.102),cream,side*.49)
rod((.4,-.2,2.22),(.4,1.42,2.22),.07,red)
for z in [.56,1.63]:board((.4,.089,z),(1.43,.105,.136),wood)
for j in range(8):
 x=-.22+.177*j;board((x,.113,1.696),(.168,.05,.13+(.62-abs(.4-x))*.48),wood)
# woven nest
def weave(x,y,z,r,h,handle=False):
 for j in range(11):
  f=j/10;w=r*(.74+.26*f)
  for i in range(38):
   def pt(k):
    a=k*tau/38;d=w+.006*cos(pi*(j+k));return (x+d*cos(a),y+d*.84*sin(a),z+h*f)
   rod(pt(i),pt(i+1),h*.057,tint(gold,.56+.22*(j%2)),N=5)
 for i in range(19):
  a=tau*i/19;rod((x+.73*r*cos(a),y+.62*r*sin(a),z),(x+r*cos(a),y+r*.84*sin(a),z+h),.012,wood)
 if handle:
  for i in range(24):
   def p(k):return (x+r*cos(k*pi/24),y,z+h+.36*sin(k*pi/24))
   rod(p(i),p(i+1),.016,wood)
weave(.4,.435,.604,.461,.157)
for i in range(380):
 a=u(0,tau);r=u(.07,.434);x=.4+r*cos(a);y=.435+r*.82*sin(a);z=.706+.069*(r/.43)**3+u(-.022,.018)
 rod((x,y,z),(x-.157*sin(a),y+.16*cos(a),z+u(-.07,.047)),.0058,tint(gold,u(.51,1.5)),.002,4)
save('Coop')
weave(0,0,0,.315,.22,True);save('Basket')
# bamboo rails and rustic fence
for j in range(93):
 x=-9+j*.197;y=3.1+.22*sin(3*x);h=u(1.05,1.45);col=tint((.49,.33,.093),u(.5,1.2))
 rod((x,y,0),(x,y,h),.083,col,.077)
 for z in [.34,.74,1.095]:rod((x,y,z),(x,y,z+.026),.087,dark)
for z in [.26,.93]:rod((-9,2.79,z),(9,2.79,z),.066,wood)
for j in range(350):
 x=u(-6,6);y=u(1.43,2.68)
 for i in range(4):
  a=u(0,tau);rod((x,y,0),(x+.15*cos(a),y+.15*sin(a),u(.07,.39)),.019,tint(green,u(.55,2)),.001,4)
for i in range(180):
 x=u(-6,6);y=u(-.94,1.62);rod((x,y,.005),(x+u(-.18,.18),y+.1,.008),.005,tint(gold,u(.5,1.2)),.003,4)
save('Fence')
for j in range(15):
 a=u(0,tau);h=u(.22,.61);r=u(.12,.41)
 rod((0,0,0),(r*cos(a),r*sin(a),h),.01,green)
 ell((r*cos(a),r*sin(a),h),(.115,.059,.218),tint(green,u(.65,2)),sin(a)*1.38)
save('Bush')
for j in range(4):
 for i in range(4-j):
  x=(i-(3-j)/2)*.215;z=.104+j*.18
  rod((x,0,z),(x,.87,z),.103,tint(dark,u(.65,1.6)),N=14)
  for k in range(5):rod((x,-.003-k*.002,z),(x,-.005-k*.002,z),.085-.018*k,tint(wood,1.6-.37*(k%2)),N=14)
save('Logs')
for i in range(21):ell((u(-.37,.37),u(-.21,.21),.004),(.18,.14,u(.012,.04)),tint((.121,.046,.016),u(.75,1.1)),N=10)
save('Mud')
ell((0,0,0),(.074,.074,.104),(.952,.899,.756),N=36,egg=.15);save('Dummy')
ell((0,0,0),(.073,.073,.102),(.85,.463,.209),N=32,egg=.16);save('Egg')
# red hen facing right
rust=(.63,.145,.028);umber=(.24,.044,.009);black=(.009,.018,.022)
ell((0,0,.32),(.269,.178,.22),rust,.24,22)
ell((.154,0,.47),(.126,.129,.196),(.861,.313,.04),.33,18)
for i in range(8):
 a=i*tau/8;ell((.15+.098*cos(a),.097*sin(a),.467),(.047,.043,.125),tint(gold,u(.51,.89)),.28)
for j in range(5):ell((-.234,.036*(j-2),.453),(.062,.037,.218-abs(j-2)*.024),tint((.018,.065,.061),u(.55,1.6)),-.78+.1*j)
save('Hen')
for j in range(3):
 for i in range(7-j):
  ell((-.18+i*.041,-.139-.023*j,.272+j*.054),(.105,.024,.043),tint(umber if j==0 else rust,.6+.08*i),-.41,10)
save('Wing')
ell((0,0,0),(.111,.097,.112),rust,N=22)
for j in range(4):ell((-.072+j*.041,0,.102),(.036,.023,.047+.023*sin(j)),red,-.34)
for q in [-1,1]:
 ell((.049,q*.039,-.091),(.031,.023,.06),red)
 ell((.043,q*.087,.019),(.024,.012,.024),gold)
 ell((.045,q*.096,.019),(.017,.007,.017),black)
 ell((.052,q*.102,.024),(.005,.003,.005),cream)
rod((.089,0,-.016),(.189,0,-.039),.043,gold,.002,9);save('Head')
rod((0,0,.18),(0,0,.026),.015,gold)
for j in [-1,0,1]:rod((0,0,.025),(.075-j*j*.018,.045*j,.01),.011,gold,.004)
save('Foot')
for o in s.objects:
 if o.name in ['Hen','Wing','Head','Foot']:o.location.x=-.64
 if o.name=='Head':o.location+=V((.208,0,.615))
 if o.name in ['Egg','Dummy']:o.location=(.27 if o.name=='Egg' else .52,.25,.828)
 if o.name in ['Bush','Logs','Mud','Basket']:o.location.x={'Bush':-2,'Logs':2,'Mud':3,'Basket':-.9}[o.name]
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Pugad.blend'))
