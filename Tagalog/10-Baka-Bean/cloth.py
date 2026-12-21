import bpy as b,os,numpy as np
from mathutils import Matrix
I=Matrix.Identity(4)
exec(open('../09-Niyog/final_scene.py').read().split("def geo")[0].replace("Niyog-Tailored.blend","../09-Niyog/Niyog-Tailored.blend").replace("s.collection","b.context.scene.collection"))
vs=[];fs=[];count=0
for o in root.children:
 ev=o.evaluated_get(b.context.evaluated_depsgraph_get());me=ev.data;me.calc_loop_triangles();m=o.matrix_local
 c=ev.active_material.node_tree.nodes.get('Principled BSDF').inputs[0].default_value[:3]
 vs.extend([(* (m@v.co),*(m.to_3x3().inverted().transposed()@v.normal).normalized(),*c) for v in me.vertices]);fs.extend([tuple(i+count for i in f.vertices) for f in me.loop_triangles]);count+=len(me.vertices)
print(count,len(fs),np.min(vs,0),np.max(vs,0));np.savez_compressed('/tmp/cloth.npz',v=np.array(vs,'f'),f=np.array(fs,'i'))
from PIL import Image,ImageDraw
v=np.array(vs);ix=np.array(fs);xy=np.column_stack((360+v[:,0]*400,640-640*(v[:,2]*.6125-.42875)));im=Image.new('RGBA',(720,1280));d=ImageDraw.Draw(im);cols=np.clip((v[:,6:9]**.455)*(.85+.15*np.maximum(0,-v[:,4:5]))*255,0,255).astype(int)
for tri in ix[np.argsort(-v[ix,1].mean(1))]:
 d.polygon([tuple(xy[j]) for j in tri],fill=tuple(cols[tri[0]]))
im.save('Barong.png')
