blue=(.02,.46,.94);lime=(.48,.87,.035)
wall=vao(paint(cube,brown,29,D(5,.04,3)))
def ring(r,z,col,k):
 a,b=np.meshgrid(np.linspace(0,2*pi,97),r)
 return paint(surface(np.stack([b*np.cos(a),b*np.sin(a),np.broadcast_to(np.array(z)[:,None],b.shape)],2)),col,k)
v0=np.linspace(0,pi/2,32)
half=vao(np.vstack([ring(.193*np.sin(v0),-.205*np.cos(v0),brown,33),ring([.193,.18,.17],[0,.004,0],straw,33),ring([.17,.165,.134,.127],[0,.004,.004,0],(.99,.954,.85),26),ring(.127*np.cos(v0),-.15*np.sin(v0),(.79,.75,.68),26)]))
def roots(warning):
 draw(wall,T(0,.22,0))
 ell(I,0,0,.08,.29,.16,.22,brown,30)
 for j in range(-6,7):
  def pt(u):return (.016*j+.12*j*u+.04*sin(j+10*u),-.08-.006*j,-.035-u*(1.05-.09*abs(j)))
  for i in range(12):
   a=pt(i/12);b1=pt((i+1)/12)
   col=(.22,.071,.01) if warning else (.74,.398,.134)
   line(a,b1,.032-.002*i,col)
   if i%2:line(b1,(b1[0]+.09*sin(i+j),b1[1],b1[2]-.105),.007,col)
  for k in range(3):
   u=((t*.47+k/3+j*.271)%1);x,y,z=pt(u if warning else 1-u)
   ell(I,x,y-.055,z,.022,.022,.032,amber if warning else lime if t<38.77 else blue)
 if warning:
  for i in range(105):
   draw(crystal,T(.59*sin(i*28),-.23,-.09-.19*((i*.74)%1)+max(0,73.4+i*.008-t)*1.4)@R(i)@D(.017,.017,.017))
u1,v1=np.meshgrid(np.linspace(-1,1,11),np.linspace(.001,.999,25))
leafShape=surface(np.stack([.036*v1**2-.02*abs(u1),.085*u1*np.sin(pi*v1)**.75,.33*v1],2))
leaves=[vao(paint(leafShape,(.06+.034*j,.34-.022*j,.012),3)) for j in range(11)]
def sprout(q):
 line((0,0,0),(0,0,.44-.13*q),.017,green)
 for i in range(7):
  m=T(0,0,.23+.031*i-.13*q)@Z(i*2.4)@R(1.25-.097*i+1.31*q)
  draw(leaves[round(q*10)],m)
 for i in range(70):
  draw(crystal,T((.12+.2*sin(i))*sin(i*11),.22*cos(i*7.7),.014+max(0,1.1-(t-19.94)*1.21+i*.014) if t<24 else .014)@R(i)@D(.009,.009,.009))
cuts=[
(6.69,.52,1.32,1.49,-.1),(8.17,.16,1.12,3.32,-.1),(9.48,.5,1.39,1.24,-.1),(11.04,-.52,1.36,1.54,-.1),(13.44,0,1.06,3.65,0),(15.85,.56,1.37,1.27,-.1),(16.59,.29,1.19,2.65,0),
(18.63,0,.32,1.54,0),(20.1,0,.15,.98,0),(21.66,0,.27,1.33,0),(23.71,0,2,6.24,.6),(25.18,0,3.63,1.97,.6),(27.37,-.16,.99,.95,-.31),(29.35,.03,1.12,3.54,0),
(30.95,0,0,2.23,0),(33.8,0,0,1.79,0),(34.77,0,-.42,2.25,0),(36.74,.09,-.58,1.32,0),(38.77,-.18,-.52,1.13,0),(40.61,0,-.34,1.94,0),
(42.39,0,3.46,3.52,.6),(45.76,0,1.92,5.98,.6),(47.85,0,3.41,2.99,.6),(49.96,0,3.69,1.72,.6),
(51.65,0,1.85,5.54,0),(53.85,-.35,1.12,2.14,-.1),(55.19,0,.69,1.58,-.29),(56.72,.15,.078,.68,-.31),(57.84,0,.83,3.92,0),(59.69,0,-.49,2.39,0),(61.55,0,3.71,1.97,.6),(64.28,0,1,.99,0),
(66.29,-.51,1.37,1.26,-.1),(67.44,0,1.09,3.47,0),(69.48,.56,1.21,1.92,-.1),(70.74,-.52,1.32,1.65,-.1),(72.48,0,-.32,2.26,0),(74.24,.07,-.5,1.36,0),(76.82,0,.31,1.56,0),(79.53,-.54,1.29,1.79,-.1),(81.73,0,1.12,3.55,0),(84.15,.55,1.35,1.51,-.1),(86.63,.25,1.13,2.99,0),(88.07,.54,1.39,1.29,-.1),(89.85,0,1.1,3.51,0),(92.1,)]
def episode(t,e):
 global underground
 j=next(i for i,r in enumerate(cuts) if r[0]>t)
 a,x,z,d,y=cuts[j-1];l=(t-a)/(cuts[j][0]-a);q=e(a,a+.66)
 underground=30.95<=t<42.39 or 59.69<=t<61.55 or 72.48<=t<76.82
 rise=.11+.15*(1-l);ang=(-1)**j*(.29-.37*q-.16*l)
 if z>3:rise=-.22;ang=-.56+.97*l
 if a in (23.71,51.65,45.76):rise=.85-.73*q;d+=3*(1-q)
 if a==57.84:rise=1.15-.88*l
 if a==89.85:z+=1.13*l;d+=3.44*e(a,92);rise=.14+.42*l
 camera(x,y,z,d*(1+.28*(1-q)-.054*l),ang,rise,54)
 if 30.95<=t<34.77:
  ctx.clear(.021,.109,.18)
  s=e(32.43,33.78)
  for i in range(-1,2):
   for k in range(-1,2):
    for m in range(-1,2):
     c1=(i+k+m)%2
     u=Z(t*1.68)@X(.53)@V((.175*i,.175*k,.175*m))
     r=.084 if c1 else .068
     if t>=33.8 and not c1:continue
     ell(I,u.x+s*(.246*(2*c1-1) if t<33.8 else 0),u.y,u.z*(1+.54*s),r,r,r,lime if c1 else blue)
 elif underground:roots(t>72)
 elif 18.63<=t<23.71 or 76.82<=t<79.53:sprout(e(21.74,23.41) if t<24 else e(76.91,78.77))
 elif 64.28<=t<66.29:
  s=e(64.37,65.19)
  for sign in [-1,1]:draw(half,T(0,0,1+sign*.189*s)@X(1.57+sign*(1.57-1.13*s))@Z(3*t))
 else:
  palmAt(healthy=not 45.76<=t<51.65)
  if z>1.8 and a!=51.65 and a!=89.85:return
  if t<11.04:pair('SideEye','Worried','rest','stop',sachet(0,1)[0])
  elif t<18.63:pair('Smile','Startled','point' if t>13 else 'laugh','scratch' if t>15.8 else 'hips')
  elif t<60:
   hand=sachet(e(54.64,55.37)-e(57.94,58.65),1)[0]
   pair('Ready','Focus','rest','hips',hand)
   if t>55:put('M',I);pour(55.28,57.54)
  elif t<79:pair('Focus','Worried','point' if t>67.4 else 'up','scratch')
  elif t<89.85:pair('Smile','Smile','hips' if t<88 else 'laugh','scratch' if t<86.6 else 'stop',look=0 if t<84 else .67)
  else:pair('Smile','Smile','up','up',look=0)
