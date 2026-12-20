import bpy as b,os,sys,math
from mathutils import Vector
ab=os.path.abspath
b.ops.wm.open_mainfile(filepath=ab('Niyog-Ben-v07.blend'),use_scripts=False)
s=b.context.scene;s.frame_set(1)
with b.data.libraries.load(ab('nature/Niyog-Nature-v07.blend'),link=False) as (src,dst):dst.collections=['Nature v07']
nature=dst.collections[0];s.collection.children.link(nature)
old=b.data.collections['ENVIRONMENT']
def get(k):return b.data.objects['Orchard'+('.%03d'%k if k else '')]
def visibility(ob,ranges):
 for f,flag in sorted(ranges.items()):
  for prop in ('hide_viewport','hide_render'):
   setattr(ob,prop,flag);ob.keyframe_insert(data_path=prop,frame=f)
def windows(ob,seq):
 changes={1:True}
 for a,d in seq:changes[a]=False;changes[d+1]=True
 visibility(ob,changes)
outside=[(1,831),(1073,1139),(1255,1730),(1827,1915),(1987,2228),(2291,2711)]
normal=[(1,831),(1073,1139),(1255,1367),(1543,1730),(1827,1915),(1987,2151),(2372,2711)]
for ob in nature.all_objects:
 if ob.name.startswith('Coconut palm'):
  ob.location=(0,.6,0);windows(ob,normal)
  for md in ob.modifiers:md.show_viewport=False;md.show_render=False
  for sign in (-1,1):
   twin=ob.copy();twin.animation_data_clear();old.objects.link(twin);twin.location=(.86*sign,.63,0);windows(twin,[(1368,1542)])
   for f,k in [(1368,.71 if sign<0 else .76),(1447,.71 if sign<0 else .95)]:
    twin.scale=(k,)*3;twin.keyframe_insert('scale',frame=f)
 else:
  windows(ob,outside)
  if ob.name.startswith(('Meadow','Understory')):ob.location.y=.6
for i in (0,1,2,5):b.data.objects.remove(get(i),do_unlink=True)
fruit=get(3);fruit.animation_data_clear();fruit.location=(0,.6,0);fruit.scale=(1,)*3;windows(fruit,normal)
big=fruit.copy();big.animation_data_clear();old.objects.link(big);big.location=(.86,.63,0);windows(big,[(1368,1542)])
for f,k in [(1368,.76),(1447,.95)]:big.scale=(k,)*3;big.keyframe_insert('scale',frame=f)
few=get(4);few.animation_data_clear();few.location=(-.86,.63,0);few.scale=(.71,)*3;windows(few,[(1368,1542)])
for name in ["Part","Part.018","Part.019"]:
 obj=b.data.objects.get(name)
 if obj and obj.dimensions.z<.012:obj.visible_camera=False
# Move both hands outward on the hips only, keeping elbows fixed.
def curves(o):
 ad=o.animation_data;return next(z for z in ad.action.layers[0].strips[0].channelbags if z.slot_handle==ad.action_slot.handle).fcurves
for side,num in [(-1,5),(1,9)]:
 hand,arm,elbow=[b.data.objects['Part.%03d'%x] for x in [num,num-1,num-2]]
 def loc(o):return sorted([c for c in curves(o) if c.data_path=='location'],key=lambda r:r.array_index)
 for f in list(range(320,390))+list(range(2520,2689)):
  h=Vector([c.evaluate(f) for c in loc(hand)]);e=Vector([c.evaluate(f) for c in loc(elbow)])
  if abs(h.x-(-.54+.113*side))>.045 or abs(h.z-.72)>.065:continue
  h.x+=side*.035;h.z+=.075
  hand.location=h;hand.keyframe_insert('location',frame=f)
  arm.location=(h+e)/2;arm.rotation_quaternion=(h-e).to_track_quat('Z','Y');arm.scale.z=(h-e).length
  for p in ['location','rotation_quaternion','scale']:arm.keyframe_insert(p,frame=f)
# Cloth key from camera left, linked to the supplied collection, soft cool fill.
lamp=b.data.objects['Diffuse gold'];lamp.location=(-2.7,-.93,1.8);lamp.rotation_euler=(Vector((-.54,-.17,.8))-lamp.location).to_track_quat('-Z','Y').to_euler()
lamp.data.energy=112;lamp.data.size=1.55;lamp.data.color=(1,.96,.89)
lamp.light_linking.receiver_collection=b.data.collections['Ben Wardrobe v07']
b.data.objects['Cool sky'].data.energy=47
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.84
s.view_settings.exposure=-.64
for o in nature.all_objects:
 if o.name.startswith('Coconut grove'):o.location=(0,2.1,-.25)
for ob in s.objects:
 if ob.name.startswith('V2 '):ob.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.36
def skylight(name,energy,aim,col,link):
 light=b.data.lights.new(name,'SUN');light.energy=energy;light.use_shadow=False;light.color=col;light.specular_factor=.05
 obj=b.data.objects.new(name,light);b.data.collections['LIGHTING'].objects.link(obj)
 obj.rotation_euler=Vector(aim).to_track_quat('-Z','Y').to_euler()
 obj.light_linking.receiver_collection=link
for coll in [nature,old]:
 skylight('Grove sky',3.05,(.83,1,-.7),(1,.97,.82),coll)
 skylight('Leaf bounce',2.1,(-.83,.84,.8),(.68,1,.93),coll)
skylight('Denim fill',.92,(0,1,-.2),(1,1,1),b.data.collections['CAST'])
# Show the pour and resting crystals in Blender previews, matching the existing shot windows.
import random
rng=random.Random(175)
salt=b.data.collections.new('Sea salt | preview');s.collection.children.link(salt)
block=b.data.meshes.new('Crystal')
block.from_pydata([(x,y,z) for x in [-1,1] for y in [-1,1] for z in [-1,1]],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
mat=b.data.materials.new('Sea salt');bs=mat.node_tree.nodes['Principled BSDF'];bs.inputs[0].default_value=(.96,.985,1,1);bs.inputs['Emission Color'].default_value=(1,1,1,1);bs.inputs['Emission Strength'].default_value=.76;block.materials.append(mat)
for i in range(195):
 ob=b.data.objects.new('Asin',block);salt.objects.link(ob)
 radius=rng.uniform(.0026,.0058);ob.scale=(radius,)*3;ob.rotation_euler=[rng.uniform(-3,3) for _ in range(3)]
 start=103+int(76*i/195)
 windows(ob,[(start,198),(658,705)])
 dx=rng.uniform(-1,1);dy=rng.uniform(-1,1)
 for k in [0,4,8,12,14,16]:
  u=min(.4,k/30)
  ob.location=(.035+.34*u+dx*(.012+.19*u),-.31+dy*(.034+.12*u),max(radius*(1.2+rng.random()*2),.796+.019*dx-4.96*u*u)+(.018 if k==14 else 0))
  ob.keyframe_insert('location',frame=start+k)
s.frame_set(1);b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=ab("Niyog-Ben-Nature.blend"),compress=True)
