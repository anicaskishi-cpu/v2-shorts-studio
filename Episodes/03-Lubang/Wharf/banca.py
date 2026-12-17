start('Banca')
# The waterline is local Z = 0. Build both sides from matching station curves.
def station(t,v,j=1,inner=0):
 flare=(1-abs(t)**2.08)**.83
 beam=(.041+.634*flare)*(.18+.82*v**.49)
 return (t*(3.22+.42*v+.10*v*t),j*max(.001,beam-inner),-.37+.93*v+(.38+.115*t)*t**4+.065*t*t)
planks=['482b21:wood','583629:wood','75392a:wood','873928:wood','a9442b:wood','e3c699:wood','e3c99b:wood','145467:wood','1e5d69:wood','e8c279:wood']
for j in [-1,1]:
 for k,c in enumerate(planks):
  a=k/10;d=(k+1)/10-.002
  for side in (0,.036):
   pts=[station(i/28,h,j,side) for i in range(-28,29) for h in (a,d)]
   poly(pts,[(i,i+1,i+3,i+2) for i in range(0,112,2)],(c if not side else '89512d:wood'),smooth=True)
 for h,r,c in [(1,.044,'452b1c:wood'),(.93,.014,'ffdc92'),(.70,.013,'ad7232:wood'),(.49,.017,'442c20:wood')]:
  cable([station(i/26,h,j) for i in range(-26,27)],r,c)
 for k in range(-10,11):
  t=k/11
  cable([station(t,h/9,j,.062) for h in range(1,10)],.028,'684022:wood')
  for v in [.55,.85]:ball(*station(t,v,j),.012,.014,.014,'413a31:metal',6)
 for n in range(4):
  box(0,(n+.5)*j*.109,.046,3.81-.24*n,.104,.039,pick(wood),.006)
 for k in (-1,1):
  pipe((k*1.44,0,.619),(k*1.46,j*1.14,.59),.062,'b47e40:wood')
  pipe((k*1.46,j*1.14,.59),(k*1.51,j*1.76,.078),.052,'ac773c:wood')
  for x in range(5):
   for a,y,z in [(0,.64,.63),(0,1.13,.583),(0,1.77,.077)]:
    r=.074 if y<1.5 else .096
    cable([(k*(1.45 if y<1.5 else 1.5)+r*cos(m*tau/12),j*(y+.012*x-.028),z+r*sin(m*tau/12)) for m in range(13)],.008,'423124:timber')
  pipe((3.06*k,j*1.76,.015),(3.4*k,j*1.76,.142),.076,'cc9857:wood',.044)
 pipe((-3.08,j*1.76,.012),(3.08,j*1.76,.012),.081,'d5ae6d:wood',n=18)
 for i in range(-7,8):pipe((i*.41,j*1.76,.012),(i*.41+.023,j*1.76,.012),.084,'765136:wood')
 for t in [-1,1]:
  a=station(t,.22);b1=station(t,1);pipe(a,(b1[0]+t*.069,0,b1[2]+.146),.061,'612e1c:wood',.035)
for t in [-.66,-.33,0,.33,.66]:
 box(t*3.51,0,.489, .242,abs(station(t,.9)[1])*2-.051,.049,'a57343:wood',.01)
for j in (-1,1):
 for k in range(8):
  t=j*(.72+k*.035)
  box(t*3.618,0,station(t,1)[2]-.03,.132,abs(station(t,1)[1])*2,.056,'a96833:wood',.005)
for k in range(8):
 cable([(2.71+(.19-.011*k)*cos(i*tau/24),(.161-.008*k)*sin(i*tau/24),.735+.008*k+.013*sin(i*tau/8)) for i in range(25)],.013,'c59b62:timber')
for j in [-1,1]:
 pipe((-2.46,.17*j,.588),(1.43,.38*j,.758),.025,'603c23:wood')
 box(-2.33,.17*j,.602,.66,.146,.035,'a44d24:wood',.012,-.03*j)
for i in range(4):
 box(.53,0,.081+.078*i,.46,.62,.073,'88512b:wood',.009)
for x in [.31,.75]:box(x,0,.23,.064,.64,.37,'553728:wood',.005)
for j in [-1,1]:
 for i in range(4):
  a=2.13+i*.109
  ball(-a,j*.13,.331,.085,.086,.087,['b54326','dca445','a66629','b99260'][i],12)
finish('Banca')
