import os
os.environ['NATIVE']='1'
exec(open("curved.py").read())
# Conservative horizontal test against table & planter for visible garment width plus margin.
k0=next(i-static for i,(o,me,c,k) in enumerate(meshes) if k==10 and 'torso' in o.name)
coords=np.array([(*v.co,1) for v in meshes[static+k0][1].vertices if abs(v.co.x)<=.35 and v.co.z<.25])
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
for tag in (10,11):
 drawings=[me for o,me,c,k in meshes if k==tag]
 assert len(drawings)==1
 me=drawings[0]
 assert len(set((v.co.x,v.co.z) for v in me.vertices))==len(me.vertices)
 assert all(p.normal.y<0 for p in me.polygons)
 print('One open front surface',tag,len(me.vertices),len(me.polygons))
# Check that the drawn features cannot fold over themselves during expression changes.
for j in [0,1]:
 values=[stretch(j,i/60) for i in range(4409)]
 assert min(values)>-.24 and max(values)<.24
 print('Stretch range',j,min(values),max(values))
