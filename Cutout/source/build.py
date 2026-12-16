"""Last Snack | Blender 5.3.1. Units are metres. +Z is up, -Y is front."""
import bpy as b, math, os, sys, random, json, pathlib
from math import sin,cos,pi,radians as R,sqrt
from mathutils import Vector,Matrix,Euler
import numpy as np
root=pathlib.Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.fps=24
s.frame_end=312
s.render.resolution_x=1080
s.render.resolution_y=1920
s.render.resolution_percentage=100
s.view_settings.view_transform='Standard'
s.world=b.data.worlds.new('Daylight')
s.world.color=(.23,.25,.39)
ink='211928'; snow='fffdf5'; gold='ffb223'; dark='163358'; coral='fa4940'; mint='54f6d7'
def coll(n):
 global C
 C=b.data.collections.new(n);s.collection.children.link(C);return C
coll('00  |  Director')
def mat(h):
 if h in b.data.materials:return b.data.materials[h]
 m=b.data.materials.new(h);m.diffuse_color=(*[int(h[i:i+2],16)/255 for i in (0,2,4)],1)
 m.diffuse_color=(*[pow(q,2.2) for q in m.diffuse_color[:3]],1)
 return m
def obj(n,p,at,data=None,c=None,edge=0,style=0):
 o=b.data.objects.new(n,data);C.objects.link(o);o.parent=p;o.location=at
 if c:
  if len(data.materials)==0:data.materials.append(mat(c))
  o.material_slots[0].link='OBJECT';o.material_slots[0].material=mat(c)
  o['outline']=edge;o['style']=style
 else:o.empty_display_size=.1
 return o
def group(n,p=None,a=(0,0,0)):return obj(n,p,a)
def mesh(n,v,f,smooth=True):
 m=b.data.meshes.new(n);m.from_pydata(v,[],f);m.update()
 if smooth:m.polygons.foreach_set("use_smooth",np.ones(len(f),bool))
 return m
cache={}
def lathe(n,p,a,rings,c,e=0,k=0,N=36):
 # rings (height, X radius, Y radius, X offset)
 key=tuple(rings),N
 if key not in cache:
  v=[(rx*cos(t*2*pi/N)+(tail[0] if tail else 0),ry*sin(t*2*pi/N),z) for z,rx,ry,*tail in rings for t in range(N)]
  f=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(rings)-1) for i in range(N)]
  f+=[tuple(reversed(range(N))),tuple(range(len(v)-N,len(v)))]
  cache[key]=mesh(n,v,f)
 return obj(n,p,a,cache[key],c,e,k)
def ball(p,a,dim,c,e=0,k=0,n='Oval',N=24):
 if type(dim) in (float,int):dim=(dim,)*3
 o=lathe(n,p,a,[(sin(t),cos(t),cos(t)) for t in np.linspace(-1.569,1.569,N//2+1)],c,e,k,N)
 o.scale=dim;return o
def box(p,a,d,c,r=0,e=0,k=0,n='Panel'):
 key=tuple(d),r
 if key not in cache:
  x,y,z=[q/2 for q in d]
  v=[(i*x,j*y,l*z) for l in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  cache[key]=mesh(n,v,[(0,3,2,1),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)],False)
 o=obj(n,p,a,cache[key],c,e,k)
 if r:
  m=o.modifiers.new('Soft corners','BEVEL');m.width=r;m.segments=4
 return o
def rod(p,a,u,r,c=ink,k=1,e=0,n='Stroke',N=10):
 delta=Vector(u)-Vector(a);o=lathe(n,p,a,[(0,1,1),(1,1,1)],c,e,k,N)
 o.scale=(r,r,delta.length);o.rotation_euler=delta.to_track_quat('Z','Y').to_euler();return o
def path(p,pts,r,c=ink,k=1,e=0,n='Line',N=8):
 v=[];f=[];pts=list(map(Vector,pts));last=None
 for j,a in enumerate(pts):
  t=(pts[min(len(pts)-1,j+1)]-pts[max(0,j-1)]).normalized()
  x=(-t.cross(last) if last is not None else t.cross((Vector((0,1,0)) if abs(t.y)<.9 else Vector((1,0,0))))).normalized()
  last=t.cross(x)
  for i in range(N):
   q=i*2*pi/N;v.append(a+r*(x*cos(q)+last*sin(q)))
   if j:
    h=j*N;f.append((h-N+i,h-N+(i+1)%N,h+(i+1)%N,h+i))
 f+=[tuple(reversed(range(N))),tuple(range(len(v)-N,len(v)))]
 return obj(n,p,(0,0,0),mesh(n,v,f),c,e,k)
def flat(p,points,y,c,k=1,n='Badge'):
 return obj(n,p,(0,0,0),mesh(n,[(x,y,z) for x,z in points],[tuple(range(len(points)))],False),c,0,k)
def txt(p,a,body,size,c,k=1,ang=0):
 m=b.data.curves.new(body,'FONT');m.body=body;m.size=size;m.align_x='CENTER';m.align_y='CENTER';m.offset=size*.012
 o=obj(body,p,a,m,c,0,k);o.rotation_euler=(pi/2,R(ang),0);return o
def key(o,prop,f,val):
 setattr(o,prop,val);o.keyframe_insert(data_path=prop,frame=f)
def scale(o,f,q):key(o,'scale',f,(q,)*3)
def rot(o,f,x,y=0,z=0):key(o,'rotation_euler',f,tuple(map(R,(x,y,z))))
def loc(o,f,a):key(o,'location',f,a)
def camera():
 ca=b.data.cameras.new('Portrait');o=obj('Camera',None,(0,-6,1.5),ca);s.camera=o;ca.lens=44;ca.sensor_fit='VERTICAL';ca.sensor_height=36;ca.clip_end=150;return o
cam=camera()
def shot(f,eye,target,H,roll=0,mark=''):
 loc(cam,f,eye);v=Vector(target)-Vector(eye)
 key(cam,'rotation_euler',f,(v.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(R(roll),3,'Z')).to_euler())
 key(cam.data,'lens',f,v.length*36/H)
 if mark:s.timeline_markers.new(mark,frame=f)
def light(a,power,color,size):
 d=b.data.lights.new('Softbox','AREA');d.energy=power;d.color=color;d.shape='DISK';d.size=size
 o=obj('Softbox',None,a,d);o.rotation_euler=(Vector((0,0,1.45))-Vector(a)).to_track_quat('-Z','Y').to_euler()
light((-3,-4,6),440,(1,.8,.63),5);light((4,-3,3),275,(.52,.78,1),4);light((-2,3,5),620,(1,.46,.26),3)
faces={'Ready':('dots','smile'),'Delighted':('happy','laugh'),'Smug':('focus','smile'),'Startled':('rings','o'),'Worried':('worry','frown'),'Grit':('shut','teeth'),'Panic':('rings','teeth'),'Focus':('focus','line'),'Deadpan':('flat','line'),'Blink':('shut','line'),'Sigh':('shut','open'),'Shout':('angry','open'),'Suspicious':('ask','frown'),'Smile':('happy','smile'),'Talk':('focus','talk'),'Round':('focus','o'),'Clench':('dots','teeth'),'Whistle':('worry','o')}
exec((root/'source'/'paper.py').read_text())
def smooth():
 for act in b.data.actions:
  for layer in act.layers:
   for strip in layer.strips:
    for bag in strip.channelbags:
     for fc in bag.fcurves:
      for pt in fc.keyframe_points:pt.interpolation='CONSTANT' if act.name.startswith('Face /') else 'LINEAR'
def save(n):
 smooth();s.frame_set(1)
 for area in b.context.screen.areas if b.context.screen else []:
  if area.type=='VIEW_3D':
   area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.shading.color_type='MATERIAL';area.spaces.active.overlay.show_overlays=False;area.spaces.active.shading.light='FLAT';area.spaces.active.shading.show_object_outline=False
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=str(root/n),compress=True)
coll('01  |  Kit');kit=Actor('Kit')
if 'cast' in sys.argv:
 coll('02  |  Pip');pip=Actor('Pip',True)
 for a,x,size in [(kit,-.76,1),(pip,.76,.9)]:
  a.root.location.x=x;a.root.scale=(size,)*3
  for i,q in enumerate(faces):
   a.pose(1+12*i,q)
   if a==kit:s.timeline_markers.new(q,frame=1+12*i)
 shot(1,(0,-7,1.65),(0,0,1.4),5.41)
 s.frame_end=12*len(faces);kit.bake(1);pip.bake(1);save('assets/Cast.blend')
else:
 exec((root/'source'/'story.py').read_text())
