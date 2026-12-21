"""V5 bean bodies. Run beside build.py. Original Pinya is left intact."""
import sys,os
from pathlib import Path
src=Path('build.py').read_text()
def replace(a,b):
 global src
 assert a in src,a
 src=src.replace(a,b)

def body(j,t,root,walk):
 global base
 g=lambda a,b:e(t,a,b)
 # Look at the other speaker, then turn to the action. Head and coat rotate separately.
 if j:
  turn=-.31+.24*g(2.1,3.4)-.32*g(4,5.3)+.32*g(6.6,7.37)+.14*move(7.28,8.9,t)
  pitch=-.095*move(1,3,t)+.16*move(6.8,8.2,t)
 else:
  turn=.28-.58*g(1,1.63)+.62*g(2.45,3.19)-.52*g(4.81,5.71)+.53*g(6.4,7.62)-.19*g(9,10)
  pitch=.11-.31*move(.63,2.1,t)-.16*move(4,6,t)
 base=root@T(0,0,.486)@Z(turn+.042*sin(4*t))@X(pitch+.034*sin(6*t))@R(.045*sin(3*t))
 part('Ivory',(0,0,0),(.282,.251,.27),white,10+j,'head')
 for d in [-1,1]:
  part('Ear',(.268*d,-.006,-.017),(.032,.051,.052),'f4c7ae',15)
  if not j:
   part('Side tuft',(d*.243,-.057,.087),(.061,.143,.111),'c6b7a5',14,'head',R(-d*.34))
   part('Silver',(d*.212,-.148,.127),(.05,.061,.078),'e4d5bd',14,'head',R(-d*.68))
 if j:
  part('Hair',(0,.019,.171),(.292,.253,.144),'162039',14,'head')
  for d in [-1,1]:
   part('Temple',(d*.252,.035,.095),(.049,.16,.133),'131b32',14,'head',R(d*.2))
  for i in range(11):
   a=i*2.4
   part('Spike',(.207*cos(a),.15*sin(a),.24+.034*sin(7*i)),(.115,.103,.141),'17233b' if i%2 else '202f49',14,'cone',Z(a)@R(1.07+.33*cos(i)))
  for i in range(4):
   part('Fringe',(-.112+i*.084,-.215,.163+.009*i),(.062,.054,.113),'19243b',14,'cone',R(-2.27))
 base=root
 part('Tailored torso',(0,0,-.083),(.155 if j else .179,.147 if j else .159,.359),white,12+j,'coat')
 if j:
  part('Leather belt',(0,0,-.215),(.157,.151,.033),'613625',14,'coat')
  box((0,-.155,-.215),(.036,.009,.032),'f3b653',3)
  box((0,-.166,-.215),(.023,.005,.019),'59311b',14)
 else:
  for i in range(5):part('Pearl',(0,-.16,.087-i*.064),(.009,.008,.009),'eee0b8',14)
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
replace("open('shader').read()","open('solid.glsl').read()")
replace("tr.write(np.array(a", """for name,start in [('daksPos',0),('josePos',1)]:
  p[name]=tuple(a[centers[start]].translation)
 tr.write(np.array(a""")
replace('def render(i):',"""centers=[next(i for i,(o,me,c,k) in enumerate(meshes) if k==12+j and 'torso' in o.name) for j in [0,1]]
def render(i):""")
replace('/dev/shm/pinyaraw','/dev/shm/bean5')
replace('range(4409)',"range(int(os.getenv('FRAMES','720')))")
replace("f'Frame{i}.jpg'","f'/tmp/v5Frame{i}.jpg'")
replace("'/tmp/v'","'/dev/shm/test5'")
replace('if((k==10||k==11))','if(false)')
replace('@R(lean)@Z(.11*sin(t*1.65))','@R(lean)@Z(.12*sin(t*1.65)+(-.19 if j else .12))')
replace("for pr in (p,shadow):","for pr in (p,):")
if os.getenv('NATIVE'):
 src=src.split('import moderngl')[0]
replace(".73 if typ==", ".842 if typ==")
replace("-.29-.226*q","-.29-.108*q")
exec(src)
