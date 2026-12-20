import bpy as b, os
b.ops.wm.open_mainfile(filepath=os.path.abspath('Niyog-Ben-v07.blend'),use_scripts=False)
s=b.context.scene
nt=s.world.node_tree
bg=nt.nodes.get('Background');bg.inputs[0].default_value=(.58,.73,.92,1);bg.inputs[1].default_value=.9
for o in s.objects:
 if o.type=='LIGHT' and o.data.type=='SUN':
  o.data.energy=2.35;o.rotation_euler=(.35,-.46,-.43)
 if o.name.startswith('V2 '):
  o.visible_shadow=False
  o.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.13
for nm,pos,power in [('Diffuse gold',(-3,-3,3.4),185),('Cool sky',(3,-3,2.3),85)]:
 lamp=b.data.lights.new(nm,'AREA');lamp.shape='DISK';lamp.size=4;lamp.energy=power;lamp.color=(1,.93,.83) if pos[0]<0 else (.76,.87,1)
 ob=b.data.objects.new(nm,lamp);b.data.collections['LIGHTING'].objects.link(ob)
 ob.location=pos;ob.rotation_euler=(b.data.objects['Mang Tino | Torso'].location-ob.location).to_track_quat('-Z','Y').to_euler()
s.view_settings.exposure=-.84
s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath("Niyog-Ben-v07.blend"),compress=True)
