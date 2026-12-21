import bpy as b,os
for name in 'home work shop ring night door hall room city'.split():
 b.ops.wm.open_mainfile(filepath=os.path.abspath('../04-Singsing/scenes/'+name+'.blend'),use_scripts=False)
 s=b.context.scene;s.render.threads_mode='FIXED';s.render.threads=3;s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.cycles.samples=4
 s.camera.data.lens*=.89 if name!='ring' else .95
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
 s.render.filepath=os.path.abspath('plates/'+name+'.jpg')
 b.ops.render.render(write_still=True)
