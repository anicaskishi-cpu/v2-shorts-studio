import os
os.environ['NATIVE']='1'
exec(open('studio.py').read())
from pathlib import Path
def fmt(i):
 v=round(i*100/60)
 return '0:%02d:%02d.%02d'%(v//6000,v//100%60,v%100)
f=open('labels.ass','w')
f.write(Path('base.ass').read_text())
def mark(i,j):
 t=i/60;m,d=view(t);arr=scene(t)
 z=next(l for l,(o,me,c,k) in enumerate(meshes[static:]) if o.name.startswith('Biik '+str(j)+' • Belly'))
 pos=arr[z+2+16+13].translation
 x,y,h=m.inverted()@pos
 return round(540-1706.66*x/h),round(960+1706.66*y/h)
for start,end,j in [(0,.47,0),(16.9,19.95,0),(39.1,43.07,2),(52.97,55.66,0),(62.95,64.62,2)]:
 for i in range(round(start*60),round(end*60),3):
  x,y=mark(i,j);x2,y2=mark(i+3,j)
  if i%30==0:print(i,x,y)
  if not (90<x<990 and 440<y<1460):continue
  y-=47+int(10*sin(i*.18));y2-=47+int(10*sin((i+3)*.18))
  print(r'Dialogue: 2,'+fmt(i)+','+fmt(i+3)+r',Info,,0,0,0,,{\an7\move(%d,%d,%d,%d)\bord6\shad1\c&H36E8FF&\p1}m 0 0 l 32 0 32 55 57 55 16 108 -25 55 0 55{\p0}'%(x-16,y-108,x2-16,y2-108),file=f)
f.close()
