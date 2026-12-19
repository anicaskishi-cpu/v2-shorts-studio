import bpy as b, math,random,sys,os
from mathutils import Vector
from math import pi,sin,cos
random.seed(37)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=5;s.cycles.max_bounces=3;s.cycles.use_denoising=True
s.render.resolution_x=1000;s.render.resolution_y=1400;s.render.resolution_percentage=100
s.view_settings.look='AgX - Medium High Contrast'
s.world.use_nodes=True
mats={}
def color(h):
 return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def mat(h):
 if h in mats:return mats[h]
 m=b.data.materials.new(h);mats[h]=m;m.use_nodes=True;t=m.node_tree;p=t.nodes.get('Principled BSDF')
 c=color(h);p.inputs['Base Color'].default_value=c
 if '+' in h:p.inputs['Emission Color'].default_value=c;p.inputs['Emission Strength'].default_value=4
 if '*' in h:p.inputs['Metallic'].default_value=.83;p.inputs['Roughness'].default_value=.22
 if '~' in h:
  n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=7;n.inputs['Detail'].default_value=4
  q=t.nodes.new('ShaderNodeValToRGB');q.color_ramp.elements[0].color=tuple(k*.25 for k in c[:3])+(1,);q.color_ramp.elements[1].color=c
  t.links.new(n.outputs[0],q.inputs[0]);t.links.new(q.outputs[0],p.inputs['Base Color'])
 return m
def obj(h):
 o=b.context.object;o.data.materials.append(mat(h));return o
def box(x,y,z,w,d,h,c,bev=.018,rot=0):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=obj(c);o.dimensions=(w,d,h);b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bev:
  a=o.modifiers.new('Edge','BEVEL');a.width=bev;a.segments=3;a.harden_normals=True
 o.rotation_euler.z=rot;return o
def orb(x,y,z,r,c,scale=(1,1,1)):
 b.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=r,location=(x,y,z));o=obj(c);o.scale=scale;return o
def light(x,y,z,target,power,c,size=3):
 b.ops.object.light_add(type='AREA',location=(x,y,z));o=b.context.object;o.data.energy=power;o.data.color=color(c)[:3];o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def title(x,y,z,txt,r,c):
 b.ops.object.text_add(location=(x,y,z),rotation=(pi/2,0,0));o=obj(c);o.data.body=txt;o.data.size=r;o.data.align_x='CENTER';o.data.extrude=.008;o.data.bevel_depth=.002
def plant(x,y,z=0):
 box(x,y,z+.28,.56,.56,.56,'b26949~',.1)
 for i in range(16):
  a=i*2.4;l=random.uniform(.4,1)
  o=orb(x+.27*cos(a),y+.27*sin(a),z+.53+l*.48,l,random.choice(['458545','91a959','317352']),( .15,.065,.69));o.rotation_euler=(0,.52,a)
gold='eeb459*';wood='a05932~';dark='442424~';warm='ffcb78+';blue='173348';white='fff7dd'
def setup(k):
 b.ops.object.select_all(action='SELECT');b.ops.object.delete(use_global=False);mats.clear()
 night=k in ['night','city','tower','hall','room']
 s.world.node_tree.nodes.get('Background').inputs[0].default_value=color('527bcc' if night else 'b1d9ff')
 b.ops.object.camera_add();s.camera=b.context.object
 light(-3,-2,5,(0,2,1),330 if night else 530,'89bdff' if night else 'ffdeaf',4)
 light(3,2,4,(0,0,1),410,'ffb56b',2)
def view(k,eye=(.6,-5,2.3),at=(0,1.7,1.96),lens=37):
 o=s.camera;o.location=eye;o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler();o.data.lens=lens
 s.render.filepath=os.path.abspath('plates/'+k+'.jpg');s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
 b.ops.wm.save_as_mainfile(filepath='/tmp/'+k+'.blend',compress=True)
 b.ops.render.render(write_still=True)
def floor():
 for i in range(26):box(0,4-i*.4,-.055,13,.398,.11,wood if i%3 else '905534~',.006)
def home(k):
 floor()
 for i in range(33):box((i-16)*.31,3,2.6,.307,.14,5.2,random.choice([wood,'ab623f~','c68753~']))
 for x in [-3,-.3,2.7]:box(x,2.85,2.5,.16,.24,5,dark)
 for z in [.3,4.1,4.55]:box(0,2.78,z,10,.25,.15,dark)
 box(-1.63,2.78,2.68,2.35,.1,2.3,'5184bc+' if k=='night' else 'ffde9b+')
 for i in range(8):
  box(-2.78+i*.33,2.66,2.67,.045,.1,2.38,dark)
  box(-1.62,2.66,1.51+i*.33,2.4,.1,.05,dark)
 for x in [-2.8,-.5]:
  for i in range(6):box(x+i*.06-.15,2.48+.05*sin(i*3),2.7,.09,.1,2.7,'e2b283',.04)
 box(1.33,2.71,2.75,1.15,.13,.9,dark);box(1.33,2.61,2.75,1,.08,.74,'497369~');orb(1.51,2.55,2.85,.16,'ffcb73',(1,.1,1))
 for i in range(6):orb(1.15+i*.12,2.54,2.43,.23,'213f42', (1,.1,1))
 if k=='home':
  box(.6,2, .57,4.5,1.1,1.12,'60372b~');box(.6,2,1.18,4.7,1.3,.12,wood)
  for i in range(9):orb(.74,1.74,1.25+i*.05,.36,white,(1,1,.14))
  for x in [1.6,1.95,2.3]:box(x,2,1.5,.3,.32,.52,'387878',.09);box(x,2,1.79,.3,.3,.06,gold)
 else:
  for x in [-2,1.9]:
   for y in [.7,2.1]:box(x,y,.29,.16,.16,.58,dark)
  for i in range(32):box(-2.2+.142*i,1.4,.61,.134,1.7,.11,'cf9857~',.04)
  box(1.48,1.45,.82,1.1,1.3,.34,'b2c9bc',.16)
  box(-1.42,1.43,.72,1.2,1.67,.12,'475d7f~')
 plant(-2.35,1)
 light(-1.5,2.2,3,(0,0,0),270,'719fff' if k=='night' else 'ffb456')
 view(k,(-1 if k=='night' else 1,-5,2.25))
def shop():
 floor();box(0,3,2.7,11,.3,5.5,'103736~')
 for i in range(-21,22):box(i*.24,2.8,2.5,.022,.08,5,gold)
 for z in [2.54,3.68]:box(0,2.62,z,8,.12,.04,gold)
 box(0,2.68,3.1,5,.16,1,'0a282b');title(0,2.56,3,'A U R U M',.54,warm)
 for j in [0,1]:
  for i in range(-4,5):
   x=i*.81;z=.66+j*.94
   box(x,2.15,z,.806,1,.09,gold);box(x,2.1,z+.1,.65,.62,.14,'1e4242')
   orb(x,2.11,z+.39,.32,'efe4ce',(.86,.62,1));orb(x,2.1,z+.62,.18,'efe4ce',(1,1,1.13))
   for n in range(17):
    u=n/8-1;orb(x+.21*u,1.91,z+.36+.23*u*u,.024 if n!=8 else .06,gold)
 for x in [-2,-1.45,1.45,2]:
  z=3.91-.45*(abs(x)-1.4);box(x,.7,4.65,.024,.024,(4.65-z)*2,gold);orb(x,.7,z,.175,warm);light(x,.7,z-.1,(x,2,1),85,'ffdd92',.6)
 box(0,.53,.56,8,.88,1.12,'154440');box(0,.53,1.13,8,1,.09,gold)
 for i in range(17):box(i*.43-3.4,.49,1.22,.35,.3,.09,'822f37',.04);orb(i*.43-3.4,.49,1.3,.07,gold)
 view('shop',(0,-5.4,2.2),(0,1.8,2.04),41)
def hotel(k):
 floor()
 for side in [-1,1]:
  box(side*2.06,3,2.6,.2,18,5.2,'572b30~')
  for y in [-1,2.6,6.2,9.8]:
   for z in [.19,1.1,4.25]:box(side*1.93,y,z,.1,3.6,.06,gold)
   box(side*1.9,y,1.66,.18,1.85,3.32,'23131b');box(side*1.79,y,1.6,.06,1.64,3.2,'6e3829~')
   box(side*1.71,y-.59,1.33,.08,.12,.42,gold)
   box(side*1.75,y+1.23,2.47,.19,.21,.53,warm,.08)
   light(side*1.46,y+1.23,2.5,(side*2,y+1.25,2.4),53,'ff962c',.6)
 box(0,3,4.62,4.3,20,.17,'714533');box(0,3,.01,2.6,19,.02,'7f1f32~')
 for x in [-1.19,-1.07,1.07,1.19]:box(x,3,.03,.026,19,.015,gold)
 for y in range(-1,11,2):box(0,y,4.5,1,.34,.08,warm);light(0,y,4.4,(0,y,0),130,'ffcf83')
 box(0,11,2.1,4,.24,5,'2d1621')
 if k=='hall':view(k,(-.67,-3.65,1.41),(.34,3.2,1.86),29)
 else:view(k,(-1.65,1.2,1.51),(1.8,2.57,1.56),30)
def room():
 floor();box(0,3,2.7,11,.27,6,'202c48~')
 for i in range(-6,7):box(.54*i,2.75,1.54,.53,.28,2.9,'455174',.1)
 for x in [-2.1,2.1]:
  box(x,2,.53,.9,1,1,dark);box(x,2,1.55,.06,.06,1,gold);box(x,2,2,.63,.61,.62,warm,.1);light(x,1.7,1.85,(x,2,0),110,'ff9954')
 box(0,1,.49,3.16,3,.92,'f8ecdf',.2);box(0,.12,.91,3.26,1.1,.22,'264354',.1)
 for x in [-.76,.76]:box(x,2,1.25,1.38,.6,.84,white,.21).rotation_euler.x=-.43
 view('room',(2.4,-4,1.45),(0,1.6,1.54),36)
def exterior(k):
 city=k=='city';s.world.node_tree.nodes.get('Background').inputs[0].default_value=color('265393' if city else '89d3fb')
 for i in range(34):
  x=random.uniform(-22,22);y=random.uniform(5,26);h=random.uniform(3,17)
  box(x,y,h/2,3,3,h,'264262' if city else 'adb8bc')
  for j in range(int(h)):box(x,y-1.53,j+.64,2.78,.05,.41,random.choice(['488296','ffd88a+' if city else '5b737f']))
 if city:
  box(0,2,6.5,5,4,13,'193342*')
  for j in range(26):box(0,2,j*.5,5.07,4.06,.061,'5d8695*')
  for i in range(-10,11):box(i*.244,-.07,6.5,.028,.08,13,gold)
  box(0,-.15,10.6,5.2,.24,1.8,blue);title(0,-.32,10.6,'MONTEVERDE',.52,warm);title(0,-.32,10.17,'G L O B A L   E N E R G Y',.2,white)
  for j in [-1,1]:light(3*j,-2,6,(0,0,12),1400,'91dcff')
  view(k,(4,-11,4),(0,1,8),37)
 else:
  box(0,0,-.1,35,30,.2,'b38b60~')
  for x in [-3,-1.4,1.3,3]:
   box(x,3.6,3,.31,.4,6,'a29887~')
   for i in range(4):box(x+.07*i,3.6,6.5,.026,.025,1.3,dark)
  for z in [2.9,5.65]:box(0,4,z,10,2,.33,'ae9c87~')
  for i in range(10):
   x=1.75+(i%4)*.47;box(x,1,.13+i//4*.265,.46,.98,.255,'b68c5d~',.07)
  for i in range(14):box(-2.26,1.74,.09+i*.15,1.48,.71,.14,wood,.007,.09*sin(i))
  for x in [-2.15,2.13]:box(x,2,3,.08,.08,6,'dd8232')
  for z in range(1,6):box(0,2,z,4.4,.06,.06,'dd8232')
  b.ops.object.light_add(type='SUN',rotation=(.65,-.63,.3));b.context.object.data.energy=4
  view(k,(-.45,-4.7,1.38),(0,2.7,2.4),31)
def ring():
 box(0,0,-.14,8,8,.3,'360e1b~');box(0,0,.15,3.25,2.66,.34,'721631~',.16)
 box(0,1.37,1.47,3.25,.28,2.67,'51132c~',.12);box(0,1.23,1.47,2.93,.16,2.44,'330c1a~',.08)
 title(0,1.12,2.1,'G  &  S',.39,gold)
 b.ops.mesh.primitive_torus_add(major_radius=.59,minor_radius=.081,major_segments=96,minor_segments=24,location=(0,0,.86),rotation=(pi/2,.14,0));obj(gold);b.ops.object.shade_smooth()
 for i in range(-6,7):orb(.61*sin(i*.133),-.054,.86+.61*cos(i*.133),.045,white)
 b.ops.mesh.primitive_cone_add(vertices=10,radius1=.06,radius2=.288,depth=.25,location=(0,0,1.54));obj('abd5ff*')
 b.ops.mesh.primitive_cone_add(vertices=10,radius1=.288,radius2=.17,depth=.13,location=(0,0,1.73));obj('d7faff*')
 light(0,-2,2,(0,0,1),120,'fffafa',.6)
 view('ring',(.91,-4.4,2.23),(0,0,1.13),55)
for k in sys.argv[1:] or 'shop home night hall door room work city ring'.split():
 setup(k)
 if k=='shop':shop()
 elif k in ['home','night']:home(k)
 elif k in ['hall','door']:hotel(k)
 elif k=='room':room()
 elif k=='ring':ring()
 else:exterior(k)
