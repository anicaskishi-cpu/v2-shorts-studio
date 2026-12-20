import bpy as b,json
b.ops.wm.open_mainfile(filepath=b.path.abspath('//Niyog-Camera.blend') if b.data.filepath else __import__('os').path.abspath('Niyog-Camera.blend'))
s=b.context.scene
assert s.frame_end==2760 and len(s.timeline_markers)==len(json.load(open('camera-keys.json'))['shots'])
print(len(s.objects),len(s.timeline_markers),s.camera.data.lens,s.sequence_editor.strips[0].sound.packed_file is not None)
for f in [1,242,1023,1172,1810,1956,2610,2759]:
 s.frame_set(f);faces=[o for o in s.objects if o.name.startswith("V2") and not o.hide_render];print(f,len(faces));assert len(faces)==(2 if f in [1,242,2610,2759] else 0)
