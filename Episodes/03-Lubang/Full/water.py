from pathlib import Path
import bpy as b, math
from mathutils import Vector,Matrix
from math import *
here=Path(__file__).resolve().parent
b.ops.wm.open_mainfile(filepath=str(here.parent/'Wharf/Wharf.blend'))
s=b.context.scene;cam=s.camera
def w(u):
 u=max(0,min(1,u));return u*u*(3-2*u)
def move(f,e,t,h,r=0):
 v=Vector(t)-Vector(e);cam.location=e;cam.rotation_euler=(v.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(radians(r),3,'Z')).to_euler()
 cam.data.lens=v.length*36/h;cam['focus']=v.length
 for o,k in [(cam,'location'),(cam,'rotation_euler'),(cam.data,'lens'),(cam,'["focus"]')]:o.keyframe_insert(data_path=k,frame=f)
for f in range(1,37):
 a=w((f-1)/25);v=w((f-28)/10)
 move(f,(-1.4+2.21*a,-7.84+3.18*a,5.2-4.33*a),(.08,0,1.59+.43*a+2.55*v),10.41-5.11*a,-4+6*a-6*v)
for f in range(82,112):
 a=w((f-82)/19);v=max(0,(f-85)/26);j=max(0,4*v*(1-v))
 move(f,(-2.12+2.76*a,-6.75+1.51*a,3.83-2.73*a),(-.33+.48*a,-.2,1.63+.88*j),7.16-2.05*a,-5+8*a)
for f in range(140,169):
 a=w((f-140)/30)
 move(f,(1.21-2.15*a,-4.82-2.82*a,1.06+3.91*a),(.12,.03,1.8),6.15+3.39*a,-3+5*a)
s.frame_end=251
for f in range(169,252):
 t=(f-169)/82;u=w(t*1.37)*.84+.16*t;a=.26+.42*t
 move(f,(-.16-7.47*cos(a),7.68-3.19*sin(a),8.9-7.4*u),(-.75-.68*t,7.38,-.12+.44*t),14.36-4.6*u,-4+6*u)
 boat=b.data.objects['Banca'];boat.location=(.4+.13*sin(3.2+2.4*t),7.38+.145*cos(3.2+2.4*t),-.818+.035*sin(9.6+7.2*t));boat.rotation_euler=tuple(radians(q) for q in (1.58*sin(10.2+7.2*t),.84*cos(9.6+7.2*t),-12+1.6*sin(3.2+2.4*t)))
 for k in ['location','rotation_euler']:boat.keyframe_insert(data_path=k,frame=f)
# Cut from the plane to the paper after frame 62. Keep the aircraft out of the tracking camera.
for name in ("Plane","Rotor1","Rotor-1"):
 obj=b.data.objects[name]
 for f,value in [(62,1.),(63,0.)]:
  obj.scale=(value,)*3;obj.keyframe_insert(data_path="scale",frame=f)
s.frame_set(1);b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(here/'Harbour.blend'),compress=True)
