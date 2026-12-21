# Continuous swept section, gently flattened base, tapering to an inward hook
def shaft(f):
 return V((1.017+.173*f*f-.041*sin(pi*f),.108+.443*f-.152*f**3,1.478+.105*f+.253*f*f-.042*sin(pi*f)))
def radius(f):
 return .099*(1-f)**.798*(1-.069*sin(4*pi*f)*(1-f))+.00039
def hornmesh():
 pts=[];fs=[]
 for i in range(81):
  f=i/80;axis=(shaft(f+.0001)-shaft(f-.0001)).normalized();U=V((1,0,0)).cross(axis).normalized();W=axis.cross(U)
  for j in range(32):
   a=j*tau/32;r=radius(f)*(1+.008*cos(7*a+3*f)+.012*sin(132*f+.3*cos(a*3))*(1-f)**2)
   pts.append(shaft(f)+r*(U*cos(a)+W*.91*sin(a)))
   m=i*32+j;l=i*32+(j+1)%32
   if i:fs.append((m-32,l-32,l,m))
 fs.append(tuple(range(2560,2592)))
 me=b.data.meshes.new('Keratin | continuous swept horn');me.from_pydata(pts,[],fs);me.update();return me
