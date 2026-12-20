import random
random.seed(175);rand=random.uniform
Z=lambda a:Matrix.Rotation(a,4,'Z')
X=lambda a:Matrix.Rotation(a,4,'X')
def unit(q,r=0):
 a=np.linspace(-pi/2,pi/2,q+1);u,v=np.meshgrid(np.linspace(0,2*pi,2*q+1),a)
 z=np.sin(v);x=np.cos(u)*np.cos(v);y=np.sin(u)*np.cos(v)
 if r==1:x=x*(.94+.15*z)+.29*z*z-.075;y=y*(1+.13*z)
 a=np.stack([x,y,z],2);return surface(a)
def surface(a):
 y,x,_=a.shape;norm=np.cross(np.gradient(a,axis=1),np.gradient(a,axis=0));norm/=np.maximum(np.linalg.norm(norm,axis=2,keepdims=True),1e-24)
 i=np.arange(x*y).reshape(y,x)[:-1,:-1].ravel()
 return (np.concatenate([a,norm],2).reshape(-1,6))[(i[:,None]+np.array([0,1,x,x,1,x+1])).flatten()]
def paint(shape,col,k=0,m=I):
 A=np.array(m);N=A[:3,:3];return np.column_stack((shape[:,:3]@N.T+A[:3,3],shape[:,3:]@np.linalg.inv(N),np.tile([*col,k],(len(shape),1)))).astype('f')
lo=unit(3);mid=unit(8);hi=unit(18);mango=unit(30,1)
green=(.11,.37,.024);brown=(.16,.063,.019);straw=(.91,.49,.046);amber=(.93,.31,.011);dark=(.02,.011,.008);lemon=(1.,.77,.06)
def beam(a,b,r):
 v=V(b)-V(a);return T(*((V(a)+V(b))/2))@v.to_track_quat('Z','Y').to_matrix().to_4x4()@D(r,r,.61*v.length)
def cyl(r,h,col,k=27,r2=None):
 u,v=np.meshgrid(np.linspace(0,2*pi,53),[0.,.006,.98,.995,1.])
 radius=r*(1-v)+(r if r2 is None else r2)*v
 wall=surface(np.stack([radius*np.cos(u),radius*np.sin(u),h*v],2))
 q=np.linspace(0,2*pi,53);d=np.stack([np.cos(q),np.sin(q),np.zeros_like(q)],1)
 tri=np.stack([d[:-1],d[1:],np.zeros_like(d[1:])],1).reshape(-1,3)
 cap=lambda z,rr:np.column_stack([tri*rr+[0,0,z],np.tile([0.,0.,1.],(len(tri),1))])
 return np.vstack([paint(wall,col,k),paint(cap(h,r if r2 is None else r2),(.76,.91,.51),28),paint(cap(0,r),(.66,.69,.24),28)])
def tree(high):
 items=[cyl(.211,4.12,(.36,.19,.073),30,.135)]
 for j in range(13 if high else 9):
  rot=Z(j*2.4)
  slope=1.52-.183*j
  def rib(u):return (2.4*u,0,4.06+slope*u-1.18*u*u)
  for l in range(6):items.append(paint(lo,(.29,.46,.026),3,rot@beam(rib(l/6),rib((l+1)/6),.039-l*.005)))
  for d in [-1,1]:
   for u in np.linspace(.045,.983,31 if high else 17):
    x,_,z=rib(u);length=sin(u*pi)**.65*rand(.52,.75)+.11
    a=np.array([[[x-.055,0,z],[x+.055,0,z+.012]],[[x+.082,d*length*.52,z-.086],[x+.211,d*length*.52,z-.08]],[[x+.32,d*length,z-.48*length],[x+.343,d*length,z-.48*length]]])
    if not high:a[1,0,0]-=.07;a[1,1,0]+=.05
    items.append(paint(surface(a),(rand(.039,.178),rand(.19,.46),.012),3,rot))
 return np.vstack(items)
palm=tree(True);low=tree(False)
def nuts(count):
 parts=[]
 for j in range(count):
  a=j*2.4;u=.313+.061*sin(j);x=u*cos(a);y=u*sin(a);z=3.71+.19*cos(j*4.13)
  parts.append(paint(mid,(.31+.06*cos(j),.53+.12*sin(j),.019),32,T(x,y,z)@Z(a)@R(-.32)@D(.156,.147,.191)))
  parts.append(paint(lo,green,3,beam((0,0,4.06),(x,y,z+.114),.024)))
 return np.vstack(parts)
palmV=vao(palm);fresh=vao(nuts(11));few=vao(nuts(2))
far=[];low=np.vstack([low,nuts(5)])
for y in [2.6,6.1,10.1,14]:
 for x in [-7,-4.6,-2.53,.93,3.8,6.6]:
  a=low.copy();u=rand(.89,1.45);a[:,:3]*=u;a[:,0]+=x+rand(-.86,.86)+a[:,2]*rand(-.2,.22);a[:,1]+=y+rand(-.37,.37);far.append(a)
for i in range(17):far.append(paint(lo,(.067,.276,.085),3,T(-12+i*1.54,9,0)@D(2.2,1.52,rand(1,2.1))))
for i in range(1170):
 x,y=rand(-7,7),rand(-2,8)
 if -1.1<x<1.5 and y<1:continue
 far.append(paint(lo,(.18,rand(.22,.58),.025),3,T(x,y,.075)@Z(rand(0,6))@R(rand(-.91,.91))@D(.057,.015,rand(.12,.38))))
far=np.vstack(far);field=vao(far)
u,v=np.meshgrid(np.linspace(-.5,.5,44),np.linspace(-.5,.5,24))
wrapper=surface(np.stack([u*(.96+.036*np.cos(21*v)),(-.213+.57*u*u)*(.1+np.maximum(0,1-4*v*v)**.31)+.014*np.sin(21*u+9*v),v],2))
packet=vao(paint(wrapper,(1,1,1),31))
if os.getenv('SAVE'):
 b.ops.wm.read_factory_settings(use_empty=True)
 for nm,A in [('Coconut grove',far),('Coconut palm',np.vstack([palm,nuts(11)])),('Salt pouch',paint(wrapper,(.06,.42,.91),31,T(0,-.33,1)@D(.33,.24,.412)))]:
  me=b.data.meshes.new(nm);me.from_pydata(A[:,:3].tolist(),[],np.arange(len(A)).reshape(-1,3).tolist());me.update()
  o=b.data.objects.new(nm,me);b.context.collection.objects.link(o)
  col=me.color_attributes.new(name='Color',type='FLOAT_COLOR',domain='POINT');col.data.foreach_set('color',np.column_stack([A[:,6:9],np.ones(len(A))]).astype('f').ravel())
  mat=b.data.materials.new(nm);nt=mat.node_tree;q=nt.nodes.new('ShaderNodeVertexColor');q.layer_name='Color';nt.links.new(q.outputs['Color'],nt.nodes.get('Principled BSDF').inputs[0]);me.materials.append(mat)
  if nm=='Salt pouch':
   for f,a in [(1,0),(27,0),(44,1.74),(112,1.67),(142,0)]:
    o.rotation_euler.y=a;o.keyframe_insert('rotation_euler',frame=f)
 b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Niyog.blend'),compress=True);sys.exit()
underground=False
def stage():
 if not underground:draw(ground);draw(field)
shadow.use();tex.use(2);put('C',L);ctx.clear();p['depth']=True;stage();p['depth']=False;out.use();depthTex.use(2)
@lru_cache(None)
def blob(col,k):return vao(paint(mid,col,k))
def ell(m,x,y,z,rx,ry,rz,col,k=26,rot=I):draw(blob(col,k),m@T(x,y,z)@rot@D(rx,ry,rz))
def palmAt(x=0,y=.6,healthy=True,h=1):
 m=T(x,y,0)@D(h,h,h);draw(palmV,m);draw(fresh if healthy else few,m)
 if not underground:shadowAt(x,y,.37)
def cuboid():
 corners=np.array([[i,j,k] for i in (-1,1) for j in (-1,1) for k in (-1,1)])
 res=[]
 for face in [[0,1,3,2],[4,5,7,6],[0,1,5,4],[2,3,7,6],[0,2,6,4],[1,3,7,5]]:
  v=corners[np.array(face)[[0,1,2,0,2,3]]];res.append(np.column_stack([v,np.tile(v[:3].mean(0).round(),(6,1))]))
 return np.vstack(res)
cube=cuboid();crystal=vao(paint(cube,(.89,.969,.99),26))
particles=np.array([[rand(0,1),rand(-1,1),rand(-1,1),rand(.0024,.0052)] for _ in range(305)])
granules=np.vstack([paint(cube,(.97,.96,.92),26,R(i*1.7)@Z(i*3.2)@D(r,r,r)) for i,(_,j,k,r) in enumerate(particles)])
grainBuf=ctx.buffer(reserve=granules.nbytes);grains=ctx.vertex_array(p,[(grainBuf,'3f 3f 3f 1f','pos','nor','col','kind')])
def pour(start,finish):
 birth,dx,dy,r=particles.T
 age=t-(start+birth*(finish-start));q=np.minimum(.416,np.maximum(0,age))
 x=.035+.34*q+dx*(.012+.19*q);y=-.31+dy*(.034+.12*q)
 zz=.799+.036*dx-4.91*q*q;zz=np.maximum(zz,.01+r*3)+np.where((age>.416)&(age<.55),.032*np.sin((age-.416)*pi/.134),0)
 v=granules.copy();v[:,:3]+=np.repeat(np.stack([x,y,np.where(age>0,zz,-5)],1),36,axis=0)
 grainBuf.write(v.tobytes());grains.render()
def sachet(a,tear=0):
 m=T(-.163,-.31,.986-.179*a)@R(1.74*a)
 draw(packet,m@D(.322,.26,.421))
 strip=m@T(.013+.18*tear,0,.219+.089*sin(tear*pi))@R(.83*tear)
 if tear<.999:ell(strip,0,0,0,.172,.01,.014,(.045,.42,.78))
 return tuple(m@V((-.117,-.066,-.055))),tuple(strip@V((.075,-.036,0)))
def pair(first='Ready',second='Ready',pose='hips',pose2='rest',h1=None,h2=None,x2=.56,walk=0,look=.58):
 actor(5,-.54,first,pose,y=-.164,hand=h1,other=h2,look=look,lean=.038*sin(4*t))
 actor(3,x2,second,pose2,y=-.088,walk=walk,look=-look,lean=.027*cos(t*4))
 for x in [-.54,x2]:shadowAt(x,-.12,.19)
