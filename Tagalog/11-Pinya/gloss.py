"""V6 bean bodies. Run beside build.py. Original Pinya is left intact."""
import sys,os
from pathlib import Path
src=Path('build.py').read_text()
def replace(a,b):
 global src
 assert a in src,a
 src=src.replace(a,b)

# One open surface per actor. Each drawing point has exactly one depth.
def shell(typ):
 vs=[];fs=[];nx=56
 for i in range(93):
  z=-.45+i*.015
  for col in range(nx+1):
   x=(col/nx-.5)*1.4
   head=exp(-1.32*((x/.56)**2+((z-.495)/.334)**2))
   coat=exp(-1.17*(x/.337)**2)
   vs.append((x,-.113*head-.053*coat*(1-e(z,.06,.31)),z))
   if col and i:
    a=len(vs)-1;fs.append((a-nx-2,a-nx-1,a,a-1))
 return mesh(typ,vs,fs)

def stretch(j,t):
 talk=any(a<=t<b for a,b in [(0,4.03),(6.71,9),(61.2,66.5),(67.56,70.38)])==bool(j)
 voice=min(1,float(amp[min(4408,round(t*60))])*4) if talk else 0
 if j:return .052*voice+.14*move(6.64,7.5,t)-.09*move(7.63,8.22,t)+.12*move(61.18,62.39,t)+.14*move(69.87,70.64,t)
 return .042*voice-.08*move(4.05,5.26,t)-.075*move(11,11.91,t)+.049*move(66.51,67.56,t)

def follow(t,x,y):
 eye,target,d=camera(t)
 # Follow the sight line without spinning when the camera passes the actor.
 return .74*tanh(atan2(eye.x-x,max(.27,y-eye.y))/.78)

def body(j,t,root,walk):
 part('Bean face and torso',(0,0,0),(.566,1,1.01),white,10+j,'bean'+str(j))

replace('scene(0)\nkeys=[','keys=[')
replace("cam=b.data.cameras.new","scene(0)\ncam=b.data.cameras.new")
replace('@R(lean)@Z(.11*sin(t*1.65))','@Z(follow(t,x,y))@R(lean)')
replace('uniform float wind;', 'uniform float wind;uniform vec2 acting;')
replace('vec3 q=pos;',"""vec3 q=pos;
if(int(kind)==10||int(kind)==11){
 float s=acting[int(kind)-10];
 vec2 f=vec2(q.x,q.z-.444);
 float w=exp(-pow(f.x/.334,2.)-pow(f.y/.151,2.));
 q.x-=.58*s*w*f.x;
 q.z+=s*w*f.y;
}
""".replace('pow(f.x/.334,2.)','f.x*f.x/.111556').replace('pow(f.y/.151,2.)','f.y*f.y/.022801'))
replace('shadow["wind"]=t;', 'shadow["acting"]=p["acting"]=(stretch(0,t),stretch(1,t));shadow["wind"]=t;')
replace('def shape(typ):','def shape(typ):\n if typ.startswith("bean"):return shell(typ)')
replace("part('V2',(0,0,0),(.566,.003,1.01),white,10+j,'box')","body(j,t,root,walk)")
replace('-.85-.196*walk','-.943-.018*walk')
replace('root=T(x,y,zz)', '''if not j:
  # Table left x=-.725, planter right x=-1.206. Allow a little sway.
  x=max(-1.206+.204,min(-.725-.204,x-.013))+.365*sin(lean)
 root=T(x,y,zz)''')
replace('if (end-a).length>.49:', '''if not j and d==1:
   # Keep the free hand and elbow above the table.
   end.z=max(end.z,.952-zz+.025*sin(8*t))
   mid.z=max(mid.z,.966-zz)
  if (end-a).length>.49:''')
replace("bar(a,mid,.016,ink)", """if not j and d==1:mid.z=max(mid.z,.957-zz)
  bar(a,mid,.016,ink)""")
replace("open('shader').read()","open('gloss.glsl').read()")
replace("tr.write(np.array(a", """for name,start in [('daksPos',0),('josePos',1)]:
  p[name]=tuple(a[centers[start]].translation)
 tr.write(np.array(a""")
replace('def render(i):',"""centers=[next(i for i,(o,me,c,k) in enumerate(meshes) if k==10+j and 'torso' in o.name) for j in [0,1]]
def render(i):""")
replace('/dev/shm/pinyaraw','/dev/shm/bean6')
replace('range(4409)',"range(int(os.getenv('FRAMES','720')))")
replace("f'Frame{i}.jpg'","f'/tmp/v6Frame{i}.jpg'")
replace("'/tmp/v'","'/dev/shm/g6'")
if os.getenv('NATIVE'):
 src=src.split('import moderngl')[0]
replace("-.29-.226*q","-.29-.108*q")
exec(src)
