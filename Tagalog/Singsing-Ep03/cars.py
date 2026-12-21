exec(open('sets.py').read().split('for i in range(-6,7)')[0])
for i in range(-7,8):
 box(i*3,6,2,3,1,4,cream);box(i*3,5.41,2,2.78,.12,3.64,wood)
 box(i*3,5.23,3.6,2.65,.06,.04,warm)
 box(i*3,5,2,.25,1,4.4,stone)
for x in [-5,-3,0,3,5]:pot(x,3,0)
lamp((-3,-3,5),(0,0,0),1100,4)
lamp((4,2,3),(0,0,0),1700,3)
pre=set(s.objects)
def shell(rows,a):
 vs=[];fs=[]
 for j,(y,x,z,l) in enumerate(rows):
  vs.extend([(x*u,y,l+(z-l)*v) for u,v in [(-.96,0),(-1,.5),(-.95,.82),(-.8,.98),(0,1),(.8,.98),(.95,.82),(1,.5),(.96,0)]])
  if j:
   for k in range(9):fs.append(tuple(9*i+h for i,h in [(j-1,k),(j-1,(k+1)%9),(j,(k+1)%9),(j,k)]))
 fs.extend([tuple(reversed(range(9))),tuple(range(len(vs)-9,len(vs)))])
 me=b.data.meshes.new('Coachwork');me.from_pydata(vs,[],fs);o=b.data.objects.new('Sedan',me);s.collection.objects.link(o);me.materials.append(a)
 for p in me.polygons:p.use_smooth=True
 q=o.modifiers.new('Soft','BEVEL');q.width=.046;q.segments=4
shell([(-2.63,.83,.74,.18),(-2.52,.97,.91,.16),(-2,.995,1,.18),(-1,1,1.05,.18),(1.6,1,1.07,.18),(2.42,.93,.94,.24)],paint)
shell([(-1.22,.87,1,.94),(-.36,.82,1.56,.95),(.95,.82,1.56,.95),(1.94,.88,1,.95)],glass)
box(0,.29,1.55,1.27,1.37,.065,paint,.032)
box(0,-2.63,.57,.91,.08,.53,silver,.04);box(0,-2.68,.57,.865,.04,.49,rub)
for i in range(-10,11):box(i*.04,-2.711,.57,.014,.015,.455,silver,.005)
box(0,-2.64,.207,1.71,.075,.044,silver)
for h in [-1,1]:
 box(h*.655,-2.598,.69,.404,.12,.182,glass,.05)
 for j in [0,.085]:box(h*.655,-2.664,.655+j,.346,.018,.03,white)
 box(h*.68,-2.603,.36,.311,.09,.13,rub)
 box(h*.95,0,.9,.028,4.75,.022,silver)
 box(h*.793,.24,1.23,.065,.11,.54,paint)
 box(h*.98,-.69,1.091,.35,.205,.14,paint,.063)
 for y in [-1.65,1.55]:
  cyl(h*.96,y,.422,.42,.21,rub,True);cyl(h*1.07,y,.422,.292,.02,silver,True);cyl(h*1.083,y,.422,.26,.018,paint,True)
  for i in range(10):box(h*1.094,y,.422,.018,.024,.52,silver).rotation_euler.x=i*.314
  cyl(h*1.109,y,.422,.069,.032,gold,True)
for o in set(s.objects)-pre:
 for h in [-1,1]:
  q=o.copy();s.collection.objects.link(q);q.location.x+=h*3;q.location.y+=1.12
shoot('convoy',(1,-9,.97),(0,0,1.23),29)
shoot('sedan',(-4,-6.4,1.6),(0,-1,1),33)
shoot('grille',(.6,-4,.53),(0,-2.6,.68),31)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Convoy.blend'),compress=True)
