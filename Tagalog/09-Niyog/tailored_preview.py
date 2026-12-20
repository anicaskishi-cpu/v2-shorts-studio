import bpy as b,sys,os
b.ops.wm.open_mainfile(filepath=os.path.abspath('Niyog-Tailored.blend'),use_scripts=False)
s=b.context.scene;s.cycles.samples=int(os.getenv('SAMPLES',4));s.cycles.use_denoising=True;s.cycles.max_bounces=3;s.render.resolution_percentage=int(os.getenv('PCT',40))
s.render.use_persistent_data=True
for f in map(int,sys.argv[1:]):
 s.frame_set(f);s.render.filepath=os.path.abspath('review/Tailored-%04d.png'%f);b.ops.render.render(write_still=True)
