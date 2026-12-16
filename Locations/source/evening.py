"""Relight the bakery, keeping the same camera and shelf positions."""
import bpy as b
from pathlib import Path
root=Path(__file__).resolve().parents[1]
b.ops.wm.open_mainfile(filepath=str(root/'Blender'/'Bakery.blend'))
s=b.context.scene
for light in b.data.lights:
 if light.type=='SUN':
  light.color=(.105,.28,1);light.energy=.65
background=s.world.node_tree.nodes['Background']
background.inputs['Color'].default_value=(.1,.21,.67,1);background.inputs['Strength'].default_value=.34
for mat in b.data.materials:
 if mat.name=='80b8fe':
  for node in mat.node_tree.nodes:
   if node.type=='EMISSION':node.inputs[1].default_value=.045
 if mat.name.startswith('Maya'):
  mat.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.38
 if mat.name in ['35556b:glass','627995:glass','44556a:glass']:
  p=mat.node_tree.nodes['Principled BSDF'];p.inputs['Emission Color'].default_value=(1,.39,.089,1);p.inputs['Emission Strength'].default_value=1.65
def lamp(x,y,z,p,r,col):
 d=b.data.lights.new('Evening glows','POINT');d.energy=p;d.shadow_soft_size=r;d.color=col
 o=b.data.objects.new('Window glow',d);s.collection.objects.link(o);o.location=(x,y,z)
lamp(-1.22,1.05,2.89,156,.5,(1,.44,.13))
lamp(.96,2.32,2.02,138,.73,(1,.46,.13))
lamp(.39,2.49,4.41,52,.6,(1,.61,.27))
lamp(2.5,-2,3.3,94,1.4,(.25,.5,1))
lamp(1.7,2.65,5.79,79,.6,(1,.42,.17))
s.render.filepath='//frames/Evening-'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender'/'Evening.blend'),compress=True)
