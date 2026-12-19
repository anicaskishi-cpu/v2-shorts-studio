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
leafparts=[]
for i in range(11):
 a=i*2.4;l=rand(1.07,1.56);slope=1.72-i*.15
 u,v=np.meshgrid(np.linspace(-1,1,9),np.linspace(0,1,32))
 wleaf=.245*np.sin(pi*v)**.56
 for j in [6,15,19,25]:wleaf[j,0 if (j+i)%2 else -1]*=.23
 xx=v*l;yy=wleaf*u;zz=slope*v-.99*v*v-.075*abs(u)+.017*np.sin(v*51+i)*abs(u)
 m=Z(a)@T(0,0,2.37-i*.041)
 lp=paint(surface(np.stack([xx,yy,zz],2)),(rand(.076,.23),rand(.35,.61),.022),3,m)
 for j in range(7):
  def point(q):return (l*q,0,slope*q-.99*q*q)
  lp=np.vstack([lp,paint(lo,(.39,.6,.06),3,m@beam(point(j/7),point((j+1)/7),.021-.002*j))])
 leafparts.append(lp)
trunk=cyl(.153,2.27,(.113,.465,.041),27,.091)
base=cyl(.167,.461,(.122,.45,.039),27,.153)
layers=[]
for j in range(8):
 u,v=np.meshgrid(np.linspace(-1.54,1.54,27),np.linspace(0,1,18))
 r=.149-j*.015;v2=v*(.79+.15*np.cos(u)+.027*sin(j*2.1))
 layers.append(paint(surface(np.stack([np.sin(u)*r,-np.cos(u)*r,v2],2)),(.19+j*.067,.57+j*.032,.039+j*.041),27))
if os.getenv('SAVE'):
 for nm,A in [('New leaf canopy',np.vstack(leafparts)),('Harvested pseudostem',trunk),('Mother base',base)]:
  me=b.data.meshes.new(nm);me.from_pydata(A[:,:3].tolist(),[],np.arange(len(A)).reshape(-1,3).tolist());me.update();o=b.data.objects.new(nm,me);b.context.collection.objects.link(o);o.location=(.15,0,0 if nm=='Mother base' else .46)
  mat=b.data.materials.new(nm);mat.diffuse_color=(.27,.56,.063,1);me.materials.append(mat)
  if nm!='Mother base':
   for fr,ang in [(1,0),(90,0),(108,.16),(122,.72),(135,1.66),(140,1.59)]:
    o.rotation_euler.y=ang;o.keyframe_insert('rotation_euler',frame=fr)
 b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Suhi.blend'),compress=True);sys.exit()
leaves=list(map(vao,leafparts));shaft=vao(trunk);stump=vao(base);wrap=list(map(vao,layers))
disk=vao(cyl(.151,.083,(.187,.56,.055)))
log=vao(cyl(.196,.5,(.11,.49,.039),27))
@lru_cache(None)
def blob(col):return vao(paint(mid,col,26))
def ell(m,x,y,z,rx,ry,rz,col,rot=I):draw(blob(col),m@T(x,y,z)@rot@D(rx,ry,rz))
def crown(m,dry=0,wind=0):
 for i,g in enumerate(leaves):
  rot=Z(i*2.4)@R(.032*sin(t*3+i)+dry*(.66+i*.035)+wind*sin(i+t*7))@Z(-i*2.4)
  draw(g,m@T(0,0,2.15)@rot@T(0,0,-2.15))
def stage():
 if not underground:draw(ground)
 else:draw(ground,T(0,9,0)@D(1,.37,1))
underground=False
shadow.use();tex.use(2);put('C',L);ctx.clear();p['depth']=True;stage();p['depth']=False;out.use();depthTex.use(2)
soilWall=np.array([[-6,.28,-4],[6,.28,-4],[6,.28,0],[-6,.28,-4],[6,.28,0],[-6,.28,0]])
wall=vao(np.column_stack([soilWall,np.tile([0,-1,.2,.3,.2,.1,29],(6,1))]))
roots=[]
for j in range(17):
 x=.15+rand(-.18,.18);z=-.209;dx=rand(-.082,.082)
 for i in range(13):
  a=(x,.02,z);x+=dx+.026*sin(2*i+j);z-=rand(.018,.079)
  roots.append(paint(lo,(.76,.46,.19),0,beam(a,(x,.02,z),.013-.00073*i)))
for i in range(180):
 x=rand(-1.7,1.7);z=rand(-1.14,-.012)
 roots.append(paint(lo,(rand(.11,.29),.064,.022),0,T(x,.24,z)@D(rand(.02,.071),.05,rand(.012,.054))))
rootsV=vao(np.vstack(roots))
def plant(x,y,v,dry=0,fr=0):
 m=T(x,y,0)@D(v**.71,v**.71,v)
 draw(shaft,m@D(1,1,1.17));crown(m@T(0,0,.36),dry)
 if fr>0:
  line(m@V((0,0,2.66)),m@V((.375,-.78,2.46)),.023*v,green)
  draw(bunch,m@T(.375,-.78,2.46)@D(fr*.8,fr*.8,fr*.8)@T(-.36,0,-2.46))
def under(q):
 draw(wall);draw(rootsV)
 ell(I,.15,0,-.145,.229,.191,.179,(.59,.395,.127))
 for i in range(3):ell(I,.15,0,-.091+.032*i,.218-.032*i,.175-.016*i,.043,(.42-.1*i,.38+.047*i,.056))
 ell(I,.37,0,-.091,.108,.1,.085,(.77,.61,.14))
 ell(I,.426,0,-.054,.044,.048,.077,(.56,.68,.03),R(.37))
 draw(stump,T(.15,0,0))
 plant(.454,0,.016+.23*q)
def chips(t):
 for j in range(36):
  a=j*2.4;r=.21+.07*(j%4)
  x=.42+r*cos(a);y=r*sin(a)
  z=max(0,1-((t-79.47-.025*j)*1.83)**2) if t>=79.47+.025*j else 1
  if z<1:ell(I,x,y,z+.022,.051,.022,.021,(.29,.58,.079),Z(a+z*11))
def chop(t):
 q=(t-76.85)*2.18;d=q%1;i=int(q)
 hand=(-.31,-.212,.51+.446*(1-E(d,.3,.66)+E(d,.7,1)))
 actor(5,-.599,'Focus','hips',y=.024,hand=hand,lean=.08)
 draw(bolo,T(*hand)@R(.21-1.16*(1-E(d,.3,.66)+E(d,.7,1))))
 for j in range(9):
  u=E(q,j+.66,j+1.5);x=.086*(j-i)-.031-.014*d
  if j<i:x=-.21-.036*j
  draw(disk,T(x,-.027-.284*u,.153+.11*sin(u*pi))@R(pi/2+u*1.13))
def explain(t,e):
 global underground
 underground=58.35<=t<65.05
 cuts=[(6.3,1.27,1.33,1.5,-.65),(9.58,.39,1.01,5.24,-.26),(11,1.27,1.33,1.41,-.65),(12.4,-.52,1.33,1.45,-.19),(14.29,.08,1.02,3.28),(16.64,-.53,1.29,1.51,-.19),(18.68,.59,1.29,1.52,-.28),(20.37,.12,.42,1.29),(22.05,.08,1.42,4.26),(24.9,0,2.44,3.58),(26.29,.16,.79,2.17),(28.4,.09,1.32,1.87),(30.93,0,1.14,2.12),(33.1,0,1.13,2.61),(36.4,0,1.17,1.42),(38.61,0,1.47,.69),(39.92,.09,1.35,3.73),(42.4,.38,1.96,2.17,-.78),(44.65,.23,1.78,2.93),(46.14,0,1.51,3.79),(47.4,.07,1.98,3.15),(50.4,.57,1.34,1.55,-.24),(52.92,.13,.4,1.39),(55.4,.426,.37,1.31),(56.91,.43,.54,1.71),(58.35,.21,-.162,1.48),(59.69,.19,-.148,1.06),(62.4,.34,-.067,.79),(65.05,.39,.62,2.37),(66.4,.06,.81,3.44),(68,.03,.426,1.91),(70.74,.415,.57,1.94),(73,.439,1.69,4.45),(75.4,-.54,1.32,1.41,-.19),(76.85,-.25,.71,2.44),(78.22,-.047,.28,1.28),(79.62,.41,.27,1.79),(81.38,.44,.213,1.14),(83.11,.39,.45,1.88),(84.4,.61,1.3,1.53,-.22),(86.14,.05,1.03,3.36),(87.34,-.536,1.36,1.47,-.19),(88.48,-.54,1.3,1.43,-.18),(90.24,.06,1.07,3.55),(91.44,.626,1.28,1.63,-.22),(93.25,-.55,1.26,1.61,-.17),(95.4,0,1.09,3.74),(97.71,0,1.18,3.65),(101,)]
 i=next(j for j,cut in enumerate(cuts) if cut[0]>t);a,x,z,d,*y=cuts[i-1];b=cuts[i][0];l=(t-a)/(b-a);q=e(a,min(b,a+.68))
 rise=.1+.14*(1-l)
 if underground:rise=.073
 if a in [30.93,38.61,68,78.22,79.62,81.38]:rise=.67+.49*q
 if a==38.61:rise=1.38
 if a==30.93:rise=.24
 if a==33.1:rise=.53
 if a==42.4:rise=-.13
 if a==24.9:rise=-.29
 if a==58.35:z+=.69*(1-q)
 if a==73:rise=.15+.73*l
 ang=(-1)**i*(.32-.39*q-.28*l)
 if a==33.1:ang=-.5+1.35*l
 if t>=98:
  f=e(98.12,100.5);camera(0,f*2,1.15+1.1*f,3.53+6.58*f,-.21+.45*f,.1+1.02*f,58)
 else:camera(x,y[0] if y else 0,z,d*(1+.27*(1-q)-.075*l),ang,rise,54)
 if underground:under(e(62.31,65.05));return
 if 22.05<=t<30.93:
  plant(.05,0,1);return
 if 30.93<=t<39.92:
  spread=e(31.05,33.87)-e(35.28,37.64)
  for j in range(8):
   a1=pi*(j%2)+.46*j
   draw(wrap[j],T(0,0,.705)@Z(a1)@X(-spread*(.96-j*.121)))
  return
 if 39.92<=t<50.4:
  dry=e(46.2,50.34);p['ripe']=e(43.25,46.1)
  plant(0,0,1,dry,(.37+.63*e(40.8,43.03))*(1-e(46.26,47.17)))
  return
 if 76.85<=t<79.62:chop(t);return
 draw(stump,T(.15,0,0))
 if t<12.4 or 66.4<=t<70.74:
  m=T(.15,0,.46)@R(1.677)
  if t>=66.4:m=T(0,3.9*e(67.24,70.44),0)@m
  draw(shaft,m);crown(m)
 if t>=52.92:
  scale=.035+.219*e(55.37,57.99) if t<66.4 else .211+.79*e(70.74,74.78) if t<75.4 else .206
  plant(.45,.04,scale,fr=e(73.03,75.34) if 73<=t<75.4 else 0)
 if 79.62<=t<84.4:chips(t)
 if 52.92<=t<75.4 and not 66.4<=t<70.74 or 79.62<=t<84.4:return
 xx=1.27 if t<12.4 else .616;yy=-.68 if t<12.4 else -.245
 wave=t>=97.71
 mood='say' if 12.4<=t<18.68 or 75.4<=t<76.85 or 88.48<=t<100 else 'Laugh' if 86<t<88.48 else 'Smile'
 pose='up' if wave else 'point' if mood=='say' else 'hips'
 actor(5,-.56,mood,pose,y=-.18,lean=.054*sin(5*t),look=.72 if t<88 else 0,hand=(-.43,-.54,1.06) if 88.48<t<90.22 else None)
 actor(3,xx,'say' if 6.6<t<12.4 or 18.68<t<20.37 or 50.4<t<52.92 or 84.4<t<87.33 else 'Laugh' if t>87 else 'Worried' if t<18 else 'Smile','up' if wave or t<8.3 else 'scratch' if t<21 or 50<t<53 else 'laugh',y=yy,look=-.7 if t<88 else 0)
 shadowAt(-.56,-.18,.24);shadowAt(xx,yy,.24)
