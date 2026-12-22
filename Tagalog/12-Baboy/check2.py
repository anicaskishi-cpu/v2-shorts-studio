import os
os.environ['NATIVE']='1'
exec(open('revise.py').read())
first={}
for i in range(0,5541,6):
 t=i/60;eye,_,_=camera(t)
 for j,m in enumerate(scene(t)):
  name=meshes[static+j][0].name
  if 'Belly' in name or 'Rump' in name or 'Cheek' in name or 'torso' in name:
   a=m.inverted()@eye
   if (a.length<1.24 if "torso" not in name else abs(a.x)<.5 and abs(a.y)<.3 and abs(a.z)<.71):first[round(t,1)]=name
print(first)
