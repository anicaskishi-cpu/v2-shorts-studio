import time,subprocess,json,bisect
n=0
opening=[(0,-.387,1.205,1.92,-.22),(1.23,-.152,1.112,.968,-.31),(2.70,-.32,1.071,2.07,-.23),(4.03,.135,.158,1.03,-.31),(4.93,0,1.26,4.77,.05),(5.82,0,3.64,2.42,.6)]
shots=opening+cuts[0:-1]+[(92,)]
cam=b.data.objects.new('Taizn • 45 mm',b.data.cameras.new('Niyog 45'))
s.collection.objects.link(cam);s.camera=cam
s.frame_start=1;s.frame_end=2760;s.render.fps=30;s.render.resolution_x=1080;s.render.resolution_y=1920;s.render.resolution_percentage=100
cam.data.lens=45;cam.data.sensor_fit='AUTO';cam.data.clip_start=.005;cam.data.dof.use_dof=True
s.timeline_markers.clear()
ends=set();markers=[]
def pose(a,x,z,d,y,q,j):
 u=sin(q*pi/2)
 ang=(-1)**j*(.31-.46*q);rise=.21-.15*q
 mult=1.25-.23*sin(q*pi*.7)-.049*q
 if j%4==1:mult=.98+.17*q
 if z>3:rise=-.57;ang=-.61+.59*q
 if a==0:ang=.32-.23*q;rise=.04;mult=1.12-.249*u+.039*max(0,(q-.8)*5)
 if a==1.23:x+=.032;ang=.08-.24*q;rise=.13;z-=.12*q;mult=1.1-.14*q
 if a==2.70:z-=.265*u;x+=.202*u;rise=.11+.24*q;ang=-.39+.52*q
 if a==4.03:z=.35-.26*u;rise=.35-.21*q;mult=1.22-.47*u
 if a==4.93:z=1.04+.91*u;rise=.21+.47*q;mult=1.06+.48*u
 if a==6.69:mult=1.38-.42*sin(min(1,q*2.7)*pi/2)+.045*q;ang=-.26+.27*q;rise=.035
 if a in [23.71,45.76,51.65]:rise=1.01-.92*u;ang=-.54+.84*u;mult=1.39-.55*u
 if a==57.84:rise=1.53-.99*q
 if a==89.85:z+=1.37*q;rise=.08+.7*q;mult=1+1.1*q
 if 30.95<=a<42.39 or 59.69<=a<61.55 or 72.48<=a<76.82:rise=.025;ang=-.17+.33*q
 if a in (49.96,61.55):ang=-.54+.38*q;rise=-.52;mult=1.17-.22*u;d=2.14;z=3.64
 if a==64.28:ang=-.2+.43*q;rise=.02;mult=1.27-.31*u
 d*=mult*1.21
 aim=V((x,y,z));eye=aim+V((d*sin(ang),-d*cos(ang),rise*d))
 return eye,(aim-eye).to_track_quat('-Z','Y').to_euler(),(aim-eye).length
for j,(a,x,z,d,*y) in enumerate(shots[:-1]):
 f0=ceil(a*30-1e-6)+1;f1=ceil(shots[j+1][0]*30-1e-6);ends.add(f1)
 title=next((l.strip().split(' ',1)[1] for l in reversed(open('lines.txt').readlines()) if float(l.split()[0])<=a+.14),'Asin')
 markers.append([f0,f1,title]);s.timeline_markers.new('%02d '%(j+1)+title,frame=f0)
 for q in [0,.17,.36,.61,.82,1]:
  f=round(f0+(f1-f0)*q);loc,rot,focus=pose(a,x,z,d,y[0] if y else 0,q,j)
  cam.location=loc;cam.rotation_euler=rot;cam.data.dof.focus_distance=focus;cam.data.dof.aperture_fstop=5.6+2.4*q
  for k in ['location','rotation_euler']:cam.keyframe_insert(k,frame=f)
  for k in ['focus_distance','aperture_fstop']:cam.data.dof.keyframe_insert(k,frame=f)
def curves(o):
 act=o.animation_data.action
 return list(act.layers[0].strips[0].channelbags[0].fcurves)
fc=curves(cam)+curves(cam.data)
for curve in fc:
 for k in curve.keyframe_points:
  k.interpolation='CONSTANT' if int(k.co.x) in ends else 'BEZIER'
  k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
 curve.update()
def shoot():
 global angle
 v=[r.evaluate(frame+1) for r in fc]
 from mathutils import Euler
 eye=V(v[:3]);angle=v[5]
 view=Euler(v[3:6]).to_matrix().transposed().to_4x4()@T(*(-eye))
 C=Matrix(((2.5*h/w,0,0,0),(0,2.5,0,0),(0,0,-1.0001,-.010001),(0,0,-1,0)))
 put('C',C@view);p['eye']=tuple(eye);ctx.clear(.16,.61,.86);stage()
def sachet(a,tear=1):
 drift=E(t,.14,.57)-E(t,.66,1.06)
 m=T(-.163-.037*drift,-.31,.986-.179*a+.021*drift)@R(1.74*a-.14*drift)
 draw(packet,m@D(.322,.26,.421))
 strip=m@T(-.01-.075*tear,-.029,.217+.078*tear)@R(.29*tear)
 if t<1.08:ell(strip,0,0,0,.162,.01,.013,(.035,.37,.7))
 elif t<1.73:ell(I,-.248-.28*(t-1.08),-.364,1.28-4.9*(t-1.08)**2,.16,.011,.013,(.035,.37,.7),rot=R(.29+9*(t-1.08)))
 return tuple(m@V((-.117,-.066,-.055))),tuple(strip@V((-.103,-.029,0)))
def render(i):
 global frame,t,n,underground
 frame=i;t=i/30;n=.07*E(t,84,92);p['night']=n;p['ripe']=0.;underground=False
 e=lambda a,b:E(t,a,b)
 if t>=6.69:episode(t,e);return
 shoot();palmAt()
 a=e(2.65,3.26)-e(5.33,5.84);l,r=sachet(a,e(.34,.81))
 reach=e(1.08,1.67);r=tuple(V(r).lerp(V((-.79,-.258,.62)),reach))
 pair('Focus' if t<4.95 else 'Smile','Startled','rest','stop',l,r,.56+.93*(1-e(3.85,6.45)),1-e(5.5,6.45),.43+.24*e(4.8,6.2))
 put('M',I);pour(3.23,5.26)
