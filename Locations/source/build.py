"""V2 set library, build with bpy 5.3.1 from a Python shell."""
import bpy as b, os, math, random, sys
from math import *
from mathutils import Vector as V, Matrix
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parents[1]
name=sys.argv[1]
town=name=='Bakery'
random.seed(53)
U=random.uniform; pick=random.choice
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=int(os.getenv('SAMPLES','7'));s.cycles.use_denoising=True
s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2;s.cycles.transparent_max_bounces=10
s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100
s.render.fps=24;s.frame_end=96;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.3
s.world=b.data.worlds.new('Cool skylight');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.39,.57,.94,1)
s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.72 if not town else .56
def col(key):
 global C
 C=b.data.collections.get(key)
 if not C:C=b.data.collections.new(key);s.collection.children.link(C)
def add(n,data):
 ob=b.data.objects.new(n,data);C.objects.link(ob);return ob
def rgb(h):
 return tuple((int(h[k:k+2],16)/255)**2.2 for k in (0,2,4))+(1,)
def nodes(mat):
 mat.use_nodes=True;t=mat.node_tree
 return t.nodes.new,t.links.new,t.nodes['Principled BSDF'],t.nodes['Material Output']
def conn(node,a,port,value):
 if isinstance(value,b.types.NodeSocket):a(value,node.inputs[port])
 else:node.inputs[port].default_value=value
def tint(c,x):return tuple(k*x for k in c[:3])+(1,)
mats={}
def material(code):
 if code in mats:return mats[code]
 h,_,mode=code.partition(':');c=rgb(h)
 m=b.data.materials.new(code);mats[code]=m;m.diffuse_color=c
 N,L,P,O=nodes(m);P.inputs['Base Color'].default_value=c;P.inputs['Roughness'].default_value=.77
 if mode in ('brass','metal','glass'):
  P.inputs['Metallic'].default_value=.64;P.inputs['Roughness'].default_value=.25 if mode!='glass' else .12
 if mode.startswith('lamp'):
  P.inputs['Emission Color'].default_value=c;P.inputs['Emission Strength'].default_value=float(mode[4:])
 if mode in ('rock','soil','wood','timber','leaf','brick','paint','bread','cloth'):
  pos=N('ShaderNodeNewGeometry');pos.location=(-1010,290);p=pos.outputs['Position']
  if mode in ('wood','timber'):
   v=N('ShaderNodeVectorMath');v.operation='MULTIPLY';v.location=(-800,290);L(p,v.inputs[0]);v.inputs[1].default_value=(.48,6,9) if mode=='wood' else (7,7,.45);p=v.outputs[0]
  q=N('ShaderNodeTexNoise');q.location=(-590,310)
  L(p,q.inputs[0]);q.inputs['Scale'].default_value=dict(soil=3,leaf=4,wood=2.8,timber=2.8,rock=4,brick=8,paint=6,bread=18,cloth=15)[mode]
  q.inputs['Detail'].default_value=5;q.inputs['Roughness'].default_value=.7
  r=N('ShaderNodeValToRGB');r.location=(-345,410);L(q.outputs[0],r.inputs[0])
  rr=r.color_ramp.elements;rr[0].position=.28;rr[1].position=.74
  rr[0].color=tint(c,.27 if mode in ('soil','wood','timber') else .58);rr[1].color=tint(c,1.54 if mode!='paint' else 1.23)
  L(r.outputs[0],P.inputs['Base Color'])
  d=N('ShaderNodeBump');d.location=(-310,-15);d.inputs['Strength'].default_value=.42;d.inputs['Distance'].default_value=.048 if mode in ('rock','soil') else .011;L(q.outputs[0],d.inputs['Height']);L(d.outputs[0],P.inputs['Normal'])
 return m
batches={}
def poly(points,faces,c,bev=0,smooth=False,key=''):
 batch=(C.name,key or C.name[4:],bev,smooth)
 if batch not in batches:batches[batch]=([],[],[],{})
 verts,fs,ids,mi=batches[batch];n=len(verts);verts.extend(points);mid=mi.setdefault(c,len(mi))
 fs.extend(tuple(n+j for j in face) for face in faces);ids.extend([mid]*len(faces))
def flush():
 global C
 for (cn,n,w,sm),(vs,fs,ids,mi) in batches.items():
  C=b.data.collections[cn];mesh=b.data.meshes.new(n);mesh.from_pydata(vs,[],fs)
  for c in mi:mesh.materials.append(material(c))
  mesh.polygons.foreach_set('material_index',ids)
  if sm:mesh.polygons.foreach_set('use_smooth',[True]*len(ids))
  mesh.update();o=add(n,mesh)
  if w:
   mod=o.modifiers.new('Worn bevel','BEVEL');mod.width=w;mod.segments=2;mod.use_clamp_overlap=False;mod.harden_normals=True
   o.modifiers.new('Flat faces','WEIGHTED_NORMAL')
 batches.clear()
cubeF=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(x,y,z,a,d,h,c,bev=0,ang=0,key=''):
 u=cos(ang);v=sin(ang)
 pts=[(x+i*a*u*.5-j*d*v*.5,y+j*d*u*.5+i*a*v*.5,z+k*h*.5) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 poly(pts,cubeF,c,bev,key=key)
def extr(P,y,D,c,bev=0,key=''):
 n=len(P)
 if sum(x*z1-z*x1 for (x,z),(x1,z1) in zip(P,P[1:]+P[:1]))<0:P=P[::-1]
 poly([(x,y+dy,z) for dy in (0,D) for x,z in P],[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],c,bev,key=key)
def pipe(a,b,r,c,r2=None,n=12,key=''):
 a=V(a);b=V(b);v=(b-a).normalized();u=v.orthogonal().normalized();w=v.cross(u)
 p=[base+rad*(u*cos(t*tau/n)+w*sin(t*tau/n)) for base,rad in ((a,r),(b,r if r2 is None else r2)) for t in range(n)]
 poly(p,[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],c,key=key)
def ball(x,y,z,rx,ry,rz,c,n=10,key=''):
 l=n//2
 pts=[(x+rx*cos(i*tau/n)*sin(pi*j/l),y+ry*sin(i*tau/n)*sin(pi*j/l),z-rz*cos(pi*j/l)) for j in range(l+1) for i in range(n)]
 poly(pts,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(l) for i in range(n)],c,smooth=True,key=key)
def cable(points,r,c):
 for a,b in zip(points,points[1:]):pipe(a,b,r,c,n=8)
def sun(v,energy,color,size):
 light=b.data.lights.new('Late afternoon','SUN');light.energy=energy;light.color=rgb(color)[:3];light.angle=radians(size)
 o=add('Sunlight',light);o.location=v;o.rotation_euler=(-V(v)).to_track_quat('-Z','Y').to_euler()
def lamp(x,y,z,p,col='ffbb68',r=.33):
 data=b.data.lights.new('Practical','POINT');data.color=rgb(col)[:3];data.energy=p;data.shadow_soft_size=r;ob=add('Pool of light',data);ob.location=(x,y,z)
def sky():
 m=material('80b8fe');N,L,P,O=nodes(m);p=N('ShaderNodeNewGeometry').outputs['Position']
 q=N('ShaderNodeTexNoise');L(p,q.inputs[0]);q.inputs['Scale'].default_value=.097;q.inputs['Detail'].default_value=5
 r=N('ShaderNodeValToRGB');L(q.outputs[0],r.inputs[0]);a,d=r.color_ramp.elements;a.color=rgb('4686e1' if not town else '86a9dd');a.position=.42;d.position=.64;d.color=rgb('fff7e5')
 e=N('ShaderNodeEmission');L(r.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.65;L(e.outputs[0],O.inputs[0])
 box(0,40,5,140,.1,100,'80b8fe')
def hero(person,x,y,H):
 col('90  Cast • toggle for clean plate')
 image=b.data.images.load(str(root/'source'/'Cast'/(person+'.png')));image.pack()
 w=H*9/16
 me=b.data.meshes.new('Paper figure');me.from_pydata([(-w/2,0,-.029*H),(w/2,0,-.029*H),(w/2,0,.971*H),(-w/2,0,.971*H)],[],[(0,1,2,3)])
 uv=me.uv_layers.new()
 for i,p in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=p
 o=add(person,me);o.location=(x,y,0);o.rotation_euler.z=atan2(cam.location.x-x,y-cam.location.y)
 m=b.data.materials.new(person);me.materials.append(m);N,L,P,O=nodes(m);q=N('ShaderNodeTexImage');q.image=image;q.location=(-600,180)
 L(q.outputs[0],P.inputs['Base Color']);L(q.outputs[0],P.inputs['Emission Color']);P.inputs['Emission Strength'].default_value=.58;L(q.outputs[1],P.inputs['Alpha']);P.inputs['Specular IOR Level'].default_value=.05
def leaf(p,a,l,w,c,climb=.45):
 x,y,z=p;dx=cos(a)*l;dy=sin(a)*l;u=-sin(a)*w;v=cos(a)*w
 poly([p,(x+.48*dx+u,y+.48*dy+v,z+l*(climb*.66+.22)),(x+dx,y+dy,z+l*climb),(x+.49*dx-u,y+.49*dy-v,z+l*(climb*.63+.19)),(x+.5*dx,y+.5*dy,z+l*(climb*.65+.29))],[(4,0,3),(4,3,2),(4,2,1),(4,1,0)],c)
def spray(x,y,z,r,n=60):
 for i in range(n):
  a=U(0,tau);b=U(0,r);p=(x+b*cos(a),y+b*sin(a),z+U(-.46,.62)*r)
  leaf(p,a,U(.18,.47)*r,.092*r,pick(['6a962f','96bc48','4d812c','b0ba32','307344','326334']),U(-.5,1.3))
def tree(x,y,z,scale):
 c='6b432b:timber';pipe((x,y,z),(x+.27,y,z+scale*.7),scale*.046,c,scale*.019)
 for j in range(10):
  a=U(0,tau);rad=U(.1,.36)*scale;X=x+rad*cos(a);Y=y+rad*sin(a);Z=z+U(.56,1)*scale
  pipe((x+.2,y,z+.38*scale),(X,Y,Z),scale*.022,c,.024)
  spray(X,Y,Z,.198*scale,360)
def camera():
 global cam
 col('00  Camera and lighting')
 ca=b.data.cameras.new('Vertical 9 by 16');ca.sensor_fit='VERTICAL';ca.sensor_height=36;ca.lens=32 if town else 34;ca.clip_end=160
 cam=add('Camera • slow push in',ca);s.camera=cam
 for f,eye,target in [(1,(-.27,-5.25,1.39),(.08,.5,1.77)),(96,(.42,-4.36,1.59),(-.1,.2,1.52))] if not town else [(1,(-.82,-5.38,1.54),(.02,.45,1.86)),(96,(.02,-4.37,1.6),(-.12,.26,1.48))]:
  cam.location=eye;cam.rotation_euler=(V(target)-V(eye)).to_track_quat('-Z','Y').to_euler()
  for prop in ['location','rotation_euler']:cam.keyframe_insert(data_path=prop,frame=f)
 s.frame_set(1);ca.dof.use_dof=True;ca.dof.focus_distance=5.55;ca.dof.aperture_fstop=5.8
 for f,d in [(1,5.55),(96,4.62)]:
  ca.dof.focus_distance=d;ca.keyframe_insert(data_path='dof.focus_distance',frame=f)
 sky()
camera()
exec((root/'source'/('bakery.py' if town else 'gate.py')).read_text())
flush();s.frame_set(1)
for ar in b.context.screen.areas:
 if ar.type=='VIEW_3D':
  ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.overlay.show_overlays=False;ar.spaces.active.shading.color_type='MATERIAL'
s.render.filepath='//frames/'+name+'-'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender'/(name+'.blend')),compress=True)
