from pathlib import Path
here=Path(__file__).resolve().parent
repo=here.parents[2]
init=(repo/'Episodes/02-Salo/animate.py').read_text()
exec(init.split('# Bring in')[0].replace("base=here.parents[1]","base=repo"))
env={'__file__':__file__,'here':here,'s':s,'b':b}
src0=(here.parent/'build.py').read_text()
lib=(repo/'Locations/source/build.py').read_text()
exec(lib[:lib.index('b.ops.wm.read_factory')].replace('name=sys.argv[1]',"name='Gate'")+lib[lib.index('def col('):lib.index('def hero(')]+"\ncol('Horizon');ball(0,0,0,73,73,73,'80b8fe',48);flush()\n"+src0[src0.index('groups={}'):src0.index("start('Camp')")]+(here/'scenery.py').read_text()+"\n"+src0[src0.index("start('Plane')"):src0.index("start('Rain')")],env)
g=env['groups']
s.render.fps=30;s.frame_end=168;cam.data.clip_start=.025
exec(init[init.index('def ease'):init.index('actors=[]')])
exec(init[init.index('rest='):init.index('face(M,')])
from mathutils import Quaternion
# Keep CastV2 head contours, hair, ink and limb artwork. Only replace wardrobe.
def outfit(o,n):
 lady=n==7
 main='2458a6' if lady else '147779';shadow='192f64' if lady else '144651'
 cut(o,[(-275,72),(-250,461),(-286,877),(-218,998),(-92,1074),(190,1011),(278,873),(228,399),(277,72),(3,15)],0,main,21,17,'Dyed linen',9)
 poly(o,[(-266,101),(-256,701),(-190,533),(-126,172)],4,shadow)
 cut(o,[(-265,297),(267,297),(300,30),(0,-11),(-303,17)],7,'422d35',12,4)
 pen(o,[(-267,279),(-27,265),(268,280)],10,67,'8d4727')
 for x in [-1,1]:
  cut(o,[(x*185,977),(x*277,940),(x*347,779),(x*251,732),(x*173,795)],9,main,14,0)
  pen(o,[(x*324,799),(x*268,775),(x*216,792)],15,26,'f7dca9')
 if lady:
  cut(o,[(-245,923),(-191,1042),(-7,940),(171,1047),(248,925),(11,708)],14,'fff0c9',13,3)
  pen(o,[(-206,931),(0,775),(198,922)],18,15,'c76d3f')
  disc(o,0,761,39,47,19,'ffbf33')
  for z in [414,505,596]:disc(o,0,z,16,16,20,'ffe3a1')
  pen(o,[(-241,92),(5,68),(265,94)],18,17,'ee7951')
 else:
  cut(o,[(-233,961),(-20,1038),(210,992),(86,838),(117,637),(-6,695),(-44,831)],13,'c24224')
  pen(o,[(-182,951),(-73,901),(75,895)],17,24,'ff773c')
  cut(o,[(-202,637),(-43,634),(-44,462),(-141,432),(-208,477)],12,'116565',13)
  pen(o,[(-203,577),(-118,549),(-49,576)],17,9,ink)
  disc(o,-125,532,17,17,18,'fbd288')
 disc(o,0,269,54,51,22,ink);disc(o,0,269,42,38,23,'f6a844')
actors=[]
for styleID,name in [(7,'Lina'),(1,'Tomas')]:
 coll(name);ac=Actor(name);actors.append(ac)
 for leg in ac.legs:
  group('Foot contact',leg[3])
L,T=actors
exec((here/'action.py').read_text())
root=here
save('Wharf.blend')
