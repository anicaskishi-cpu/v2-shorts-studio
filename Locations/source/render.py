import bpy as b, os, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
name=sys.argv[1]
b.ops.wm.open_mainfile(filepath=str(root/'Blender'/(name+'.blend')))
s=b.context.scene;s.render.resolution_percentage=int(os.getenv('PCT','100'))
s.cycles.samples=int(os.getenv('NS',s.cycles.samples))
for arg in sys.argv[2:]:
 s.frame_set(int(os.getenv('FRAME','1')))
 for c in b.data.collections:
  if c.name.startswith('90 '):c.hide_render=arg=='Empty'
 s.render.filepath=str(root/'Shots'/(name+'-'+arg+'.png'))
 b.ops.render.render(write_still=True)
