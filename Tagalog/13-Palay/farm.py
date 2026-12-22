def plant(typ):
 vs=[];fs=[]
 def band(a,pts):
  k=len(vs)
  for j,(x,y,z,w) in enumerate(pts):
   for d in [-1,1]:vs.append((x*cos(a)-(y+d*w)*sin(a),x*sin(a)+(y+d*w)*cos(a),z))
   if j:fs.append((k+j*2-2,k+j*2,k+j*2+1,k+j*2-1))
 if typ=='palm':
  for l in range(13):
   a=l*2.4
   for j in range(13):
    f=(j+1)/14;z=1.9*f-2.8*f*f+.47*f*(l%4)
    for d in [-1,1]:band(a,[(2.35*f,0,z,.025),(2.35*f+.22,d*.29,z-.08,.105),(2.35*f+.39,d*.52,z-.35,.002)])
   band(a,[(2.35*f,0,1.9*f-2.8*f*f+.47*f*(l%4),.035) for f in [i/12 for i in range(13)]])
 else:
  for i in range(10 if typ=='riceL' else 5):
   a=i*2.4;h=.78+.05*(i%5)
   if typ=='riceL':
    band(a,[(.035,0,0,.022),(.072,0,.42,.024),(.18,0,h*.81,.018),(.33,0,h*.7,.001)])
   else:
    band(a,[(.046,0,.05,.009),(.075,0,h*.84,.008),(.144,0,h,.01),(.21,0,h-.024,.008)])
    for j in range(5):
     x=.117+j*.031;z=h-.009*(j-2)**2
     band(a,[(x-.013,0,z,.007),(x+.017,.016*(j%2),z-.026,.019),(x+.019,0,z-.059,.002)])
 return mesh(typ,vs,fs)
for d in [-1,1]:
 box((d*6.23,6,-.23),(6.03,15,.23),'825031',21)
box((0,4,-.33),(.22,12,.05),'248899',33)
for d in [-1,1]:
 box((.29*d,5,-.078),(.071,11,.24),'b7aa91',21)
 box((d*9,3,.12),(.32,12,.25),'8f9d32',21)
for i in range(27):
 for j in range(21):
  x=(i-13)*.585+u(-.1,.1);y=(j-4)*.56+u(-.1,.1)
  if abs(x)<.48 or (abs(x)<3.42 and y<6.23):continue
  if abs(x)<2.72 and y<7.8:continue
  sc=u(.91,1.17);rot=Z(u(-.23,.23))
  part('Rice leaves',(x,y,.006),(1,1,sc),rng.choice(['93a52e','b9ae30','73982c']),31,'riceL',rot)
  part('Grains',(x,y,.006),(1,1,sc),rng.choice(['edab2b','ffcd4f','ed9423']),32,'riceG',rot)
for d in [-1,1]:
 for i in range(13):
  box((d*(3+i*.7),8.1,.35),(.43,1,.37),'d5a12a',8)
for j in range(4):
 box((0,11+j*1.6,.17*j),(24,.85,.34),'989f29',21)
 for i in range(48):part('Distant paddy',(i-24,10.3+j*1.6,.2+j*.17),(1.25,1,1.45),'dcaa38',20,'patch')
for i in range(59):
 x=u(-20,20);y=u(13,19)
 part('Grove',(x,y,u(.8,1.42)),(1.5,1.24,u(.77,1.69)),rng.choice(['426f3b','83ab43','2d6b40']),1)
for x,y,h in [(-6,6,4.8),(-7.1,7,5.7),(5.5,7,5),(7.4,7,4.4),(-2.5,11,3.7),(2.7,12,4.1),(9,2,4.6),(-9,3,4.6)]:
 bar((x,y,0),(x+.41,y,h),.099,'856232',8,typ='coat')
 part('Palm',(x+.41,y,h),(1,1,1),'467d2d',20,'palm')
 for k in range(4):part('Coconut',(x+.41+.16*cos(k*2),y+.16*sin(k*2),h-.13),(.121,.129,.17),'b5a423',1)
for x,y in [(-4.2,8.9),(5.4,11.5)]:
 box((x,y,1.38),(1.22,1,.89),'93512e',8)
 for i in range(-11,12):box((x+i*.104,y-1.008,1.43),(.047,.025,.82),'c4864b' if i%2 else 'a66431',8)
 box((x,y-1.06,1.43),(.48,.03,.42),'321e18',1)
 for d in [-1,1]:
  for i in range(26):box((x+d*.72,y-1.4+i*.113,2.55),(.863,.065,.064),'944332' if i%2 else 'c65433',8,R(.48*d))
  for j in [-1,1]:box((x+d*1.09,y+j*.87,.69),(.078,.078,.68),'6f411d',8)
for d in [-1,1]:
 box((d*.28,-.9,.31),(.047,.08,.54),'714225',8)
 for h in [.3,.74]:box((d*.28,-.987,h),(.044,.022,.039),steel,3)
for j in range(60):
 x=u(-.07,.07);y=u(-3,6)
 part('Banks',((.42+x)*(-1 if j%2 else 1),y,.037),(.19,.19,u(.25,.59)),'88982a',20,'patch')
