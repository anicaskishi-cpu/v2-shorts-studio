exec(open('../Singsing-Ep03/sets.py').read().split('for i in range(-6,7)')[0])
red=mat('cinnabar',(.52,.045,.022));jade=mat('jade',(.035,.19,.19),.32)
sky.sun_elevation=.11;sky.sun_rotation=1.9
for j in range(22):
 x=r.uniform(-41,41);y=r.uniform(20,38)
 b.ops.mesh.primitive_ico_sphere_add(subdivisions=3,location=(x,y,-4))
 o=finish(mat(str(j),(.06,.12+y/400,.16+y/280)));o.scale=(r.uniform(3,7),6,r.uniform(8,23))
 for v in o.data.vertices:v.co*=r.uniform(.89,1.08)
for j in range(7):box(0,4+j*.38,.1+j*.18,10,.9,.25,cream)
for k in range(3):
 z=k*2.6+1.2;w=5-.95*k
 box(0,8,z,2*w,5,.26,wood)
 for d in [-1,1]:
  for i in [1, .42]:
   x=d*i*(w-.33)
   cyl(x,5.7,z+1.32,.17,2.64,red)
   for l in [.23,2.33]:cyl(x,5.7,z+l,.21,.16,gold)
   cyl(x,5.25,z+1.99,.21,.45,warm)
 box(0,7,z+1.18,w*1.82,.4,2.4,red)
 for i in range(-8,9):box(w*.1*i,6.72,z+1.26,.049,.08,2.2,gold)
 for i in range(-16,17):
  x=i*(w+1)/16;h=z+2.5+.78*(i/16)**4
  box(x,7,h,.4,6,.16,jade).rotation_euler.x=.29
  cyl(x,4.15,h-.85,.095,.12,gold)
 box(0,7,z+3.33,2*w,1,.22,dark)
for d in [-1,1]:
 for y in [0,2,4]:
  x=d*2.28;cyl(x,y,.52,.17,1,stone);box(x,y,1,.62,.62,.14,stone);box(x,y,1.31,.42,.42,.54,warm);box(x,y,1.65,.72,.72,.15,dark)
lamp((1,-1,10),(0,5,3),2400,8)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Temple.blend'),compress=True)
shoot('temple',(0,-6,1.8),(0,6,4.18),23)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Temple.blend'),compress=True)
