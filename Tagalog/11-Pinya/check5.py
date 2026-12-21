import os
os.environ['NATIVE']='1'
exec(open("solid.py").read())
# Conservative horizontal test against table & planter for all torso vertices.
k0=next(i-static for i,(o,me,c,k) in enumerate(meshes) if k==12 and 'torso' in o.name)
coords=np.array([(*v.co,1) for v in meshes[static+k0][1].vertices])
lowest=[(100,None)]*2
for i in range(720):
 parts=[];person(0,i/60)
 w=coords@np.array(parts[k0]).T
 def dist(ht,sgn,edge):
  a=w[w[:,2]<=ht+.01]
  return (float(np.min((a[:,0]-edge)*sgn)),i)
 lowest=[min(v,d) for v,d in zip(lowest,[dist(.864,-1,-.725),dist(.693,1,-1.206)])]
print('Minimum torso X clearance in Blender units and frame index',lowest)
assert min(lowest)[0]>.003
import bmesh
for tag in (10,11,12,13):
 objs=[o for o,me,c,k in meshes if k==tag]
 assert len(objs)==1
 bm=bmesh.new();bm.from_mesh(objs[0].data)
 assert all(ed.is_manifold for ed in bm.edges)
 print(objs[0].name, 'volume',bm.calc_volume())
 assert bm.calc_volume()>0
 bm.free()
