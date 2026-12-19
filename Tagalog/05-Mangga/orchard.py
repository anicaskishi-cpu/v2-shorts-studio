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
trees=[];small=[]
def leaf(x,y,z,a,size):
 m=T(x,y,z)@Z(a)@R(.97+rand(-.36,.34))@D(.081*size,.025*size,.34*size)
 trees.append(paint(lo,(rand(.046,.21),rand(.25,.56),.017),3,m))
for Y in [1.9,5.6,9.7,14]:
 for A in [-5.4,-1.96,2.25,6]:
  x=A+rand(-.35,.35);y=Y+rand(-.36,.36)
  trees.append(paint(mid,brown,13,beam((x,y,-.34),(x+.21,y,2.74),.19)))
  for j in range(7):
   a=j*2.4;u=x+1.07*cos(a);v=y+sin(a);z=rand(2.35,3.7)
   trees.append(paint(lo,brown,13,beam((x,y,1.1),(u,v,z),.09)))
   trees.append(paint(lo,(.034,.17,.017),3,T(u,v,z+.28)@D(.86,.89,.79)))
   for k in range(15 if Y>3 else 46):
    q=rand(0,6.28);d=rand(.28,1);leaf(u+d*cos(q),v+d*sin(q),z+rand(-.39,.98),q,1.29)
   for k in range(3):
    f=u+rand(-.51,.51);g=v-.43;height=z-rand(.44,.72)
    trees.append(paint(lo,(.48,.62,.02),4,T(f,g,height)@D(.106,.1,.168)))
    trees.append(paint(lo,green,3,beam((f,g,height),(u,v,z+.2),.012)))
for i in range(900):
 x=rand(-7,7);y=rand(-3,12)
 if abs(x)<.86:continue
 trees.append(paint(lo,(.22,rand(.21,.59),.022),3,T(x,y,.061)@Z(rand(0,7))@R(rand(-.69,.69))@D(.03,.019,rand(.09,.31))))
for i in range(12):trees.append(paint(lo,(.047,.255,.185),0,T(i*3-17,16,0)@D(4,2,rand(2.8,5))))
trees.append(paint(mid,brown,13,beam((-1.9,1.85,1.69),(.41,.02,2.02),.073)))
for j in range(29):
 a=j*2.4;leaf(.07+.33*cos(a),.08+.26*sin(a),2.04+rand(-.1,.21),a,1.02)
forest=np.concatenate(trees)
if os.getenv('SAVE'):
 b.ops.wm.read_factory_settings(use_empty=True)
 for name,v in [('Orchard',forest),('Carabao mango',paint(mango,green,20,T(0,0,1.36)@D(.145,.127,.215)))]:
  me=b.data.meshes.new(name);me.from_pydata(v[:,:3].tolist(),[],np.arange(len(v)).reshape(-1,3).tolist());me.update()
  o=b.data.objects.new(name,me);b.context.collection.objects.link(o)
  col=me.color_attributes.new(name='Garden',type='FLOAT_COLOR',domain='POINT');col.data.foreach_set('color',np.column_stack((v[:,6:9],np.ones(len(v)))).astype('f').ravel())
  mat=b.data.materials.new(name);mat.use_nodes=True;nt=mat.node_tree;q=nt.nodes.new('ShaderNodeVertexColor');q.layer_name='Garden';nt.links.new(q.outputs['Color'],nt.nodes.get('Principled BSDF').inputs[0]);me.materials.append(mat)
 b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Mangga.blend'),compress=True);sys.exit()
grove=vao(forest)
def stage():
 draw(ground);draw(grove)
shadow.use();tex.use(2);put('C',L);ctx.clear();p['depth']=True;stage();p['depth']=False;out.use();depthTex.use(2)
fruitMesh=vao(paint(mango,green,20));pulp=vao(paint(mango,(1,.45,.018),22))
@lru_cache(None)
def sphere(col,k=0):return vao(paint(mid,col,k))
def egg(m,x,y,z,a,b,c,col,k=0,rot=I):draw(sphere(col,k),m@T(x,y,z)@rot@D(a,b,c))
def rod(m,a,b,r,col):draw(sphere(col),m@beam(a,b,r))
def fly(m,flap,sting=0):
 egg(m,0,0,0,.137,.105,.121,dark)
 egg(m,-.142,0,.026,.082,.109,.089,straw)
 egg(m,.198,0,-.022,.159,.103,.098,amber,0,R(.25))
 for i in range(3):egg(m,.11+.077*i,0,-.01-.019*i,.018,.105-i*.006,.098-i*.003,dark,0,R(.23))
 for d in [-1,1]:
  egg(m,-.157,.073*d,.044,.078,.061,.078,(.018,.16,.108),24)
  egg(m,-.18,.123*d,.068,.019,.012,.022,(.79,.99,.97),26)
  rod(m,(-.18,.024*d,.06),(-.29,.064*d,.132),.006,dark)
  egg(m,0,.097*d,0,.103,.017,.027,lemon)
  for j in [-1,0,1]:
   p1=(j*.081,d*.06,-.043);p2=(j*.166,d*.161,-.028);p3=(j*.212,d*.219,-.214);p4=(j*.256-.017,d*.242,-.223)
   rod(m,p1,p2,.012,dark);rod(m,p2,p3,.009,straw);rod(m,p3,p4,.008,dark)
 rod(m,(.316,0,-.066),(.394,0,-.13-.25*sting),.016,dark)
 for d in [-1,1]:
  wm=m@T(0,.047*d,.071)@Z(d*(1.01 if 30<=t<35.34 else .56))@R(-.36-flap)
  ctx.enable(gl.BLEND);ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
  egg(wm,.215,0,0,.24,.099,.009,(.5,.73,.8),25)
  ctx.disable(gl.BLEND)
  for a in [-1,1]:
   rod(wm,(0,0,.007),(.24,.083*a,.008),.004,brown);rod(wm,(.24,.083*a,.008),(.44,0,.007),.003,brown)
  rod(wm,(.09,.028,.008),(.376,-.043,.007),.003,brown)
def sheet():
 u,v=np.meshgrid(np.linspace(0,2*pi,81),np.linspace(-.5,.5,25))
 r=(1-.63*np.exp(-((v-.409)*17)**2))*(.46+.016*np.sin(u*14+v*2))
 return surface(np.stack((r*np.cos(u),r*np.sin(u),v+.011*np.sin(9*u)),2))
bag=vao(paint(sheet(),(.8,.8,.8),21))
