from PIL import ImageDraw
def drawturn(j,angle,blink,mo,em):
 # Cylindrical placement of drawn details. Each actor has exactly one RGBA silhouette.
 a=abs(angle);K=3
 pic=Image.new("RGBA",(240*K,400*K));pen=ImageDraw.Draw(pic)
 ink='#211c30';hair='#192c46';den='#27546a';cream='#ffeab9';gold='#ffb948';pale='#fff8ee'
 def pts(p):return [(round((120+x)*K),round(y*K)) for x,y in p]
 def line(p,c=ink,w=2):pen.line(pts(p),c,max(1,round(K*w)),joint='curve')
 def poly(p,c,w=2,edge=ink):
  pen.polygon(pts(p),c)
  if w:line(p+[p[0]],edge,w)
 def oval(x,y,w,h,c,b=0,edge=ink):
  pen.ellipse(pts([(x-w,y-h),(x+w,y+h)]),c,edge if b else None,round(b*K))
 def curve(p,c,w=2):
  for _ in range(3):p=[(.75*x+.25*u,.75*y+.25*v) if h==0 else (.25*x+.75*u,.25*y+.75*v) for (x,y),(u,v) in zip(p,p[1:]+p[:1]) for h in range(2)]
  poly(p,c,w)
 # shirts and wraparound details
 r=(30 if j else 32)-6*sin(a)**2
 def band(x):return r*sin(x-a)
 curve([(-r+5,139),(r-5,139),(r,275),(r+3,284),(-r-3,284),(-r,264)],'#e9581c' if j else cream,3)
 if j:
  for phase in (0,pi):
   for d in (-1,1):
    u=phase+d*.83-a
    if cos(u)<=0:continue
    xx=(r-3)*sin(u)
    p=[(xx,147),(xx*.82+sin(phase-a)*5,193)]
    line(p,ink,8);line(p,den,5)
  poly([(-r+2,189),(r-2,189),(r,282),(-r,282)],den)
  for phase in (0,pi):
   if cos(phase-a)<0:continue
   def px(u):return band(u+phase)
   for d in (-1,1):
    if cos(phase-a+.79*d)>.12:oval(px(d*.79),195,2.2,2.2,gold)
   for center in ([0] if not phase else [-.53,.53]):
    if cos(phase+center-a)<.24:continue
    y=202 if not phase else 250
    x=px(center);w=8*cos(phase+center-a)
    poly([(x-w,y),(x+w,y),(x+w,y+13),(x,y+17),(x-w,y+13)],'#32617a',1)
    line([(x-w,y+3),(x,y+6),(x+w,y+3)],'#e1ae6b',.8)
  poly([(-r,232),(r,232),(r,244),(-r,244)],'#6c3922')
  for h in range(12):
   if cos(h*pi/6-a)>.15:oval(band(h*pi/6),238,1,1,gold)
  if cos(a)>.1:
   x=band(0);w=7*cos(a);poly([(x-w,232),(x+w,232),(x+w,244),(x-w,244)],ink,2,gold)
  line([(-r+4,277),(r-4,277)],'#edb270',1)
 else:
  for h in range(12):
   u=(h+.5)*pi/6-a
   if cos(u)<.16:continue
   x=(r-3)*sin(u);w=2.8*cos(u)
   line([(x*.85,160),(x,275)],'#fff7da',1.4)
   for y in range(183,274,16):
    xx=x*(.85+.15*(y-160)/115)
    poly([(xx-w,y),(xx,y-5),(xx+w,y),(xx,y+5)],'#d8a65a',0)
  line([(-r+6,165),(0,168),(r-6,165)],'#b89768',1)
  if cos(a)>.09:
   x=band(0);w=cos(a)
   line([(x*.84,151),(x*.95,228)],ink,6*w);line([(x*.84,151),(x*.95,228)],'#fff9d9',4*w)
   for y in range(173,228,12):oval(x*(.84+.11*(y-151)/77),y,1.5*w,1.6,ink)
   for d in [-1,1]:
    if cos(.55*d-a)>0:poly([(x*.8,151),(band(d*.93)*.85,150),(band(d*.93)*.82,165),(x*.83+d*4*w,170)],cream,1.4)
  line([(-r+3,276),(r-3,276)],'#cda873',1)
 # asymmetrical bean
 curve([(-58,87),(-34,57),(0,44),(52,68),(53,116),(32,143),(-25,159),(-50,127)],pale,3)
 if j:
  # fringe sweeps around into the nape
  edge=52*cos(a)
  p=[(-51,105),(-58,86),(-67,80),(-53,72),(-58,61),(-37,60),(-46,45),(-23,49),(-13,32),(0,41),(19,30),(23,43),(47,37),(44,51),(63,54),(53,67),(58,82),(50,103)]
  # continuous hair boundary from temple to rear
  p=p[:17]
  for i in range(31):
   x=49-i*3.26
   y=69+30*(abs(x)/50)**6+(i%4)*1.8
   cap=100+45*sqrt(max(0,1-(x/51)**2))
   f=e(a+asin(x/51),1.18,1.65)
   p.append((x,y*(1-f)+f*(cap-3*(i%3))))
  poly(p,hair)
  for x in [-39,-20,1,22]:line([(x,64),(x+11,59),(x+16,54)],'#496080',1.3)
 else:
  for h in [-1,1]:
   u=h*1.29-a
   if cos(u)<-.31:continue
   x=47*sin(u);w=8+8*max(0,cos(u))
   oval(x,86,w,21,'#e1d4b8',2)
   line([(x-w*.5,85),(x,76),(x+w*.5,75)],'#958374',1)
  if a>1.8:
   w=46*e(a,1.8,3.14)
   line([(x,106+7*cos(x/32)) for x in range(-int(w),int(w)+1)],'#ddceb5',6)
 def face(u):return 50*sin(u-a)
 if a<1.58 and not j:
  for y in [64,69]:line([(face(u),y+2*cos(5*u)) for u in [-.26,0,.26]],'#c89378',.9)
 for d in [-1,1]:
  u=.29*d-a
  if abs(u)>1.5:continue
  x=50*sin(u);w=min(1,cos(u)*3)
  if blink:line([(x-5*w,102),(x,99),(x+5*w,102)],ink,2.3)
  elif em==2:oval(x,99,10*w,10,"white",1.3);oval(x,99,3*w,4,ink)
  else:oval(x,100,4.7*w,5.5,ink)
  line([(x-9*w,91-7*(em==2)+d*(2 if not em else -2)),(x+8*w,91-7*(em==2)-d*(2 if not em else -2))],ink,3.5)
  if j:
   for dx,dy in [(0,0),(3,-2),(6,1)]:oval(x+d*(7+dx)*w,110+dy,.9,.9,'#db825f')
 if a<1.76:
  x=face(0);w=max(.16,cos(a*.82))
  if mo=="rest":line([(x-7*w,118),(x,120 if em!=2 else 115),(x+7*w,117)],ink,1.9)
  else:
   rx,ry={"o":(4,6),"oh":(6,9),"wide":(10,4),"ah":(9,8),"open":(10,9),"mid":(7,5),"small":(5,2.5)}[mo]
   yy=119 if j else 121
   oval(x,yy,rx*w,ry,ink)
   if ry>4:oval(x,yy+ry*.5,rx*w*.64,ry*.27,"#ec8274")
   if rx>=7:line([(x-rx*w*.64,yy-ry*.46),(x+rx*w*.64,yy-ry*.46)],"ivory",2)
  if not j:
   w=.44+.56*max(0,cos(a))
   curve([(x+u*w,110+y) for u,y in [(-23,-4),(-14,0),(0,-7),(15,0),(22,-4),(17,6),(0,3),(-13,7)]],'#fff6de',1.8)
 if angle<0:pic=pic.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 return pic
