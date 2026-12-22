from math import *
from pathlib import Path
f=open('demo.ass','w')
def fmt(i):
 v=round(i*100/60)
 return '0:%02d:%02d.%02d'%(v//6000,v//100%60,v%100)
def draw(layer,x,y,shape,color,border=0,alpha=0):
 print(r'Dialogue: %d,%s,%s,Info,,0,0,0,,{\an7\pos(%d,%d)\bord%d\shad0\alpha&H%02X&\c&H%s&\p1}%s{\p0}'%(layer,fmt(i),fmt(i+st),x,y,border,alpha,color,shape),file=f)
def pill(x,y,w,h,r,c,layer,bd=0,alpha=0):
 w,h,r=int(w),int(h),int(r)
 pts=[r,0,w-r,0,w,0,w,0,w,r,w,h-r,w,h,w,h,w-r,h,r,h,0,h,0,h,0,h-r,0,r,0,0,0,0,r,0]
 draw(layer,x-w/2,y-h/2,'m %d %d l %d %d b %d %d %d %d %d %d l %d %d b %d %d %d %d %d %d l %d %d b %d %d %d %d %d %d l %d %d b %d %d %d %d %d %d'%tuple(pts),c,bd,alpha)
def title(a,b,y,txt,size=55,color='FFFFFF'):
 print(r'Dialogue: 9,%s,%s,Info,,0,0,0,,{\pos(540,%d)\fad(90,110)\fs%d\c&H%s&}%s'%(fmt(round(a*60)),fmt(round(b*60)),y,size,color,txt),file=f)
f.write(Path('base.ass').read_text())
def e(t,a,b):
 v=min(1,max(0,(t-a)/(b-a)))
 return v*v*(3-2*v)
Y='49DEFF'
title(19.81,24.52,201,'BAKIT PINATUTUYO',66)
title(19.81,24.52,277,'ANG PALAYAN?',81,Y)
title(28.76,30.72,220,'MALAPIT NANG ANIHIN',58,Y)
title(31.16,34.41,226,'Mas kaunting tubig',59)
title(32,34.41,292,'ang kailangan',59,Y)
title(37.47,41.06,231,'7–10 ARAW',105,Y)
title(37.47,41.06,347,'bago anihin',58)
title(37.47,41.06,1234,'Depende sa lupa at panahon',44)
title(41.69,46.56,497,'Kapag naalis ang tubig',52)
title(42.01,43.94,1169,'Nababawasan ang tubig sa lupa',43,'FFEB90')
title(43.94,46.56,1169,'Mas matatag ang ibabaw',48,Y)
title(47.23,49.48,200,'MAS MADALING LAKARAN',52,Y)
title(51.74,54.97,225,'Mas kaunting panganib',50)
title(51.74,54.97,286,'na mabaon sa putik',54,Y)
title(55.89,58.91,220,'PERO KUNG SOBRANG AGA?',54,Y)
title(59.13,64.65,453,'PAGPUNO NG BUTIL',62,Y)
title(59.17,64.65,563,'Sapat ang tubig      Kulang ang tubig',41)
title(62.52,64.65,1180,'Posibleng bumaba ang ani',51,Y)
title(65.12,67.43,224,'TAMANG TIYEMPO',62,Y)
title(67.81,70.29,247,'ARAW NG ANIHAN',73,Y)
for i in range(2500,2795,3):
 st=3;t=i/60;d=e(t,42.09,45.35)
 pill(540,882,918,876,40,'211B0C',1,6,13)
 pill(540,992,842,295,18,'203954',2)
 pill(540,910,842,145,13,'395782',3)
 pill(540,847,842,31,8,'4977AB',4)
 h=121*(1-d)
 if h>1:pill(540,836-h/2,842,h,3,'E3AD40',4)
 for j in range(6):
  x=182+144*j
  draw(5,x,828,'m 0 0 b -9 -80 -25 -116 -63 -144 b -17 -126 -4 -83 0 -71 l 3 -209 12 -82 b 20 -133 41 -165 64 -171 b 21 -112 13 -91 7 0','64CA99')
  draw(6,x,828,'m 0 0 l -18 54 -39 117 -20 74 -15 89 -3 33 2 123 7 67 36 138 11 58 6 0','AFE2FF')
  for l in range(7):
   v=(t*.27+j*.15+l*.12)%1
   if d<v:pill(x+34*sin(l*5),877+l*36,13,12,6,'FFD364',5)
 if d<.91:
  for l in range(3):
   draw(7,742+int((t*230+56*l)%161),802,'m 0 0 l 31 0 31 -14 60 10 31 34 31 20 0 20','FFFFFF')
for i in range(3542,3885,3):
 st=3;t=i/60;d=e(t,59.41,62.63)
 pill(540,855,954,913,42,'221D0C',1,5,9)
 for j in [-1,1]:
  x=540+214*j
  draw(2,x,650,'m 0 0 b 174 112 146 319 0 452 b -151 344 -175 114 0 0','35A7DB',4)
  draw(3,x,669,'m 0 0 b 134 116 117 307 0 413 b -127 307 -135 116 0 0','395578')
  h=(.12+.88*d)*(1 if j<0 else .4);w=72*h**.49
  draw(4,x,1054,'m 0 0 b %d %d %d %d 0 %d b %d %d %d %d 0 0'%(w,-56*h,1.51*w,-245*h,-340*h,-1.51*w,-245*h,-w,-56*h),'C6F3FF')
title(1.69,4.67,229,'ILANG ARAW BAGO ANIHIN',52,Y)
for i in range(66,103):
 st=1;t=i/60
 for j in range(9):
  x=135*j
  y=2100-2450*e(i,66+abs(4-j),78)+2500*e(i,86,98+abs(4-j))
  if y<2090:
   pill(x,y+1360,410,2850,197,'244063',7)
   pill(x,y+1270,320,2580,155,'2D537E',8)
   pill(x-43,y+61,66,37,17,'6395C1',8)
f.close()
