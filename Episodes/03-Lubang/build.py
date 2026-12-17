from pathlib import Path
here=Path(__file__).resolve().parent
lib=(here.parents[1]/'Locations/source/build.py').read_text()
exec(lib[:lib.index('def hero(')].replace('name=sys.argv[1]',"name='Jungle'").replace('segments=2','segments=1'))
s.frame_end=1080
col('00  Horizon');sky();sun((-4,-3,6),4.8,'ffdfac',6);flush()
ca=b.data.cameras.new('Vertical');cam=add('Dolly',ca);s.camera=cam;ca.sensor_fit='VERTICAL';ca.sensor_height=36;ca.clip_start=.025
groups={}
def start(n):
 col('03  '+n);groups[n]=add(n,None)
def finish(n):
 flush()
 for o in C.objects:
  if o!=groups[n] and not o.parent:o.parent=groups[n]
def label(x,y,z,msg,r,c='352222',flat=True):
 d=b.data.curves.new(msg,'FONT');d.body=msg;d.align_x=d.align_y='CENTER';d.size=r;d.offset=.009*r
 o=add(msg,d);o.location=(x,y,z);o.rotation_euler.x=0 if flat else pi/2;d.materials.append(material(c));return o
wood=['865130:wood','985839:wood','77402b:wood','ab7345:wood']
leafs=['264b30:leaf','3c732e:leaf','688c2b:leaf','829f39:leaf','a8b242:leaf','396842:leaf']
gold='e6a441:brass';dark='28262a:metal';ivory='ffe7b4';red='b32e1b'
def frond(p,a,l,q,h,c,split=True):
 x,y,z=p
 def at(t,w=0):
  return x+cos(a)*l*t-sin(a)*w,y+sin(a)*l*t+cos(a)*w,z+l*(h*t-1.04*t*t)-abs(w)*.72
 for i in range(8):
  t=i/8;d=t+.125
  for j in (-1,1):
   w=q*j*sin(pi*(t+.04))**.55
   poly([at(t),at(d),at(d+.074,w*.86),at(t+.08,w)],[(0,1,2,3)],c)
 if split:cable([at(i/5) for i in range(6)],.008*l,'99ad56')
def palm(x,y,h):
 v=U(-.3,.3);Y=y
 for j in range(12):
  t=j/12;d=t+1/12
  pipe((x+h*v*t*t,y,h*t-.055),(x+h*v*d*d,y,h*d),h*(.036-.016*t),pick(wood),h*(.03-.013*t),7)
 for k in range(11):frond((x+h*v,y,h),2.4*k,U(.31,.51)*h,.046*h,U(.56,1.76),pick(leafs),False)
 for j in range(3):ball(x+h*v+j*.06,y-.09,h-.08,.1,.1,.13,'745124',7)
def jungle():
 for x,y in [(-2.33,-.6),(2.85,.3),(-3.7,2),(3.83,3),(-1.6,4),(1.3,5.7),(-5,7),(5,8),(-.1,9)]:palm(x,y,U(4,7))
 for i in range(104):
  x=U(-7,7);y=U(-2,10)
  if abs(x)<2 and y<3:continue
  ball(x,y,.28,.9,.81,U(.4,1.6),pick(leafs[:3]),7)
 for i in range(42):
  x=pick([-1,1])*U(1.35,3.7);y=U(-2,4)
  for k in range(5):frond((x,y,0),k*2.4,U(.5,1.2),U(.09,.18),U(1.12,2.1),pick(leafs),False)
 for j in range(790):
  x=U(-4,4);y=U(-3,6);h=U(.07,.44)
  if abs(x)<1.18:h*=.15
  poly([(x-.038,y,0),(x+.038,y,0),(x+U(-.12,.12),y+.06,h)],[(0,1,2)],pick(leafs))
def crate(x,y,z,w):
 box(x,y,z,w,.64,.6,'663c24:wood',.02)
 for j in range(5):box(x,y-.324,z-.247+j*.122,w,.028,.115,pick(wood),.005)
 for j in (-1,1):
  box(x+j*w*.415,y,z,.084,.75,.656,'503932:metal',.009)
  for l in [-1,1]:ball(x+j*w*.415,y-.382,z+.21*l,.017,.014,.017,gold,8)
def hut():
 for i in range(19):box(-2.7+i*.3,3,1.68,.29,.19,3.4,pick(wood),.009)
 for i in range(5):box(-2.76+1.39*i,2.81,1.7,.19,.28,3.4,'49291e:timber',.012)
 for x in [-1.95,1.98]:
  box(x,2.75,1.88,1.05,.18,1.21,'211716')
  for k in range(6):box(x,2.63,1.41+.19*k,1.05,.105,.083,'aa6740:wood')
 for j in range(52):pipe((-3.4+j*.133,3.5,4.15),(-3.4+j*.133,1.65,U(2.91,3.06)),.102,pick(wood),n=7)
 crate(1.29,1.42,.32,1.32);crate(1.51,1.46,.98,1.03);crate(-1.45,1,.32,1.5)
start('Camp')
box(0,2,-.155,30,32,.3,'926842:soil')
for x,y in [(-.99,.27),(.98,.35),(-1.26,-1.93),(1.36,-2.17)]:
 for l in range(7):frond((x,y,.0),l*2.4,.67,.124,U(1.25,2.14),pick(leafs),False)
jungle();hut();finish('Camp')
start('Desk')
for i in range(11):box(0,-.99+i*.198,.72,3.5,.195,.13,pick(wood),.006)
for x in [-1.5,1.5]:
 for y in [-.84,.84]:box(x,y,.34,.14,.14,.68,'523426:wood')
for x,y in [(-1.23,.46),(1.23,.25)]:
 for z,r,d,c in [(.79,.145,.1,dark),(.89,.107,.24,'ffb544:lamp4'),(1.13,.15,.058,dark),(1.188,.087,.065,dark)]:
  pipe((x,y,z),(x,y,z+d),r,c,n=18)
 for j in (-1,1):pipe((x+j*.12,y,.85),(x+j*.12,y,1.15),.012,dark)
finish('Desk')
start('Helmet')
ball(0,0,.099,.498,.49,.394,'777839:metal',36)
for z,r,colr in [(.017,.565,dark),(.042,.556,'929455:metal'),(.086,.51,'443121:timber')]:
 pipe((0,0,z),(0,0,z+.045),r,colr,r-.015,40)
for j in range(2):
 extr([(sin(k*pi/5)*([.145,.069][k%2]-j*.018),.278+cos(k*pi/5)*([.145,.069][k%2]-j*.018)) for k in range(10)],-.501-j*.012,.019,[dark,gold][j])
for j in (-1,1):ball(.32*j,-.348,.2,.024,.024,.024,dark)
finish('Helmet')
start('Watch')
for h,r,c in [(0,.406,dark),(.03,.39,gold),(.052,.349,dark),(.056,.328,ivory)]:pipe((0,0,h),(0,0,h+.027),r,c,n=56)
for j in range(60):
 a=j*tau/60;box(.301*sin(a),.301*cos(a),.087,.009,.052 if j%5==0 else .021,.006,'362424',0,-a)
 if j%5==0:label(.24*sin(a),.24*cos(a),.09,str(j//5 or 12),.075)
ball(0,0,.106,.031,.031,.017,gold);finish('Watch')
for name,l,c in [('Minute',.264,red),('Hour',.171,dark)]:
 start(name);box(0,l*.4,.097,.015,l,.011,c);finish(name)
start('Radio')
box(0,0,.36,1.28,.54,.706,'724025:wood',.054)
box(0,-.272,.36,1.17,.041,.604,'332626',.022)
for i in range(15):box(-.54+.037*i,-.304,.36,.018,.036,.49,'be8151:wood',.005)
box(.279,-.315,.465,.505,.021,.219,'ffb458:lamp1')
for j in range(21):box(.051+.023*j,-.329,.5,.006,.006,.06 if j%5==0 else .03,dark)
label(.28,-.333,.429,'T O K Y O',.066,dark,False)
for x in [.147,.418]:
 pipe((x,-.33,.198),(x,-.395,.198),.087,gold,n=24);pipe((x,-.395,.198),(x,-.405,.198),.066,dark,n=24)
pipe((.51,0,.69),(.79,0,1.69),.011,dark)
finish('Radio')
for n,title,sub,date in [('Order','ORDERS','LUBANG','1944'),('News','WAR OVER','JAPAN SURRENDERS','1945'),('End','STAND DOWN','LUBANG','1974')]:
 start(n)
 box(0,0,0,.85,1.15,.012,'ffeac0',.003)
 label(0,.46,.009,date,.077,red);label(0,.299,.01,title,.113);label(0,.174,.01,sub,.049)
 for y in [.39,.113,-.438]:box(0,y,.01,.73,.007,.005,red)
 for j in range(10):box(-.035 if j in (3,9) else 0,.057-.041*j,.01,.632 if j in (3,9) else .703,.01,.003,'9f7953')
 pipe((.217,-.308,.013),(.217,-.308,.016),.092,red,n=28);label(.217,-.308,.019,date,.053,ivory)
 finish(n)
start('Shore')
box(0,5,-.17,118,105,.31,'157789:water')
for j in range(19):
 x=U(-29,29);y=U(14,27)
 ball(x,y,-.43,U(3,8),5,U(1.4,5.2),pick(leafs),14)
ball(0,4,-1.52,8,6,2.18,'e4bc7e:soil',36)
ball(.9,5,-1.44,6.75,5,2.7,'789738:leaf',24)
for i in range(15):palm(U(-4.7,4.7),U(3,6.8),U(1.75,4.83))
for i in range(75):ball(U(-4.4,4.4),U(3.21,6.85),1,U(.35,1.2),.73,U(.38,1.03),pick(leafs),8)
for j in range(13):box(-1,-4.8+j*.411,.307,1.49,.398,.11,pick(wood),.01)
for j in range(5):
 for x in [-1.7,-.3]:pipe((x,-4.8+j*1.2,-.07),(x,-4.8+j*1.2,.58),.077,'704026:timber')
for j in range(34):
 x=U(-4,4);y=U(2.25,4.1)
 for k in range(4):frond((x,y,.85),k*2.4,.81,.112,U(1.33,2.01),pick(leafs),False)
finish('Shore')
start('Launch')
ball(0,0,.11,.446,1.23,.27,'a53523',24)
ball(0,0,.205,.47,1.2,.2,ivory,22)
ball(0,0,.268,.414,1.14,.16,'69402f:wood',20)
box(0,.04,.539,.59,.88,.316,ivory,.034);box(0,.04,.746,.662,1.02,.103,'294357',.014)
for j in [-1,1]:
 box(.298*j,0,.581,.015,.62,.145,'21344b')
 box(.142*j,-.405,.58,.234,.019,.15,'253448')
pipe((0,0,.77),(0,0,1.21),.013,dark)
finish('Launch')
start('Plane')
ball(0,.02,0,.34,1.79,.362,'a3acaa:metal',22)
ball(0,-.69,.255,.27,.49,.262,'314658:metal',16)
ball(0,-.32,0,3.11,.551,.094,'acb2a2:metal',26)
ball(0,1.4,.084,1.02,.362,.059,'9da5a3:metal',18)
ball(0,1.38,.292,.066,.345,.456,'a03a25',14)
for j in [-1,1]:
 pipe((j*.95,-1.09,.01),(j*.95,.08,.01),.208,'4b5353:metal',n=16)
 ball(.95*j,-1.11,.01,.14,.15,.14,gold)
 for k in [-1,1]:box(1.97*j,-.32,k*.064,.208,.76,.02,'fdf3d3')
for i in range(8):ball(0.332,-.52+i*.131,.09,.016,.04,.044,dark,8)
finish('Plane')
for j in [-1,1]:
 n='Rotor'+str(j);start(n)
 for i in range(3):
  a=i*tau/3;pipe((0,0,0),(.69*cos(a),0,.69*sin(a)),.056,dark,.025,6)
 finish(n)
start('Rain')
for i in range(92):
 x,y,z=U(-4,4),U(.3,4),U(-2.3,2.7)
 poly([(x-.14,y,z),(x+.13,y,z+.08),(x+.12,y+.14,z+.196),(x-.11,y+.14,z+.22)],[(0,1,2,3)],ivory)
finish('Rain')
from shots import direct
old={}
for f in range(1,1081):
 t=(f-1)/24
 eye,aim,H,roll,props,marker=direct(t)
 if marker:s.timeline_markers.new(marker,frame=f)
 cam.location=eye;v=V(aim)-V(eye);ca.lens=v.length*36/H;cam['focus']=v.length
 cam.rotation_euler=(v.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(radians(roll),3,'Z')).to_euler()
 for ob,q in [(cam,'location'),(cam,'rotation_euler'),(cam,'["focus"]'),(ca,'lens')]:ob.keyframe_insert(data_path=q,frame=f)
 for n,o in groups.items():
  val=props.get(n)
  if val is None and old.get(n,0) is None:continue
  o.scale=(1,)*3 if val is not None else (0,)*3
  o.keyframe_insert(data_path='scale',frame=f)
  if val is not None:
   o.location=val[:3];o.rotation_euler=val[3:] or (0,0,0)
   for q in ['location','rotation_euler']:o.keyframe_insert(data_path=q,frame=f)
  old[n]=val
for o in groups.values():
 for layer in o.animation_data.action.layers:
  for strip in layer.strips:
   for bag in strip.channelbags:
    for fc in bag.fcurves:
     if fc.data_path=="scale":
      for key in fc.keyframe_points:key.interpolation="CONSTANT"
s.frame_set(1);b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(here/'Lubang.blend'),compress=True)
