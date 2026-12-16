"""Mark each Blender cast collection for reuse in the Asset Browser."""
import bpy as b
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
directory=root/'Blender'
uuid='d8289de5-1573-4cb9-a896-b4c9a30af065'
(directory/'blender_assets.cats.txt').write_text('VERSION 1\n\n'+uuid+':V2 Cast:V2 Cast\n')
roster=json.loads((root/'source/roster.json').read_text())
faces=list(json.loads((root/'source/expressions.json').read_text()))
for name,role,hair,cloth,mood,col in roster:
 file=directory/(name+'.blend')
 b.ops.wm.open_mainfile(filepath=str(file))
 co=b.data.collections[name]
 if not co.asset_data:co.asset_mark()
 co.asset_data.description=f'{name} | {role} • {hair} • {cloth} • V2 cutout with 24 faces'
 co.asset_data.catalog_id=uuid
 for t in ['V2','Cutout',role,hair,cloth]:co.asset_data.tags.new(t,skip_if_exists=True)
 with b.context.temp_override(id=co):
  b.ops.ed.lib_id_load_custom_preview(filepath=str(root/'PNG'/name/(name+'-'+mood+'.png')))
 scene=b.context.scene
 scene.render.engine='BLENDER_WORKBENCH'
 scene.display.shading.light='FLAT'
 scene.display.shading.color_type='MATERIAL'
 scene.display.shading.show_object_outline=False
 scene.display.shading.show_shadows=False
 scene.render.film_transparent=True
 scene.render.image_settings.file_format='PNG'
 scene.render.image_settings.color_mode='RGBA'
 scene.frame_set(1)
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=str(file),compress=True)
for name,*other in roster:
 file=directory/(name+'.blend')
 b.ops.wm.open_mainfile(filepath=str(file))
 co=b.data.collections[name]
 assert co.asset_data.catalog_id==uuid and co.preview.image_size[1]>0
 s=b.context.scene
 assert len(s.timeline_markers)==24
 for i,label in enumerate(faces):
  s.frame_set(i*12+6)
  assert [o.name for o in co.all_objects if o.name.startswith('Face / ') and o.scale.x>.5]==['Face / '+label]
 print('Verified',name,co.preview.image_size[:])
