import bpy as b,math as m,random as r,os
from mathutils import Vector
r.seed(7)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.threads_mode="FIXED";s.render.threads=3;b.context.preferences.filepaths.save_version=0;s.render.engine='CYCLES';s.cycles.samples=5;s.cycles.max_bounces=4;s.cycles.use_denoising=True
s.render.resolution_x=930;s.render.resolution_y=1450;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
s.world=b.data.worlds.new('sky');s.world.use_nodes=True
w=s.world.node_tree;sky=w.nodes.new('ShaderNodeTexSky');sky.sun_elevation=.24;sky.sun_rotation=2.7;w.links.new(sky.outputs[0],w.nodes['Background'].inputs[0]);w.nodes['Background'].inputs[1].default_value=.24
s.view_settings.exposure=-.85
def mat(name,c,metal=0,rough=.33,light=0):
 a=b.data.materials.new(name);a.use_nodes=True;p=a.node_tree.nodes.get('Principled BSDF');C=(*c,1)
 for n,v in [('Base Color',C),('Metallic',metal),('Roughness',rough),('Emission Color',C),('Emission Strength',light)]:p.inputs[n].default_value=v
 return a
cream=mat('travertine',(.81,.7,.53));gold=mat('brass',(.8,.45,.12),.85,.18);wood=mat('walnut',(.15,.049,.02));dark=mat('steel',(.019,.026,.04),.72);silver=mat('chrome',(.67,.73,.8),.95,.14);paint=mat('obsidian',(.012,.017,.026),.74,.16);glass=mat('smoke',(.023,.06,.1),.66,.1);rub=mat('rubber',(.009,.01,.015),0,.62);white=mat('led',(1,.89,.69),light=15);warm=mat('amber',(1,.48,.14),light=6);leaf=mat('leaf',(.06,.19,.035));stone=mat('slate',(.14,.145,.17),0,.27)
def finish(a,be=0):
 o=b.context.object;o.data.materials.append(a)
 if be:
  q=o.modifiers.new('edge','BEVEL');q.width=be;q.segments=3
 return o
def box(x,y,z,X,Y,Z,a,be=.012):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=b.context.object;o.dimensions=X,Y,Z;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 return finish(a,be)
def cyl(x,y,z,R,h,a,side=False):
 b.ops.mesh.primitive_cylinder_add(vertices=48,radius=R,depth=h,location=(x,y,z),rotation=(0,m.pi/2 if side else 0,0));return finish(a,min(.015,h/5))
def lamp(loc,target,power,size):
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def shoot(name,loc,aim,lens):
 b.ops.object.camera_add(location=loc);o=s.camera=b.context.object;o.data.lens=lens;o.rotation_euler=(Vector(aim)-o.location).to_track_quat('-Z','Y').to_euler();s.render.filepath=os.path.abspath('plates/'+name+'.jpg');b.ops.render.render(write_still=True)
def pot(x,y,z):
 cyl(x,y,z+.25,.28,.5,cream)
 for j in range(26):
  b.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,location=(x+r.uniform(-.23,.23),y+r.uniform(-.24,.24),z+r.uniform(.7,1.45)));o=finish(leaf);o.scale=(.08,.033,.56);o.rotation_euler=(r.uniform(-.88,.88),r.uniform(-.9,.9),j)
box(0,0,-.1,80,80,.2,stone)
for i in range(-6,7):
 x=i*3.4
 box(x,6,4,3.4,5,8,cream)
 for z in [1.8,5.39]:
  box(x,3.44,z,3.1,.18,3.22,glass)
  for h in [-1,0,1]:box(x+h,3.32,z,.06,.1,3.15,gold)
  box(x,3.25,z+1.44,3,.09,.06,warm)
for z in [3.62,7.34,8]:
 box(0,3,z,29,2,.31,cream);box(0,1.96,z,29,.07,.06,gold)
for x in [-6,-4,-2.7,2.7,4,6]:
 cyl(x,1.03,3.8,.31,7.6,cream)
 for z in [.24,.55,7.22,7.48]:cyl(x,1.03,z,.45,.16,gold if z==.55 else cream)
 pot(x,-.33,0)
box(0,1.52,7.79,14,4.9,.53,cream);box(0,1.49,8.14,14.4,5.13,.19,dark)
for j in range(6):box(0,1.43+.17*j,.06+j*.09,5.4- .12*j,4-.32*j,.12,cream)
for x in [-1,1]:box(x,3.13,1.96,1.96,.22,3.22,wood);box(x*.16,2.96,1.91,.055,.1,1.22,gold)
for i in range(32):
 t=i*m.pi/16;cyl(1.28*m.sin(t),1+1.28*m.cos(t),6.21,.032,1+.62*m.cos(t*4),warm)
lamp((0,-6,9),(0,2,2),2500,8)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Estate.blend'))
shoot('estate',(4,-14,1.7),(0,1,3.6),36)
shoot('doorway',(-2,-6,1),(0,2,2.4),31)
