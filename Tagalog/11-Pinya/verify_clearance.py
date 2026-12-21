import os
os.environ['NATIVE']='1'
exec(open("rounded.py").read())
# Conservative horizontal test against table & planter for all torso vertices.
k0=next(i-static for i,(o,me,c,k) in enumerate(meshes) if k==10 and 'torso' in o.name)
coords=np.array([(*v.co,1) for v in meshes[static+k0][1].vertices])
lowest=[(100,None)]*2
for i in range(4409):
 parts=[];person(0,i/60)
 w=coords@np.array(parts[k0]).T
 def dist(ht,sgn,edge):
  a=w[w[:,2]<=ht+.01]
  return (float(np.min((a[:,0]-edge)*sgn)),i)
 lowest=[min(v,d) for v,d in zip(lowest,[dist(.864,-1,-.725),dist(.693,1,-1.206)])]
print('Minimum torso X clearance in Blender units and frame index',lowest)
assert min(lowest)[0]>.003
