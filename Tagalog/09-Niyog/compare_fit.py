import bpy as b,os
b.ops.wm.open_mainfile(filepath=os.path.abspath('Niyog-Tailored.blend'),use_scripts=False)
s=b.context.scene;s.cycles.samples=9;s.cycles.use_denoising=True;s.cycles.max_bounces=3;s.render.resolution_percentage=60;s.render.use_persistent_data=True
g=b.data.objects['Ben v07 | Garment'];a,h=g.data.shape_keys.key_blocks[1:]
for f in (1608,365):
 s.frame_set(f)
 for label,t,u in [('Original',0,0),('Smooth',1,0),('Plus',1,1)]:
  a.value=t;h.value=u
  s.render.use_border=True;s.render.use_crop_to_border=True
  s.render.border_min_x=0;s.render.border_max_x=.47 if f==1608 else 1;s.render.border_min_y=.19 if f==1608 else 0;s.render.border_max_y=.65 if f==1608 else .41
  s.render.filepath=os.path.abspath(f'tests/{label}{f}.png');b.ops.render.render(write_still=True)
