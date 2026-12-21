import bpy as b,numpy as np,random,os,sys,subprocess,json
from math import *
from mathutils import Vector as V,Matrix as M
from functools import lru_cache
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.fps=60;s.render.resolution_x=1080;s.render.resolution_y=1920;s.frame_end=4409;s.render.resolution_percentage=100
I=M.Identity(4);T=lambda *a:M.Translation(a);D=lambda *a:M.Diagonal((*a,1));R=lambda a:M.Rotation(a,4,'Y');X=lambda a:M.Rotation(a,4,'X');Z=lambda a:M.Rotation(a,4,'Z')
def e(t,a,d):
 u=min(1,max(0,(t-a)/(d-a)));return u*u*(3-2*u)
rng=random.Random(37);u=rng.uniform
ink='171328';boot='382331';gold='e7a342';skin='fff0d8';white='fff6e5';steel='adbacc';denim='224473';orange='ed4816'
def rgb(c):return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
@lru_cache(None)
def material(c,k):
 m=b.data.materials.new(c+str(k));m.use_nodes=True;n=m.node_tree.nodes.get('Principled BSDF');n.inputs[0].default_value=(*(a**2.2 for a in rgb(c)),1);n.inputs['Metallic'].default_value=.8 if k==3 else 0;n.inputs['Roughness'].default_value=.27 if k==3 else .84;m.diffuse_color=n.inputs[0].default_value
 if k==5:n.inputs['Emission Color'].default_value=m.diffuse_color;n.inputs['Emission Strength'].default_value=5
 return m
@lru_cache(None)
def shape(typ):
 if typ not in ["cube","box","ball","coat","head","cone"]:return custom(typ)
 if typ=="cow":
  me=b.data.meshes.new('Steer');me.from_pydata(vs,[],fs);me.update();o=b.data.objects.new('smooth',me);s.collection.objects.link(o);o.modifiers.new('Sculpt','SUBSURF').levels=2;b.context.view_layer.update();mesh=b.data.meshes.new_from_object(o.evaluated_get(b.context.evaluated_depsgraph_get()));b.data.objects.remove(o,do_unlink=True);return mesh
 if typ=='cube':
  b.ops.mesh.primitive_cube_add();o=b.context.object;mod=o.modifiers.new('Edges','BEVEL');mod.width=.064;mod.segments=2;b.ops.object.modifier_apply(modifier=mod.name)
 elif typ=='box':b.ops.mesh.primitive_cube_add();o=b.context.object
 elif typ=='cone':b.ops.mesh.primitive_cone_add(vertices=20,radius1=1,radius2=.035,depth=2);o=b.context.object
 else:
  b.ops.mesh.primitive_uv_sphere_add(segments=40 if typ=='head' else 20,ring_count=26 if typ=='head' else 12);o=b.context.object
  if typ in ('head','coat'):
   for v in o.data.vertices:v.co=[copysign(abs(q)**(.73 if typ=='head' else .57),q) for q in v.co]
 me=o.data;b.data.objects.remove(o,do_unlink=True);return me
def mesh(n,vs,fs):
 me=b.data.meshes.new(n);me.from_pydata(vs,[],fs);me.update();return me
def custom(typ):
 vs=[];fs=[]
 if typ=='blade':
  xy=[(0,-.02),(.23,-.047),(.4,-.068),(.51,-.047),(.64,.041),(.42,.038),(.06,.019),(0,.012)]
  vs=[(x,y,z) for y in [-.009,.009] for x,z in xy];fs=[tuple(range(8)),tuple(range(15,7,-1))]+[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]
 elif typ.startswith('leaf'):
  n=16 if typ=='leaf' else 5
  for i in range(n+1):
   f=i/n;w=.063*(1-f**1.69)+.001
   for m in [-1,0,1]:vs.append((f*f*.9+.12*f+.024*abs(m),m*w,.99*f-.62*f*f+.024*abs(m)))
   if i:
    for j in [0,1]:
     k=i*3+j;fs.append((k-3,k,k+1,k-2))
 elif typ=='fruit':
  def pt(a,h,r):
   w=.158*max(.03,1-(h/.24)**4)**.4+r
   return (w*cos(a),w*sin(a),h)
  for i in range(13):
   h=(i-6)*.0355
   for l in range(11):
    a=(l+i*.5)*tau/11;idx=len(vs)
    for q,r in [(1,0),(.78,.012),(.44,.018),(.23,.012),(.11,.021)]:
     for j in range(6):
      ang=tau*(j+.5)/6;vs.append(pt(a+q*.332*cos(ang),h+q*.024*sin(ang),r))
    for j in range(4):
     for k in range(6):
      m=idx+j*6+k;z=idx+j*6+(k+1)%6;fs.append((m,z,z+6,m+6))
    fs.append(tuple(range(idx+24,idx+30)))
 elif typ=='patch':
  for i in range(22):
   a=i*2.4;r=.3+.045*(i%11);k=len(vs)
   for j in range(5):
    f=j*.25
    for d in [-1,1]:
     x=r*f**1.6;y=d*.063*(1-f**2)
     vs.append((x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),.82*f-r*f*f*.72))
    if j:fs.append((k+j*2-2,k+j*2,k+j*2+1,k+j*2-1))
 elif typ.startswith('mount'):
  l=int(typ[-1]);n=161
  for j in range(18):
   for i in range(n):
    x=(i-80)*.75;f=j/17;z=4+l*2+1.84*cos(.264*x+l*8)+1.25*sin(.48*x-2*l)+.53*sin(.69*x+.54*j)+.28*cos(1.22*x+j)
    vs.append((x,12+l*10+j*.65,z*f-.4))
    if i*j:k=len(vs)-1;fs.append((k-n-1,k-n,k,k-1))
 return mesh(typ,vs,fs)

@lru_cache(None)
def model(typ,c,k):
 me=shape(typ).copy()
 for f in me.polygons:f.use_smooth=typ not in ['cube','box','blade']
 me.materials.append(material(c,k));return me
meshes=[];anim=[];parts=[];group='Barn';base=I
def part(name,pos,dim,c,k=0,typ='ball',rot=I):
 mat=base@T(*pos)@rot@D(*dim)
 if init:
  me=model(typ,c,k);o=b.data.objects.new(group+' • '+name,me);s.collection.objects.link(o);meshes.append((o,me,c,k))
  if k in (1,2,3,4,6) and group!='Barn':
   if len(me.materials)==1:me.materials.append(material(ink,0));me.materials[1].use_backface_culling=True
   mod=o.modifiers.new('Navy silhouette','SOLIDIFY');mod.thickness=-.024;mod.use_flip_normals=True;mod.material_offset=1
  o.matrix_world=mat
 parts.append(mat)
def bar(a,d,r,c,k=1,name='trim',typ='ball'):
 q=V(d)-V(a);part(name,(V(a)+V(d))/2,(r,r,q.length*.5+(r*.57 if typ=='ball' else 0)),c,k,typ,q.to_track_quat('Z','Y').to_matrix().to_4x4())
def box(p,d,c,k=0,rot=I):part('beam',p,d,c,k,'box',rot)
init=True
box((0,5,-.12),(70,43,.119),'98633a',21)
for n in range(3):part('Kitanglad',(0,0,0),(1,1,1),['41873b','296952','286182'][n],22,'mount'+str(n))
for j in range(42):
 x=u(-48,48);z=u(6,19)
 part('Cloud',(x,47,z),(u(3,8),2,u(.66,1.37)),'fffbee',23)
for j in range(-4,17):
 for i in range(-13,14):
  x=i*.96+.3*j*.27;y=j*.94
  if abs(x)<3.1 and y<1.57:continue
  r=u(.68,1.21)
  part('Rows',(x,y,0),(r,r,r),rng.choice(['40922b','2d822d','387e22','2f8e4d','618d23']),20,'patch',Z(u(0,6)))
  if i%3==0 and j%2==0:
   part('Harvest',(x,y,.465*r),(.127,.127,.184),'efa424',24,'ball')
   part('Spikes',(x,y,.58*r),(.244,.244,.46),'61801d',20,'patch')
for x in range(-13,13,2):
 box((x,5.3,.54),(.056,.054,.54),'724124',8)
 for z in [.47,.84]:box((x+1,5.37,z),(1.05,.038,.047),'ac6934',8)
for x in [-5.2,4.55]:
 for j in [-1,1]:
  box((x+1.12*j,7,1.15),(.065,.078,1.15),'58321e',8)
  box((x+.74*j,8,2.59),(.896,1.28,.101),'83441f',8,R(.506*j))
  for n in range(30):box((x+.76*j,6.78+.086*n,2.645),(.89,.031,.092),'b0783c',8,R(.506*j))
 box((x,8,.77),(1.19,.92,.71),'b97940',8)
for n in range(410):
 x=u(-5,5);y=u(-2,6)
 if abs(x)<2.56 and y<.99:continue
 part('Grass',(x,y,0),(.19,.19,u(.18,.53)),'7fb636',20,'patch')
for n in range(5):box((-.29,-.38+n*.153,.82),(.435,.074,.044),'bd7042',8)
for x in [-.61,.031]:
 for y in [-.33,.17]:box((x,y,.386),(.047,.047,.412),'6e4220',8)
# Open demonstration bed
box((-1.85,.134,.337),(.57,.627,.337),'643b23',21)
for x in [-2.45,-1.25]:box((x,.141,.343),(.044,.646,.35),'9b542b',8)
for j in range(66):
 part('Gravel',(u(-2.38,-1.32),-.502,u(.052,.616)),(.015,.007,.013),'94613c',1)
static=len(parts);stat=parts;init=True
from PIL import Image
import functools
pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice.mp3','-ar','24000','-ac','1','-f','f32le','-']),np.float32)
amp=np.sqrt(np.convolve((np.pad(pcm,(0,4410*400-len(pcm))).reshape(-1,400)**2).mean(1),[.18,.5,.26,.06],'same'))
import re
def cues():
 lines=[(float(x),s) for x,s in (l.rstrip().split(' ',1) for l in open('cues'))]
 def stamp(t):return '00:%02d:%02d,%03d'%(int(t/60),int(t)%60,round(t*1000)%1000)
 out=open('Pinya.srt','w');n=0;phon=[]
 for (a,txt),(z,_) in zip(lines,lines[1:]):
  if txt=='-':phon.append((a,''));continue
  n+=1;print(n,stamp(a)+' --> '+stamp(z),txt,'',sep='\n',file=out)
  words=re.findall('[a-z]+',txt.lower().replace('’','').replace('-','').replace('mga','manga').replace('crown','kraun'))
  wt=np.array([len(w)**.71 for w in words])
  for w,f in zip(words,wt/wt.sum()):phon.append((a,w));a+=f*(z-lines[lines.index((z,_))-1][0])
 return phon+[(74,'')]
phon=cues()
def mouth(t):
 a=amp[min(4408,round(t*60))]
 for (start,word),(end,_) in zip(phon,phon[1:]):
  if start<=t+.017<end:break
 if not word or a<.022:return 'rest'
 j=min(len(word)-1,int((t+.017-start)/(end-start)*len(word)));c=word[j]
 if c in 'bpm' and (a<.13 or not j):return 'rest'
 if c in 'ou' or 6.72<t<7.01:return 'oh' if a>.133 else 'o'
 if c in 'iey':return 'wide' if a>.085 else 'small'
 return 'open' if a>.19 else 'ah' if a>.128 else 'mid' if a>.065 else 'small'
@lru_cache(None)
def sprite(j,ang,emo,m):
 folder='faces/' if j else 'stripped/'
 for em in (emo,'Ready'):
  for mo in (m,'mid' if m=='wide' else m,'rest','ah'):
   f=folder+str(ang)+('_3' if j else '_5')+em+'_'+mo+'.png'
   if os.path.isfile(f):return f
@lru_cache(72)
def load(f):
 im=Image.open(f).convert('RGBA')
 if 'stripped' in f:im=Image.alpha_composite(garment,im)
 arr=np.array(im);arr[922:]=0
 tex=ctx.texture(im.size,4,arr.tobytes());tex.build_mipmaps();return tex
garment=Image.open('Barong.png').convert('RGBA')
def move(a,z,t):return sin(pi*e(t,a,z))
def crown(t):
 r=max(0,min(1,(t-.78)/.853));carry=e(t,22.6,25.6);plant=e(t,36.75,38.37);lift=move(1.7,5.81,t)
 return V((-.29-1.01*r-.55*carry,-.134-.16*r-.14*carry,1.298+.122*e(t,.78,.94)+3.58*r*(1-r)+.169*r+.118*lift-.096*carry-.802*plant-.062*e(t,43.1,44.18)))
def fruit(t):
 q=e(t,9.18,10.54)-e(t,11.06,12.81)
 return V((-.29-.226*q,-.134-.29*q,1.079+.231*q))
def other(t):
 g=e(t,64.43,65.47);p=e(t,68.34,69.54)
 return V((1.48-.23*g+.37*p,-.218-.12*g,.258+.966*g-1.196*p))
def person(j,t):
 global base,group
 group='Jose' if j else 'Daks'
 g=lambda a,b:e(t,a,b)
 walk=g(22.6,25.6)-g(50.7,52.18)
 slip=g(7.49,7.92)-g(11.61,13.13)
 flop=g(70.04,70.73);spring=move(70.73,71.25,t)
 wave=sin(14*t)*sin(pi*walk)
 x=.812+.612*slip+.426*flop if j else -.85-.196*walk
 y=-.015+.25*walk if j else -.064+.181*walk-.16*g(27,28)
 laugh=sin(23*t)*(move(10.56,12.23,t)+move(70.52,73.46,t))
 zz=1+(-.61*slip+.2*move(7.4,7.9,t)-.58*flop+.238*spring+.45*move(69.99,70.65,t) if j else .073*abs(wave)+.046*laugh)
 lean=(.19*move(6.75,7.46,t)+1.16*slip+.39*move(64.06,65.09,t)+.49*move(68.22,69.91,t)+1.48*flop if j else .109*move(.17,1.2,t)-.151*move(35.8,39,t)+.056*laugh)+.044*sin(4.8*t+j)
 q=1+.014*sin(6*t+j)-.123*(move(7.74,8.1,t)+move(70.56,70.98,t))*j
 root=T(x,y,zz)@R(lean)@Z(.11*sin(t*1.65))@D(1/q**.47,1,q);base=root
 talking=any(a<=t<b0 for a,b0 in [(0,4.03),(6.71,9),(61.2,66.5),(67.56,70.38)])==bool(j)
 mo=mouth(t) if talking else 'rest'
 if j:
  em='Startled' if t<1.74 or 6.65<t<10 or 61.1<t<63.35 or t>69.99 else 'Suspicious' if t<5.44 else 'Worried' if t<13 or 41<t<48 else 'Smug' if t>63.31 else 'Ready'
  ang=-1 if t<6.75 or 12<t<61 else 0
 else:
  em='Focus' if t<3.84 or 31<t<40 or 66.52<t<67.58 else 'Laugh' if 11.03<t<12 or 71.63<t<71.96 else 'Smile' if t<22 or t>68 else 'Ready'
  ang=1 if t<4.1 or 6<t<11 or t>60 else -1 if 27<t<45 else 0
 if (t+j*.54)%3.27<.102 or j and (7.77<t<7.97 or 70.21<t<70.53):em='Blink'
 sprites[j]=sprite(j,ang,em,mo)
 part('V2',(0,0,0),(.566,.003,1.01),white,10+j,'box')
 for d in [-1,1]:
  a=V((.087*d,.016,-.411));foot=V((.13*d+.182*wave*d+.26*j*d*(slip+flop),.011,-.97+.162*max(wave*d,0)+.244*max(d*sin(18*t),0)*j*(slip+flop)))
  knee=(a+foot)/2+V((.017*d+.114*(slip+flop)*j,0,0))
  bar(a,knee,.018,ink);bar(knee,foot,.017,ink);part('Shoe',foot+V((d*.04,-.032,0)),(.081,.102,.032),ink,2,'coat')
  a=V((d*.13,.008,.058));end=V((d*.291,-.095,-.36+.036*sin(t*8)));mid=V((d*.251,-.055,-.167))
  if j:
   up=move(.17,4.24,t)+g(6.72,7.47)-g(11,12.5)+move(60.9,63.6,t)+g(70,70.43)
   end+=V((d*.158*up,0,up*(.69+.132*sin(13*t+d))));mid.x+=d*.095*up
   if d==1:end=end.lerp(root.inverted()@(other(t)+V((-.164,-.066,.021))),g(63.6,64.45)-g(69.46,69.98))
   else:end=end.lerp(V((-.48,-.118,.196)),move(2,4,t)+move(66.84,69.9,t))
  elif d==-1:
   grip=g(1.08,1.63)-g(38.27,39.19);end=end.lerp(root.inverted()@(crown(t)+V((-.028,-.036,.021))),grip);mid.x=-.321
  else:
   end=end.lerp(root.inverted()@V((-.68,-.32,1.268+.062*cos(6*t))),1-g(1.13,2.14))
   end=end.lerp(root.inverted()@(fruit(t)+V((-.132,-.068,-.014))),g(8.64,9.18)-g(12.8,13.46))
   end=end.lerp(V((.434,-.067,.251)),move(4,6.61,t)+move(19,21,t)+move(52,54,t)+move(66,68,t)+move(70.4,73.7,t))
  if (end-a).length>.49:mid=a.lerp(end,.49)+V((d*.069,0,-.089))
  bar(a,mid,.016,ink);bar(mid,end,.016,ink);part('Joint',mid,(.017,)*3,ink)
  part('Hand',end,(.053,.05,.055),ink,2);part('Thumb',end+V((.037*d,0,.023)),(.023,.026,.029),ink)
  if not j and d==1:
   m=root@T(*end)@R(-1.07+1.34*g(.31,.899)+.38*g(.93,1.79))
   u0=g(1.61,2.214);base=T(*m.translation.lerp(V((-.612,-.399,.882)),u0))@R(-1.07+1.34*g(.31,.899)+.38*g(.93,1.79)-.65*u0)@X(-pi*.5*u0)
   part('Bolo',(0,0,.041),(1,1,1),steel,3,'blade')
   bar((-.14,0,.043),(.072,0,.043),.034,boot,2,'Grip','cube');box((.065,0,.044),(.015,.05,.057),gold,3)
   base=root
sprites=[None,None]
def pineapple(m,kind=1):
 global base
 base=m;part('Eyes',(0,0,0),(1,1,1),'f3aa16',4,'fruit')
 part('Core',(0,0,0),(.148,.148,.231),'ffba31',2,'coat')
 part('Juice',(0,0,.22),(.111,.111,.012),'ffe899',1)
def leaves(m,t,sz,drop=0,n=28):
 global base
 base=m
 for i in range(n):
  f=i/n;ang=i*2.399;d=drop*(i<7)
  r=(.225+.232*f)*sz
  part('Crown',(.043*cos(ang),.043*sin(ang),.012-d*.29),(r,r,r*(1+f*.8)),['528a15','81ad1d','226718','2b9140'][i%4],7,'leaf',Z(ang)@R(-f*.925+.054*sin(t*3+i)+d*1.26))
def scene(t):
 global base,group,parts,init
 parts=[];person(0,t);person(1,t)
 group='Pinya'
 g=lambda a,b:e(t,a,b)
 pineapple(T(*fruit(t)))
 b0=T(*other(t))@R(.115*sin(4*t)*move(65,69,t));pineapple(b0);leaves(b0@T(0,0,.215),t,.81,n=17)
 m=T(*crown(t))@R(-.56*move(.78,1.633,t)-.43*move(31,36.64,t))
 base=m
 part('Stem',(0,0,-.021),(.062,.062,.119),'dbc56d',1,'coat')
 part('Pulp',(0,0,-.092-.353*g(33.53,34.55)),(.092,.083,.057*(1-g(34.29,35.32))+.0001),'ffca39',1)
 grow=g(44.31,49.18)
 leaves(m,t,1+.96*grow,g(35.97,37.72))
 for i in range(16):
  f=g(38.23+(i%6)*.33,42.1+(i%5)*.47)
  def pt(r):return (-1.85+.441*sin(i*3.9)*r+.035*sin(8*r+i)*r,-.52-.008*i,.652-r*(.33+.206*cos(i*2))+.028*sin(r*16+i)*r)
  base=I
  for j in range(8):bar(pt(j*f/8),pt((j+1)*f/8+.0001),.009*(1-.074*j)*f+.00002,'ffe298',1,'root','box')
 base=I
 bar((-1.85,-.434,.692),(-1.85,-.434,.697+.861*grow),.024,'729325',1)
 flower=g(47.02,48.37)*(1-g(48.38,49.45))
 for j in range(24):part('Flower',(-1.85+.081*cos(j*2.4),-.436+.081*sin(j*2.4),.69+.866*grow+.008*j),(.041*flower+.00002,.041*flower+.00002,.104*flower+.0001),'b24c94',1,'cone',R(.44*sin(2*j)))
 size=.0001+g(48.1,51.22)
 m=T(-1.85,-.434,.706+.855*grow+.176*size)@D(size,size,size)
 pineapple(m);leaves(m@T(0,0,.221),t,.65,n=17)
 group='Comedy';base=I
 part('Mud',(1.52,.028,.017),(.935,.713,.062),'592e1a',2)
 for k in range(26):
  for a,x,col in [(.744,-.29,'ffcf34'),(7.73,1.46,'713c18'),(70.49,1.41,'6b442a')]:
   r=max(0,min(1,t-a));h=(.0 if t<a else 1.29 if a<1 else .12)+r*(1.2+k%4)-4.905*r*r
   part('Spray',(x+r*cos(k*2.39)*1.19,-.26+r*sin(k*2.39),h if t>=a else -1),(.011+.022*(a>1),)*3,col,1)
 flip=g(69.79,70.13)-g(70.16,70.9)
 base=T(1.34,-.43,.091)@R(-pi*.48+1.225*flip)
 bar((0,0,0),(0,0,1.41),.026,'9e6035',8,'shaft')
 box((0,0,.044),(.148,.031,.169),steel,3);box((0,0,1.42),(.127,.032,.028),boot,2)
 init=False;return parts
scene(0)
keys=[
(0,-.31,1.35,.93,-.23,.135),(.77,-.305,1.292,.781,.15,.072),
(1.21,-.813,2.28,1.67,.17,.234),(1.73,-1.134,1.521,2.17,-.11,.12),
(3.37,.832,1.371,2.127,-.123,-.231),(3.65,.83,1.41,1.94,-.15,-.21),
(4.65,-.837,1.268,2.77,.198,-.22),(5.41,-.89,1.47,1.97,.021,-.26),(6.38,-1.153,1.552,1.67,-.31,.22),
(7.23,.851,1.27,2.71,-.14,-.29),(7.98,1.433,.706,3.45,.06,.06),(8.78,1.77,.574,2.23,.2,.36),
(9.73,-.61,1.219,2.72,-.09,-.26),(10.74,-.712,1.472,1.76,.16,.04),(11.53,-.89,1.41,1.912,.256,-.059),
(13.53,-.434,1.03,5.773,.127,2.854),(15.42,-1.29,1.622,1.93,-.35,.37),(17.63,-1.323,1.673,1.14,.117,.204),
(18.28,-1.32,1.655,1.123,.24,.183),(20.72,-1.311,1.702,1.412,.65,.647),(22.44,-1.28,1.56,1.34,-.148,.21),
(23.73,-1.17,1.34,2.55,-.094,-.175),(25.11,-1.53,1.37,2.718,.069,.133),(27.64,-1.423,1.414,2.08,.35,-.162),(30.92,-1.865,1.52,1.316,.057,.349),
(32.67,-1.85,1.409,1.14,-.36,-.05),(33.45,-1.818,1.31,.853,-.44,-.16),(35.61,-1.839,1.32,.814,.274,-.169),
(36.67,-1.85,1.354,1.05,.096,.213),(38.26,-1.85,.703,1.53,-.27,.218),
(39.53,-1.858,.543,.942,-.03,.025),(41.76,-1.876,.414,1.458,.087,-.087),(43.18,-1.84,.543,1.58,-.137,.14),
(44.76,-1.85,.859,2.11,-.391,.491),(46.81,-1.85,1.099,2.74,.44,1.04),(48.27,-1.848,1.463,1.873,.211,.071),
(49.34,-1.85,1.63,1.543,.07,-.16),(51.61,-1.85,1.785,2.06,-.385,.192),
(52.82,-.85,1.375,2.426,.198,-.217),(54.86,-.873,1.467,1.898,.073,-.121),
(56.42,-1.683,1.498,3.22,-.146,.36),(58.7,-1.876,1.802,1.76,.211,-.16),
(60.91,-.242,.97,6.65,-.092,2.053),(61.91,.8,1.352,2.186,-.3,-.25),
(63.29,.835,1.476,1.698,.12,-.197),(64.51,1.28,.793,2.668,.249,.16),(65.61,1.012,1.357,2.376,-.167,-.192),
(66.81,-.876,1.33,2.285,.119,-.205),(67.09,-.863,1.416,2.06,.124,-.159),
(68.31,1.137,1.144,3.05,.047,.21),(69.54,1.469,.462,2.48,.136,.423),
(70.16,.889,1.173,3.14,-.12,-.23),(70.83,1.51,.841,3.17,-.15,.29),
(71.53,.865,.693,2.439,.091,.203),(73.48,.44,.994,5.796,.034,.093)]
import bisect
def camera(t):
 n=min(len(keys)-2,bisect.bisect_right([a[0] for a in keys],t)-1)
 a,b=keys[n:n+2];f=e(t,a[0],b[0]);x,z,d,angle,h=[v+(w-v)*f for v,w in zip(a[1:],b[1:])]
 arc=(.77 if n in [37,40,42,45] else .045)*sin(pi*f)
 if abs(a[1]-b[1])>1.34:arc=1.23*sin(pi*f)
 z+=.45*move(.78,1.626,t)*(crown(t).z+.133-z)
 shake=sum(.034*exp(-abs(t-t0)*18) for t0 in [.78,7.78,70.15,70.73])
 target=V((x+.004*sin(7*t)+shake*cos(74*t),-.19-.251*e(t,27,31)+.25*e(t,51,54),z+.004*sin(6*t)+shake*sin(83*t)))
 eye=target+V(((d+arc)*sin(angle),-(d+arc)*cos(angle),h+arc))
 return eye,target,(target-eye).length

cam=b.data.cameras.new('32 mm');cameraob=b.data.objects.new('Continuous',cam);s.collection.objects.link(cameraob);s.camera=cameraob;cam.lens=32;cam.dof.use_dof=True;cam.dof.aperture_fstop=2
def view(t):
 eye,target,d=camera(t);m=T(*eye)@(target-eye).to_track_quat('-Z','Y').to_matrix().to_4x4()
 return m,d
import moderngl as gl
ctx=gl.create_standalone_context(backend='egl')
vert="""#version 330
uniform float wind;uniform mat4 VP;uniform sampler2D tr;in vec3 pos,nor,col;in float id,kind;
out vec3 N,P,Q,C;flat out int k;
void main(){int j=int(id);mat4 m=mat4(texelFetch(tr,ivec2(0,j),0),texelFetch(tr,ivec2(1,j),0),texelFetch(tr,ivec2(2,j),0),texelFetch(tr,ivec2(3,j),0));
vec3 q=pos;if(int(kind)==20||int(kind)==7)q.x+=.061*sin(wind*2.+m[3].x*3.+m[3].y)*q.z*q.z;P=(m*vec4(q,1)).xyz;Q=pos;N=transpose(inverse(mat3(m)))*nor;C=col;k=int(kind);gl_Position=VP*vec4(P,1);}
"""
p=ctx.program(vertex_shader=vert,fragment_shader=open('shader').read());shadow=ctx.program(vertex_shader=vert,fragment_shader='''#version 330
in vec3 Q;flat in int k;uniform sampler2D jose,daks;
void main(){if((k==10||k==11)){vec2 uv=vec2(Q.x,-Q.z)*.5+.5;if((k==11?texture(jose,uv):texture(daks,uv)).a<.51)discard;}}''')
def put(pr,n,m):pr[n].write(np.array(m,'f').T.tobytes())
tr=ctx.texture((4,len(meshes)),4,dtype='f4');tr.use(0)
@lru_cache(None)
def geom(me):
 me.calc_loop_triangles();ii=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',ii)
 return np.array([(*v.co,*v.normal) for v in me.vertices]),ii
verts=[];idx=[];count=0
for j,(o,me,col,k) in enumerate(meshes):
 a,ix=geom(me);verts.append(np.column_stack((a,np.tile([*rgb(col),j,k],(len(a),1)))));idx.append(ix+count);count+=len(a)
 if k==4:verts[-1][:,6]=(np.arange(len(a))%30)//6/4
buf=ctx.buffer(np.vstack(verts).astype('f').tobytes());ib=ctx.buffer(np.concatenate(idx).astype('i').tobytes())
main=ctx.vertex_array(p,[(buf,'3f 3f 3f 1f 1f','pos','nor','col','id','kind')],ib);sv=ctx.vertex_array(shadow,[(buf,'3f 24x 1f 1f','pos','id','kind')],ib)
L=D(.21,.25,-.068)@V((-.53,1,.54)).to_track_quat('Z','Y').to_matrix().to_4x4().inverted()@T(-1,0,-1)
put(shadow,'VP',L);put(p,'L',L);p['shad']=1
depth=ctx.depth_texture((1280,1280));depth.compare_func='';sf=ctx.framebuffer(depth_attachment=depth)
w=int(os.getenv('W','1080'));h=w*16//9
clr=ctx.texture((w,h),4);zbuf=ctx.depth_texture((w,h));zbuf.compare_func='';fb=ctx.framebuffer([clr],zbuf);out=ctx.simple_framebuffer((w,h))
post=ctx.program(vertex_shader="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0,1);}
""",fragment_shader=open('post').read())
post['im']=2;post['dep']=3;quad=ctx.vertex_array(post,[])
def render(i):
 t=i/60;m,d=view(t);a=stat+scene(t)
 shadow["wind"]=t;p["wind"]=t;p["clock"]=t
 for pr in (p,shadow):pr["jose"]=5;pr["daks"]=6
 load(sprites[1]).use(5);load(sprites[0]).use(6)
 tr.write(np.array(a,'f').transpose(0,2,1).copy().tobytes());tr.use(0);ctx.enable(gl.DEPTH_TEST);sf.use();sf.clear();sv.render()
 fb.use();fb.clear(.15,.64,.97);depth.use(1);p['eye']=tuple(m.translation);put(p,'VP',M(((3.16049,0,0,0),(0,1.777778,0,0),(0,0,-1.0002,-.020002),(0,0,-1,0)))@m.inverted());main.render()
 clr.build_mipmaps(0,5);clr.use(2);zbuf.use(3);ctx.disable(gl.DEPTH_TEST);out.use();post['focus']=d;post['blur']=0;quad.render(vertices=3);return out.read()
from PIL import Image
if sys.argv[1:]:
 for a in sys.argv[1:]:Image.frombytes('RGB',(w,h),render(int(a))).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save('/tmp/v'+a+'.jpg',quality=96)
elif not os.getenv('BAKE'):
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-framerate','60','-i','-','-vf','vflip','-c:v','libx264','-threads','3','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','/dev/shm/pinyaraw.mp4'],stdin=-1)
 for i in range(4409):
  dat=render(i);proc.stdin.write(dat)
  if i in [0,87,172,235,302,353,366,391,457,595,850]:Image.frombytes('RGB',(w,h),dat).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(f'Frame{i}.jpg',quality=97)
  if i%30==0:print(i,flush=True)
 proc.stdin.close();assert proc.wait()==0
