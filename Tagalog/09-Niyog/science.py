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
