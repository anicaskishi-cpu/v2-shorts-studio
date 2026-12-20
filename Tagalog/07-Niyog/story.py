n=0
def render(frame):
 global t,n,underground
 t=frame/30;e=lambda a,b:E(t,a,b)
 n=.12*e(84,91);p['night']=n;p['ripe']=0.
 underground=False
 if t>=6.69:return episode(t,e)
 if t<.91:camera(-.154,-.312,1.053,.884-.156*e(0,.72),.13-.21*e(0,.91),.069)
 elif t<1.98:camera(-.086,-.31,.875,.99-.33*e(.91,1.82),-.21+.32*e(.91,1.98),.12)
 elif t<2.71:camera(.153,-.293,.108,.47+.24*e(1.98,2.71),.44-.85*e(1.98,2.71),.39)
 elif t<4.09:
  q=e(2.71,4.09);camera(0,0,1.14+.56*q,3.1+2.35*q,-.22+.57*q,.14+.36*q)
 elif t<5.55:camera(0,.59,3.75,1.79+2*e(4.09,5.55),-.46+.81*e(4.09,5.55),-.22)
 elif t<6.69:camera(.46,-.071,1.23,2.23-.78*e(5.55,6.34),.44-.61*e(5.55,6.69),.12)
 else:camera(0,0,1.12,3.71,.21,.19)
 palmAt()
 a=e(.855,1.4)-e(3.97,4.33);l,r=sachet(a,e(.08,.75));pair('Focus','Startled','rest','stop',l,r if t<.89 else None,.53+.84*(1-e(1.38,3.41)),1-e(1.38,3.41))
 put('M',I);pour(1.32,3.85)
import subprocess
test=sys.argv[1:]
if not test:
 pipe=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pixel_format rgb24 -video_size {w}x{h} -framerate 30 -i pipe:0 -vf vflip -c:v libx264 -threads 3 -preset veryfast -crf 15 -pix_fmt yuv420p /tmp/ni-clean.mp4'.split(),stdin=subprocess.PIPE)
for frame in map(int,test) if test else range(2760):
 render(frame)
 if test:Image.frombytes('RGB',(w,h),out.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save('tests/%04d.jpg'%frame,quality=95)
 else:
  pipe.stdin.write(out.read())
  if frame%90==0:print(frame,flush=True)
if not test:pipe.stdin.close();assert pipe.wait()==0
