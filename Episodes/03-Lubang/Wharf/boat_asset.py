"""Save the modeled banca with a standalone Cycles water and lighting setup."""
import bpy as b
from pathlib import Path
from mathutils import Vector
from math import radians
here=Path(__file__).resolve().parent
b.ops.wm.open_mainfile(filepath=str(here/'Wharf.blend'))
s=b.context.scene
s.frame_set(190)
s.render.engine='CYCLES'
s.render.resolution_x=1080;s.render.resolution_y=1920
s.cycles.samples=12;s.cycles.use_denoising=True;s.cycles.max_bounces=4
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world.use_nodes=True
w=s.world.node_tree;L=w.links.new;N=w.nodes.new
sky=N('ShaderNodeTexEnvironment');sky.image=b.data.images.load(str(here/'secluded_beach.jpg'));sky.image.pack()
sky.location=(-380,260)
L(sky.outputs[0],w.nodes['Background'].inputs[0])
w.nodes['Background'].inputs[1].default_value=1.28
b.ops.object.light_add(type='SUN', location=(-4,-3,8))
sun=b.context.object;sun.rotation_euler=Vector((.75,1,-1.6)).to_track_quat('-Z','Y').to_euler()
sun.data.energy=3.3;sun.data.angle=.09;sun.data.color=(1.,.85,.65)
for o in list(s.objects):
 if not (o.parent==b.data.objects['Banca'] or o.name=='Banca' or o==sun or o==s.camera or (o.type=='MESH' and o.material_slots and 'water' in o.material_slots[0].material.name) or o.name=='Wharf'):
  b.data.objects.remove(o,do_unlink=True)
m=next(m for m in b.data.materials if ':water' in m.name)
m.use_nodes=True;t=m.node_tree;L=t.links.new;N=t.nodes.new
bs=t.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(.013,.136,.135,1)
bs.inputs['Roughness'].default_value=.093;bs.inputs['IOR'].default_value=1.335;bs.inputs['Metallic'].default_value=.18
pos=N('ShaderNodeNewGeometry');pos.location=(-1060,200)
v=N('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(1.,2.3,.7);v.location=(-830,200);L(pos.outputs[0],v.inputs[0])
q=N('ShaderNodeTexNoise');q.noise_dimensions='4D';q.inputs['Scale'].default_value=2.38;q.inputs['Detail'].default_value=4;q.inputs['Roughness'].default_value=.47
q.inputs['W'].driver_add('default_value').driver.expression='frame/120'
q.location=(-610,200);L(v.outputs[0],q.inputs[0])
bump=N('ShaderNodeBump');bump.location=(-290,10);L(q.outputs[0],bump.inputs['Height']);bump.inputs['Strength'].default_value=.48;bump.inputs['Distance'].default_value=.029;L(bump.outputs[0],bs.inputs['Normal'])
s.frame_start=169;s.frame_end=240
for m in list(s.timeline_markers):
 if m.frame<169:s.timeline_markers.remove(m)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  v=area.spaces.active;v.region_3d.view_perspective='CAMERA';v.overlay.show_overlays=False;v.shading.color_type='MATERIAL'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(here/'Banca.blend'),compress=True)
