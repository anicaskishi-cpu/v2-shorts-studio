exec(open('acting.py').read().split("if os.getenv('NATIVE'):")[0])
from PIL import Image,ImageDraw
exec(open('turns.py').read())
src=src[:src.index('def person(')]+"""
def person(j,t):
 global group,base
 group='Jose' if j else 'Daks'
 d=2*j-1;x=d*.462;y=-1.42+d*.402
 eye,_,_=camera(t)
 az=atan2(eye.x-x,y-eye.y)
 a=az-.07*sin(t*2.1+j)
 a=atan2(sin(a),cos(a))
 blink=(t+j*1.45)%3.9>3.79
 sprites[j]=(j,round(a,3),blink)
 z=1+.007*sin(t*5+j)
 base=T(x,y,z)@Z(az)
 body(j,t,base,0)
 base=T(x,y,z)
 for u in (-1,1):
  hip=V((u*.09,0,-.385));foot=V((u*.13,-.014,.033-z))
  bar(hip,foot,.017,ink)
  part('Shoe',foot+V((u*.023,-.034,0)),(.067,.091,.032),ink,2,'coat')
  shoulder=V((u*.122,0,.09))
  wave=move(.16,2.08,t) if j and u==1 else move(10.14,11.96,t) if not j and u==-1 else 0
  elbow=V((u*(.25+.11*wave),-.03,-.121+.19*wave))
  hand=V((u*(.155+.29*wave+.05*wave*sin(t*19)),-.123,-.26+.565*wave+.018*sin(t*4+j)))
  bar(shoulder,elbow,.016,ink);bar(elbow,hand,.016,ink)
  part('Hand',hand,(.045,.045,.054),ink,2)
sprites=[None,None]
""" +src[src.index('def pineapple('):]
src=src[:src.index(" pineapple(T(*fruit(t)))")]+""" m=T(-.28,-.12,1.10)
 pineapple(m);leaves(m@T(0,0,.22),t,.72,n=17)
""" +src[src.index(" init=False;return parts"):]
src=src[:src.index("def camera(t):")]+"""
def camera(t):
 a=2*pi*t/12-.145*sin(2*pi*t/6)
 target=V((0,-1.42,.957))
 h=.37+1.97*abs(cos(a-2.29))**12
 eye=target+V((3.48*sin(a),-3.48*cos(a),h))
 return eye,target,(target-eye).length
def stretch(j,t):return 0.0
""" +src[src.index("scene(0)\ncam="):]
replace(" im=Image.open(f).convert('RGBA')"," im=drawturn(*f)")
replace(" if 'stripped' in f:im=Image.alpha_composite(garment,im)","")
replace("arr[922:]","arr[858:]")
replace("range(-4,17)","range(-10,17)")
replace("for n in range(5):box", "base=T(2.12,1.12,0)\nfor n in range(5):box")
replace("# Open demonstration bed","base=I\n# Open demonstration bed")
replace("m=T(-.28,-.12,1.10)","m=T(1.84,1,1.10)")
replace("for j in range(-10,17):","for i in range(15):part('Cloud',((i-7)*5,-34,6+(7*i)%9),(3.5,2,1.2),'fffbee',23)\nfor j in range(-10,17):")
replace("static=len(parts)",'''for h in (1,2,3):
 part('Hills',(0,0,0),(1,1,1),'357764',22,'mount1',Z(h*pi/2))
static=len(parts)''')
replace('/dev/shm/bean7','/dev/shm/turn8')
replace('/dev/shm/g7','/tmp/p8')
replace('v7Frame','v8Frame')
if os.getenv('NATIVE'):src=src.split('import moderngl')[0]
exec(src)
