import bisect,json,time,subprocess,re
from mathutils import Euler
n=0
with b.data.libraries.load(os.path.abspath('reference/Episode-Camera.blend'),link=False) as (src,dst):dst.objects=['Episode Camera']
cam=dst.objects[0];s.collection.objects.link(cam);s.camera=cam
s.frame_start=1;s.frame_end=2711;s.render.fps=30;s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100
s.timeline_markers.clear()
ref=json.load(open('reference/camera-keys-v07.json'))
for fr,name in ref['markers']:s.timeline_markers.new(name,frame=fr)
def curves(o):
 act=o.animation_data.action
 return list(next(x for x in act.layers[0].strips[0].channelbags if x.slot_handle==o.animation_data.action_slot.handle).fcurves)
fc=[]
for obj,group in [(cam,'objects'),(cam.data,'optics')]:
 for ch in ref[group]:
  f=next(x for x in curves(obj) if (x.data_path,x.array_index)==(ch['path'],ch['index']))
  assert len(f.keyframe_points)==len(ch['keys'])
  for k,z in zip(f.keyframe_points,ch['keys']):
   assert [*k.co,k.interpolation,k.easing,*k.handle_left,*k.handle_right]==[z['frame'],z['value'],z['interpolation'],z['easing'],*z['left'],*z['right']]
  fc.append(f)
ends=sorted(int(k.co.x) for k in fc[0].keyframe_points if k.interpolation=='CONSTANT')
starts=[1]+[v+1 for v in ends[:-1]]
markers=[(a,d,next(x.split('|')[2] for x in open('reference/shots.md') if str(a)+'–'+str(d) in x)) for a,d in zip(starts,ends)]
def sourcepose(f):
 v=[c.evaluate(f) for c in fc]
 return V(v[:3]),Euler(v[3:6]).to_matrix().to_4x4(),v[6],v[7]
# position on set, distance, heading, tilt and reference point along the shot
K=(.56,-.09,1.32,1.98,-.25,.04)
M=(-.54,-.16,1.29,1.93,.24,.025)
WIDE=(0,0,1.08,4.6,.09,.16)
P=(0,.6,3.65,2.66,-.38,-.51)
R0=(0,-.12,-.48,2.43,0,.05)
S0=(0,0,.26,1.55,-.14,.24)
plans=[
(-.368,-.26,1.19,2.13,.27,.03),(-.159,-.31,1.014,.985,.12,.063),(-.289,-.25,1.022,2.37,.22,.11),(.115,-.31,.46,1.42,.11,.23),
K,M,K,WIDE,K,(.137,-.31,.098,1.01,.31,.14,.94),(*P,.92),(-.16,-.31,.99,1.14,.16,.13,1),
(0,0,0,2.1,0,.16),(0,0,0,2.62,0,.09),(0,0,0,1.8,.16,.18),
(0,.6,2.05,3.93,-.16,-.013),R0,(0,.6,3.74,4.73,-.5,-.51),(0,.6,1.96,6.6,0,.15),
(.01,0,1.13,4.82,.03,.14,1),(-.128,-.31,.797,1.77,.18,.16,1),R0,P,(0,0,1,1.21,0,.04),
M,K,WIDE,S0,R0,S0,M,WIDE,K,K,WIDE]
assert len(starts)==len(plans)
parents=[]
for (first,end,_),plan in zip(markers,plans):
 x,y,z,d,yaw,tilt,*anchor=plan
 orig,rot,fo,ap=sourcepose(first+(end-first)*(anchor or [.5])[0])
 eye=V((x,y,z))+V((d*sin(yaw),-d*cos(yaw),d*tilt))
 basis=(V((x,y,z))-eye).to_track_quat('-Z','Y').to_matrix().to_4x4()@rot.transposed()
 scale=d/fo
 if first==1543:scale=.62
 parents.append((eye-basis@(orig*scale),basis,scale))
def current(i):
 global angle,idx
 idx=bisect.bisect_right(starts,i+1)-1
 off,basis,scale=parents[idx]
 pos,rot,focus,stop=sourcepose(i+1)
 eye=off+basis@(pos*scale);rot=basis@rot;angle=rot.to_euler().z
 return eye,rot,focus*scale,stop
def shoot():
 global vp,focusM,aperture
 eye,rot,focus,stop=current(frame)
 view=rot.transposed()@T(*(-eye))
 C=Matrix(((2.5*h/w,0,0,0),(0,2.5,0,0),(0,0,-1.0001,-.010001),(0,0,-1,0)))
 vp=C@view;focusM=focus;aperture=stop;put('C',vp);p['eye']=tuple(eye);ctx.clear(.16,.61,.86);stage()
def sachet(a,tear=1):
 drift=E(t,.14,.57)-E(t,.66,1.06)
 m=T(-.163-.037*drift,-.31,.986-.179*a+.021*drift)@R(1.74*a-.14*drift)
 draw(packet,m@D(.322,.26,.421))
 strip=m@T(-.01-.075*tear,-.029,.217+.078*tear)@R(.29*tear)
 if t<1.43:ell(strip,0,0,0,.162,.01,.013,(.035,.37,.7))
 elif t<2.11:ell(I,-.248-.28*(t-1.43),-.364,1.28-4.9*(t-1.43)**2,.16,.011,.013,(.035,.37,.7),rot=R(.29+9*(t-1.43)))
 return tuple(m@V((-.117,-.066,-.055))),tuple(strip@V((-.103,-.029,0)))
def render(i):
 global frame,t,n,underground
 frame=i;t=i/30;n=.05*E(t,84,90);p['night']=n;p['ripe']=0.;underground=False
 e=lambda a,b:E(t,a,b)
 shot=starts[bisect.bisect_right(starts,i+1)-1]
 underground=shot in [832,918,1005,1140,1731,2229]
 shoot()
 if shot in (1140,1731,2229):roots(shot==2229);return
 if shot in (2152,2291):sprout(e(76.45,78.65));return
 if shot in (832,918,1005):
  ctx.clear(.018,.096,.146)
  split=e(30.86,33.33)
  for j in range(27):
   x,y,z=j%3-1,j//3%3-1,j//9-1
   plus=(x+y+z)%2
   if shot==1005 and not plus:continue
   u=Z(.96*t)@X(.57)@V((.165*x,.165*y,.165*z))
   r=.084 if plus else .064
   ell(I,u.x+(.235*split*(2*plus-1) if shot!=1005 else 0),u.y,u.z*(1+.52*split),r,r,r,lime if plus else blue)
  return
 if shot==1916:
  q=e(63.86,64.91)
  for sign in [-1,1]:draw(half,T(0,0,1+sign*.204*q)@X(1.57+sign*(1.57-1.21*q))@Z(t*3))
  return
 if shot==1368:
  palmAt(-.86,.63,False,.71);palmAt(.86,.63,True,.76+.19*e(45.63,48.19));return
 palmAt()
 if shot in (706,1073,1255,1827):return
 if shot<=122:
  a=e(2.85,3.4)-e(5.94,6.49);l,r=sachet(a,e(.45,.78))
  r=tuple(V(r).lerp(V((-.79,-.258,.62)),e(1.42,1.88)))
  pair('Focus' if t<5.9 else 'Smile','Startled','rest','stop',l,r,.56+.93*(1-e(4.5,6.45)),1-e(5.5,6.45))
  put('M',I);pour(3.4,5.93)
 elif shot==658:put('M',I);pour(3.4,5.93)
 elif shot in (779,1638):
  hand=sachet(e(55.3,56.14),1)[0];pair('Ready','Focus','rest','hips',hand)
  if t>=56.14:put('M',I);pour(56.14,57.55)
 elif shot==199:pair('SideEye','Worried','rest','stop',sachet(0,1)[0])
 elif shot<=599:pair('Smile','Startled' if t<18.6 else 'Suspicious','point' if t>13 else 'laugh','scratch' if t>15.8 else 'hips')
 elif shot==1543:pair('Smile','Ready','rest','hips',sachet(0,1)[0])
 elif shot<2372:pair('Focus','Worried','hips','scratch',(-.24,-.38,1.22-.4*e(67.42,68.03)+.051*sin(t*6)))
 elif shot<2689:pair('Smile','Smile','point' if t<81 else 'hips' if t<88 else 'laugh','scratch' if t<86.6 else 'stop',look=0 if t<84 else .67)
 else:pair('Smile','Smile','up','up',look=0)
