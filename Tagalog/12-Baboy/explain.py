import os
os.environ['NATIVE']='1'
exec(open('revise.py').read())
from pathlib import Path
f=open('explain.ass','w')
f.write(''.join(l for l in open('base.ass') if not any(k in l for k in ['IMPEKSIYON','PANGANIB NG','SIKSIKAN'])))
def fmt(i):
 v=round(i*100/60)
 return '0:%02d:%02d.%02d'%(v//6000,v//100%60,v%100)
def track(t,j):
 m,_=view(t);arr=scene(t)
 z=next(l for l,(o,me,c,k) in enumerate(meshes[static:]) if o.name.startswith('Biik '+str(j)+' • Belly'))
 x,y,h=m.inverted()@arr[z+31].translation
 return round(540-1706.66*x/h),round(960+1706.66*y/h)
def draw(layer,x,y,shape,color,border=0,alpha=0):
 print(r'Dialogue: %d,%s,%s,Info,,0,0,0,,{\an7\pos(%d,%d)\bord%d\shad0\alpha&H%02X&\c&H%s&\p1}%s{\p0}'%(layer,fmt(i),fmt(i+st),x,y,border,alpha,color,shape),file=f)
def pill(x,y,w,h,r,c,layer,bd=0,alpha=0):
 w,h,r=int(w),int(h),int(r)
 pts=[r,0,w-r,0,w,0,w,0,w,r,w,h-r,w,h,w,h,w-r,h,r,h,0,h,0,h,0,h-r,0,r,0,0,0,0,r,0]
 draw(layer,x-w/2,y-h/2,'m %d %d l %d %d b %d %d %d %d %d %d l %d %d b %d %d %d %d %d %d l %d %d b %d %d %d %d %d %d l %d %d b %d %d %d %d %d %d'%tuple(pts),c,bd,alpha)
def title(a,b,y,txt,size=55,color='FFFFFF'):
 print(r'Dialogue: 9,%s,%s,Info,,0,0,0,,{\pos(540,%d)\fad(90,110)\fs%d\c&H%s&}%s'%(fmt(round(a*60)),fmt(round(b*60)),y,size,color,txt),file=f)
for start,end,j in [(0,.62,0),(17.4,19.95,0),(41.12,42.36,2),(52.97,55.66,0),(63,64.62,2)]:
 for i in range(round(start*60),round(end*60),2):
  st=2;t=i/60;x,y=track(t,j)
  if not (90<x<990 and 440<y<1460):continue
  draw(2,x-19,y-160-13*sin(16*t),'m 0 0 l 38 0 38 56 66 56 19 109 -28 56 0 56','36E8FF',5)
  if j==2 and start<42:pill(x,y,52,52,26,'372CF2',1,2,82)
title(41.24,42.41,250,'SUGAT SA BUNTOT',66,'5BE8FF')
title(42.33,44.48,526,'Puwedeng makapasok ang',52)
title(42.33,44.48,597,'BAKTERYA',79,'7BF3BC')
title(44.48,47.47,511,'Posibleng mauwi sa',52)
title(44.48,47.47,581,'IMPEKSIYON',79,'71DCFF')
title(42.42,47.5,1240,'Pinalaking larawan ng balat',39)
for i in range(2520,2856,2):
 st=2;t=i/60
 k=e(t,42,42.38)-e(t,47.14,47.6)
 if k<=.02:continue
 x,y=track(t,2);cx=540*k+(1-k)*x;cy=905*k+(1-k)*y
 def card(dx,dy,w,h,r,c,L=3,bd=0):pill(cx+dx*k,cy+dy*k,w*k,h*k,r*k,c,L,bd)
 card(0,0,940,902,64,'332311',1,6)
 if k<.96:continue
 card(0,183,845,228,30,'779AFC')
 card(0,261,840,53,24,'5974DB')
 for d in [-1,1]:
  card(d*233,59,382,54,16,'5975ED',4)
  card(d*233,21,382,41,14,'9BC3FF',4)
 for d in range(12):
  card(-375+d*68,184+sin(d*5)*27,56,35,17,'91B3FF',4)
 for l in range(9):
  v=e(t,42.35+l*.205,44.18+l*.205)
  xx=(l-4)*83*(1-v)+v*(l-4)*45*e(t,44.1,45.83)+10*sin(t*4+l)
  yy=-151+30*sin(7*l)+v*(274-20*sin(l))
  if 0<yy<95:xx*=.1
  card(xx,yy,49,27,13,'74E5A4',6,3)
  card(xx+7,yy,9,9,4,'287B38',7)
 if t>44.59:
  for d in [-1,1]:
   for l in range(4):
    card(d*(61+61*l),105+17*cos(l+6*t),26+7*sin(t*7),26,13,'353AEB',5)
title(37.8,39.65,250,'KAGAT',60,'50E9FF')
for i in range(2316,2340,1):
 st=1;t=i/60
 for d in [0,1,2]:
  x=455+90*d;y=685-27*sin(d*1.51)
  draw(1,x,y-90*e(t,38.6,39),'m 0 0 l 29 0 12 106 0 0','49F4FF',4)
for i in range(4108,4210,2):
 st=2;t=i/60
 for d in range(3):
  x=60+int((t*548+d*129)%660)
  draw(1,x,680+d*95,'m 0 16 b 60 60 120 -20 190 17 l 190 3 225 31 183 44 186 27 b 125 1 68 77 0 16','FFFFB9',3,25)
f.close()
f=open('explain.ass','a')
title(17.47,20.91,220,'MAS MAIKLI = MAS MABUTI?',49)
title(21.18,23.83,224,'MAS MABILIS TUMABA?',56)
title(31.03,33.54,194,'KULANG SA ESPASYO',52)
title(33.66,35.42,202,'WALANG MAPAGLARUAN',49)
title(35.63,37.46,208,'KULANG SA PAGKAIN',55)
for i in range(1862,2002,2):
 st=2;t=i/60
 # Compression arrows point toward the pen.
 for d in (-1,1):
  h=94+e(t,31.05,31.6)*126+19*sin(t*9)
  draw(2,540+d*(470-h),799,'m 0 0 l %d 0 %d -22 %d 20 %d 62 %d 40 0 40'%(-d*87,-d*87,-d*152,-d*87,-d*87),'36DDFF',4)
for i in range(2140,2244,2):
 st=2;t=i/60
 pill(540,417,420,94,33,'332311',2,4)
 for j in range(5):
  pill(385+j*78,417,64,60,12,'52D3FB' if j<5-int(4*e(t,35.73,36.83)) and t<36.9 else '51413C',3)
for i in range(3398,3580,2):
 st=2;t=i/60
 if t<57.54:continue
 for j in range(3):
  x=408+j*134
  draw(3,x,309+18*sin(t*12+j),'m 0 0 l 53 0 9 50 51 50 -30 130 -3 69 -38 69','3FD4FF',4)
title(57.5,59.65,186,'MASAKIT SA BIIK',52)
f.close()
