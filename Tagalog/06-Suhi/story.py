n=0
def render(frame):
 global t,underground
 t=frame/30;e=lambda a,b:E(t,a,b)
 p['night']=0.;p['ripe']=0.
 if t>=6.3:
  explain(t,e)
 else:
  x=.15;cx=-.565;hand=(-.347,-.46,.72)
  lift=e(.41,1.43);up=e(1.43,2.33);swing=e(2.34,2.75)
  hand=(-.34-.074*up+.244*swing,-.49+.37*swing,.726+.32*lift+.24*up-.693*swing)
  rot=.43-.59*lift-1.22*up+1.23*swing
  if t<1.16:camera(-.161,-.423,.636+.34*lift,1.13-.19*e(0,.68),.28-.54*e(0,1.1),.26-.18*lift,56)
  elif t<2.43:camera(-.45,-.14,1.25,1.77-.24*up,.49-.66*up,-.21)
  elif t<3.42:camera(-.036,-.093,.615+.27*(1-swing),1.36-.58*swing,.26-.42*swing,.24)
  elif t<5.03:
   q=e(3.42,4.91);camera(.49+.86*q,0,1.39-.57*q,5.44+.59*q,-.23+.58*q,.07+.27*q,65)
  elif t<6.3:camera(1.24,-.56,1.23,2.51-.51*e(5.03,5.56),-.53+.6*e(5.03,6.3),.05)
  else:camera(.14,0,.67,2.3,.36,.61)
  fall=min(1,max(0,(t-2.8)/1.83))**2
  ang=fall*1.677-.084*max(0,sin((t-4.63)*16))*e(4.63,4.68)*(1-e(4.68,5.1))
  m=T(x,0,.46)@R(ang);draw(stump,T(x,0,0));draw(shaft,m);crown(m,wind=.09*fall)
  if t<2.43:draw(log,T(-.01,-.49,0))
  if t>=3.42:hand=(-.37,-.34,.68);rot=1.16
  draw(bolo,T(*hand)@R(rot))
  if t<.41:hand=(-.34-.143*(1-e(0,.41)),-.49,.726+.157*(1-e(0,.41)))
  if 2.71<t<3.49:
   q=t-2.71
   for i in range(19):
    z=.48+(.92+.65*sin(i*42))*q-4.8*q*q
    if z>0:ell(I,.09+q*sin(i*2.4),-.11-q*(.56+.32*cos(i)),z,.008,.006,.044,(.91,.88,.39),R(q*16+i))
  actor(5,cx,'Focus','hips',hand=hand,lean=.089*swing,y=-.18,look=.78)
  jump=sin(pi*e(4.13,5.21))
  actor(3,1.03+.24*e(4,5),'Panic' if t>3.67 else 'Smile','up' if t>4 else 'rest',y=-.68,look=-.7,elev=.33*jump)
  for a,b in [(cx,-.18),(1.03+.24*e(4,5),-.68)]:shadowAt(a,b,.241)
 image=Image.frombytes('RGB',(w,h),out.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 image.save(os.getenv('DEST','frames')+'/%04d.jpg'%frame,quality=94)
for i in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(3016)):render(i)
