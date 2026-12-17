# Run by layout.py, with the original episode's scenery helpers
start('Wharf')
box(0,7,-.86,75,68,.09,'197584:water')
for x in [-3.21,3.14]:
 cable([(x,2.25,0),(x,2.25,5.7)],.082,'715236:timber')
for i in range(39):
 y=-5+i*.236
 for x,w in [(-3,5.96),(2.76,5.53)]:
  box(x+U(-.016,.016),y,-.078+U(-.006,.003),w,U(.218,.233),.145,'98735b:deck',.007)
 for x in [-1.96,1.96]:
  if i%3==0:ball(x,y,-.004,.021,.021,.009,'432727',7)
for i in [-1,1]:
 for x in [-4,-2.6,-1.3,.1,1.5,2.9,4.3]:
  z=U(.61,.94)
  pipe((x,3.78,-1),(x,3.78,z),.092,pick(wood),n=14)
  for h in range(5):pipe((x,3.78,z-.183+h*.036),(x,3.78,z-.15+h*.036),.102,'ceb283:timber',n=14)
 break
cable([(x*.16-4,3.78,.55-.2*abs(sin(x*.16*pi/1.4))) for x in range(53)],.026,'c89f65:wood')
# House on pilings, capiz grids, weatherboarding, bamboo eaves
def house(x,y):
 for j in range(15):
  box(x,y,.16+j*.236,3.95,.2,.229,pick(['906342:wood','925a32:wood','805439:wood','ae7347:wood']),.008)
 for dx in [-1.94,0,1.94]:box(x+dx,y-.17,1.72,.17,.15,3.61,'573426:timber',.012)
 for dx in [-.96,.96]:
  box(x+dx,y-.126,2,1.48,.11,1.68,'271c1a')
  for r in range(6):
   for k in range(5):box(x+dx-.54+.27*k,y-.19,1.4+.238*r,.248,.03,.212,pick(['c29a64','a58650','856543','574736','f5bb64:lamp1']))
  for z in [1.21,2.79]:box(x+dx,y-.226,z,1.61,.24,.093,'6f381e:wood',.013)
 for j in range(64):
  xx=x-2.18+j*.069
  pipe((xx,y+.38,4.09),(xx,y-1.01,U(3.15,3.27)),.082,pick(['a7502f','b35931','723727','9b3925']),n=8)
 box(x,y-.93,3.18,4.29,.13,.154,'562718:wood')
 for j in [-1,1]:
  a=x+j*1.89
  pipe((a,y-.91,0),(a,y-.91,3.2),.077,pick(wood))
  pipe((a,y-.91,2.48),(a-j*.54,y-.91,3.2),.05,pick(wood))
house(-3.61,3.19)

crate(-2.15,1.56,.32,1.34);crate(-2.24,1.54,.965,1)
crate(2.36,1.6,.32,1.04)
# Cotton pennants, subtly bowed in the sea breeze
def line(x):return 4.48+.055*x*x
cable([(x*.25,2.25,line(x*.25)) for x in range(-20,21)],.014,'453627')
for j in range(-9,10):
 x=.5*j;z=line(x)
 poly([(x-.21,2.25,line(x-.21)),(x+.21,2.25,line(x+.21)),(x+.04,2.21,z-.12),(x+.14,2.13,z-U(.43,.68))],[(0,2,1),(0,3,2),(2,3,1)],['d84924:cloth','f1ca6b:cloth','237482:cloth','f5e7bf:cloth'][j%4])
# Handwoven creels and ice blue mackerel
for x,y,w in [(-1.91,.48,.45),(1.87,.76,.39),(2.41,.19,.31),(-2.41,-.25,.36)]:
 for j in range(13):
  z=j*w*.087;r=w*(.83+.23*sin(j*.19))
  pipe((x,y,z),(x,y,z+.08*w),r,pick(['ae6725:wood','ca914a:wood','80502c:wood']),n=24)
 for j in range(21):
  a=j*tau/21
  pipe((x+w*.84*cos(a),y+w*.84*sin(a),0),(x+w*1.05*cos(a),y+w*1.05*sin(a),w*1.1),.013,'e6b86c')
 for j in range(4):
  z=1.11*w+U(-.03,.05);dy=y+(j-1.5)*.14
  ball(x,dy,z,.29,.074,.085,'73a7ad:metal',14)
  ball(x-.18,dy-.045,z+.047,.017,.017,.017,'180e13',9)
  poly([(x+.2,dy,z),(x+.35,dy,z+.092),(x+.31,dy,z),(x+.35,dy,z-.095)],[(0,1,2),(0,2,3)],'254857')
finish('Wharf')
exec((here/'banca.py').read_text())
