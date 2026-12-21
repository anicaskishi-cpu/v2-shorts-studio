"""V3 bean bodies. Run beside build.py. Original Pinya is left intact."""
import sys,os
from pathlib import Path
src=Path('build.py').read_text()
def replace(a,b):
 global src
 assert a in src,a
 src=src.replace(a,b)

def shell(typ):
 # Cross sections in original drawing coordinates. Depth is in world units.
 j=int(typ[-1]);head='head' in typ
 if head:
  rings=[(65 if j else 153,350,100,.012),(121 if j else 169,355,148 if j else 103,.10),(193,360,182,.189),(252,360,199,.229),(315,355,195,.246),(379,351,181,.225),(438,355,147,.177),(476,351,100,.129),(496,352,70,.084),(503,352,23,.015)]
 else:
  rings=[(482,360,75,.061),(513,360,98,.099),(568,360,106,.125),(695,360,106,.132),(822,360,116,.145),(897,360,125,.152),(917,360,119,.139),(921,360,93,.103)]
 vs=[];fs=[];n=80
 for r,(y,x,w,h) in enumerate(rings):
  for i in range(n):
   t=2*pi*i/n
   vs.append(((x+w*sin(t))/360-1,-h*cos(t),1-y/640))
   if r:
    a=(r-1)*n+i;d=(r-1)*n+(i+1)%n
    fs.append((a,a+n,d+n,d))
 fs.extend([tuple(range(n)),tuple(range(len(vs)-1,len(vs)-n-1,-1))])
 return mesh(typ,vs,fs)

def body(j,t,root,walk):
 global base
 # Rotate about head center. Artwork travels with the surface.
 g=lambda a,b:e(t,a,b)
 turn=(-.19+.19*g(6.46,7)+.141*sin(t*2.4)-.18*g(11.8,12.4)+.16*g(61,62)) if j else (.18-.21*g(3.65,4.35)+.17*g(6,7)-.16*g(10,11)-.22*walk+.15*g(59,60)+.077*sin(2*t))
 nod=.045*sin(5*t+j)+.085*move(7,8,t)
 base=root@T(0,0,.49)@Z(turn)@X(nod)@T(0,0,-.49)
 part('Bean head',(0,0,0),(.566,1,1.01),white,10+j,'beanhead'+str(j))
 base=root
 part('Bean torso',(0,0,0),(.566,1,1.01),white,10+j,'beanbody'+str(j))

replace('def shape(typ):','def shape(typ):\n if typ.startswith("bean"):return shell(typ)')
replace("part('V2',(0,0,0),(.566,.003,1.01),white,10+j,'box')","body(j,t,root,walk)")
replace('-.85-.196*walk','-.937-.043*walk')
replace('root=T(x,y,zz)', '''if not j:
  # Table left x=-.725, planter right x=-1.206. Allow a little sway.
  x=max(-1.206+.204,min(-.725-.204,x-.023))+.365*sin(lean)
 root=T(x,y,zz)''')
replace('if (end-a).length>.49:', '''if not j and d==1:
   # Keep the free hand and elbow above the table.
   end.z=max(end.z,.952-zz+.025*sin(8*t))
   mid.z=max(mid.z,.966-zz)
  if (end-a).length>.49:''')
replace("bar(a,mid,.016,ink)", """if not j and d==1:mid.z=max(mid.z,.957-zz)
  bar(a,mid,.016,ink)""")
replace("open('shader').read()","open('rounded.glsl').read()")
replace("tr.write(np.array(a", """for name,start in [('daksPos',0),('josePos',1)]:
  p[name]=tuple(a[centers[start]].translation)
 tr.write(np.array(a""")
replace('def render(i):',"""centers=[next(i for i,(o,me,c,k) in enumerate(meshes) if k==10+j and 'torso' in o.name) for j in [0,1]]
def render(i):""")
replace('/dev/shm/pinyaraw','/dev/shm/bean3')
replace('range(4409)',"range(int(os.getenv('FRAMES','720')))")
replace("f'Frame{i}.jpg'","f'/tmp/v3Frame{i}.jpg'")
replace("'/tmp/v'","'/tmp/testbean'")
if os.getenv('NATIVE'):
 src=src.split('import moderngl')[0]
exec(src)
