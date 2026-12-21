import os,sys,random,json,glob
P='../09-Niyog/'
src=open(P+'base.py').read().replace("'Asin.png'","P+'Asin.png'").replace('"stripped/"','P+"stripped/"').replace('3072','1536')
src=src.replace('vec3 base=B;', '''vec3 base=B;
if(k==40){
vec3 f=Q*vec3(6,9,8);
float a=sin(f.x+sin(f.y*1.4)+.51*cos(f.z*3.))+sin(f.z+cos(f.y)+.34*sin(f.x*3.))+.5*cos(2.*f.y+f.z);
base=mix(vec3(.94,.86,.69),B,smoothstep(-.08,.03,a+.44+smoothstep(.71,1.,Q.x)));
base*=.93+.09*fract(sin(dot(floor(Q*vec3(420,640,1200)),vec3(19,23,111)))*231.);
if(Q.z<.125)base=vec3(.04,.026,.018);
if(Q.x>1.369)base=vec3(.15,.086,.079);
}
if(k==41){base=B*(.87+.13*cos(Q.z*258.+sin(Q.x*18.)));}''').replace('rgb*=ao;', '''if(k==42)rgb=mix(B*(.56+sun*.9),vec3(.42,.77,1.),smoothstep(9.,54.,P.y)*.87);
if(k==43){float a=.6*sin(P.x*.23)+.29*sin(P.x*.57+P.z*.52)+.21*cos(P.x+P.z*.71)+.13*cos(P.z*1.6);rgb=mix(vec3(.94,.92,.74),vec3(.03,.41,.99),smoothstep(-9.,24.,P.z));rgb=mix(rgb,vec3(1.,.98,.94),.88*smoothstep(.36,.64,a-.023*abs(P.z-20.)));}
if(k==2)rgb=mix(rgb,vec3(.29,.54,.058)*(.56+.64*sun),smoothstep(1.25,3.7,length(P.xy)+.21*sin(P.x*4.)));
rgb*=ao;''')
exec(src)
exec(open(P+'final_scene.py').read().split('# Bin distant')[0].replace("'Niyog-Tailored.blend'","P+'Niyog-Tailored.blend'"))
def costume(m):draw(worn,m@fit)
Z=lambda a:Matrix.Rotation(a,4,'Z')
random.seed(31);u=random.uniform
verts=[];faces=[];cols=[]
def poly(points,col,k=42):
 j=len(verts);verts.extend(points);cols.extend([(*col,k)]*len(points))
 for i in range(2,len(points)):faces.append((j,j+i-1,j+i))
def bake(name):
 me=b.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update();ob=b.data.objects.new(name,me);s.collection.objects.link(ob)
 q=np.column_stack([verts,arr(me.vertices,'normal',3),cols]);idx=np.array(faces).ravel();verts.clear();faces.clear();cols.clear();return vao(q[idx])
def box(x,y,z,a,h,d,col,k=41):
 q=[(x+i*a,y+j*h,z+l*d) for l in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 for ids in [(0,1,2,3),(7,6,5,4)]+[(j,j+4,4+(j+1)%4,(j+1)%4) for j in range(4)]:poly([q[i] for i in ids],col,k)
poly([(-120,60,-9),(120,60,-9),(120,60,100),(-120,60,100)],(1,1,1),43)
poly([(-90,-20,0),(90,-20,0),(90,60,0),(-90,60,0)],(.6,.38,.13),2)
for j in range(3):
 def ridge(i,r):
  x=i*.75;y=10+9*j+r
  return (x,y,(r/10)**.9*(3+j*2+1.4*sin(.33*x+4*j)+1.1*cos(.65*x+j)+.19*sin(2*x+1.5*r)))
 for i in range(-65,65):
  for r in range(10):
   poly([ridge(i,r),ridge(i+1,r),ridge(i+1,r+1),ridge(i,r+1)],(.054,.28-r*.011,.021+.09*j))
wood=(.38,.145,.046)
for x in range(-15,16,2):
 box(x,4,.61,.082,.082,.61,wood)
 for z in (.45,.96):box(x+1,4.09,z,1,.046,.07,(.58,.26,.08))
for i in range(15000):
 x=u(-9,9);y=u(-2,11)
 if abs(x)<2.3 and y<1.6:continue
 h=u(.06,.31);poly([(x-.026,y,0),(x+.026,y,0),(x+u(-.15,.15),y+.04,h)],(u(.13,.48),u(.44,.78),.038))
for x in [-5,5]:
 box(x,7,1.2,1.72,1.23,1.2,(.61,.082,.034))
 for j in range(14):box(x-1.65+j*.25,5.76,1.22,.02,.03,1.17,wood)
 for a in [-1,1]:
  poly([(x,5.5,3.54),(x+a*2,5.5,2.32),(x+a*2,8.6,2.32),(x,8.6,3.54)],(.055,.113,.17))
  poly([(x,5.74,3.54),(x+a*1.77,5.74,2.32),(x,5.74,2.32)],(.6,.09,.026))
  box(x+a*.77,5.65,1,.055,.04,1,(.92,.86,.71))
 box(x,5.68,1,.73,.06,1,(.042,.021,.011));box(x,5.62,2,.84,.05,.06,(.92,.86,.71))
pasture=bake('Ranch')
for j in range(420):
 xx=u(-.68,.68);yy=u(-.44,.44);zz=u(0,.62)*max(.12,1-xx**2)
 poly([(xx,yy,zz),(xx+.023,yy,zz),(xx+u(-.21,.21),yy-.02,zz+.21)],(u(.62,.91),u(.29,.52),.052))
straw=bake('Hay and straw')
# split the bale from the pasture

exec(open("model.py").read())
me=b.data.meshes.new('Bovine');me.from_pydata(vs,[],fs);me.update();ob=b.data.objects.new('Bovine',me);s.collection.objects.link(ob);ob.modifiers.new('Smooth','SUBSURF').levels=1;b.context.view_layer.update()
me=ob.evaluated_get(b.context.evaluated_depsgraph_get()).data;me.calc_loop_triangles();idx=np.empty(3*len(me.loop_triangles),'i');me.loop_triangles.foreach_get('vertices',idx)
v=arr(me.vertices,'co',3);norm=arr(me.vertices,'normal',3);x,y,z=v.T
buf=ctx.buffer(reserve=len(v)*40);cowmesh=ctx.vertex_array(p,[(buf,'3f 3f 3f 1f','pos','nor','col','kind')],index_buffer=ctx.buffer(idx.tobytes()))
def oval(pos,d,col,m=I):draw(prim(True,col),m@T(*pos)@D(*(a/.041 for a in d)))
def cow(X,Y,yaw,size,bow,pace=0,polled=False,kick=0,brown=False):
 M=T(X,Y,0)@Z(yaw)@D(size,size,size)
 co=v.copy();a=np.clip((x-.51)*2.6,0,1)*np.clip((z-.65)*3,0,1)
 H=T(.59,0,1.08)@R(bow)@T(-.59,0,-1.08)
 if not polled:horns(M@H)
 co[:,1]+=np.maximum(0,-x-1.05)*sin(4*t)*2.1
 co+=((co@np.array(H)[:3,:3].T+np.array(H)[:3,3])-co)*a[:,None]
 phase=t*13+np.where(x>0,0,2.35)+np.where(y>0,0,pi)
 f=np.clip((.78-z)/.71,0,1)
 co[:,0]+=.26*pace*np.sin(phase)*f
 co[:,2]+=.19*pace*np.maximum(np.cos(phase),0)*f
 g=f*(x<0);co[:,0]-=.69*g*kick;co[:,2]+=.82*g**2*kick
 co[:,1]*=1+.014*sin(t*4)
 buf.write(np.column_stack([co,norm,np.tile([*( (.38,.096,.027) if brown else (.022,.016,.014)),40],(len(v),1))]).astype('f').tobytes());draw(cowmesh,M)
 for j in (-1,1):
  for pt,d,col in [((1.174,j*.163,1.38),(.05,.031,.034),ink),((1.19,j*.193,1.396),(.009,)*3,(1,1,1)),((1.486,j*.087,1.214),(.047,.033,.024),ink)]:oval(pt,d,col,M@H)
def expression(t,i,emo):
 m='rest' if i!=speaker else mouth
 for e in [('Blink' if (t+.27*i)%3.6<.11 else emo),emo,'Focus','Smile']:
  for a in [m,'mid','rest','ah']:
   if os.path.isfile((P+'stripped/' if i==5 else '../07-Niyog/faces/')+'0_'+str(i)+e+'_'+a+'.png'):return e+'_'+a
import textwrap,subprocess
beats=[l.strip().split('|') for l in open('beats')]
timing=[0,2.55,4.74,5.75,8,11.26,15.08,17.37,20.04,22.69,24.63,26.98,28.78,30.72,33.51,36.03,37.57,39.51,41.61,44.63,47.72,48.84,51.62,53.21,55.36,58,60.55,62.56,64.49,67.94,69.71,71.63,74.34,76.11,77.84,80.78,83.31,85.47]
beats=beats[:37]+[beats[-1]]
old=[float(l[0]) for l in beats];old[-1]=86
pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice.mp3','-ac','1','-ar','12000','-f','f32le','-']),np.float32)
def stamp(a):
 a=np.interp(float(a),old,timing)
 ms=int(float(a)*1000);return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
with open('Baka.srt','w') as g:
 for j,((a,_,txt),(d,*_)) in enumerate(zip(beats,beats[1:])):print(j+1,stamp(a)+' --> '+stamp(d),textwrap.fill(txt.upper(),23,break_on_hyphens=False),'',sep='\n',file=g)
exec(open(P+'direction.py').read().split('# position on set')[0].replace("'reference/","P+'reference/"))
x,y,z=v.T
def picture(i):
 global frame,t,angle,speaker,mouth
 frame=i;t=float(np.interp(i/30,timing,old));angle=0
 start,who,txt=next(l for l in reversed(beats) if float(l[0])<=t)
 speaker=int(who);chars=txt.lower().replace(' ','') or ' ';end=next(float(l[0]) for l in beats if float(l[0])>t)
 q=chars[min(len(chars)-1,int((t-float(start))/(end-float(start))*len(chars)))];mouth='rest' if q in 'pbm.,?!' else 'o' if q in 'ou' else 'wide' if q in 'ie' else 'ah' if q=='a' else 'mid'
 energy=np.mean(pcm[i*400:i*400+570]**2)
 if energy<.00048:mouth='rest'
 elif mouth=='mid' and energy>.027:mouth='open'
 def view(x,z,d,pan=0,hi=.1,Y=0):
  global angle
  angle=pan;return V((x+d*sin(pan),Y-d*cos(pan),z+hi)),V((x,Y,z))
 def motion(a,d):
  k=int(a)%len(starts);l,r=starts[k],ends[k]
  def dist(f):return sourcepose(f)[0].length
  return E(t,a,d) if abs(dist(r)-dist(l))<.02 else max(0,min(1,(dist(l+(r-l)*E(t,a,d))-dist(l))/(dist(r)-dist(l))))
 def man(x=-.58):actor(5,x, 'Laugh' if t<10 or 81<t<86 else 'Smile','up' if t>89 else 'laugh' if t<10 or 81<t<86 else 'point',y=-.85 if 20<=t<25 else -.22,lean=.04*sin(t*7),look=.4)
 def jose(x,pose='hips',emo='Ready'):actor(3,x,emo,pose,look=-.5)
 def field():
  for j in range(3):cow(-2+j*2.8,2.7,.15*j,.74,.88+.13*sin(t*3+j),brown=j==1)
 def hay(x,Y):
  draw(straw,T(x,Y,0))
  for j in range(2):oval((x+.19*sin(j*5),Y+.17*cos(j*5),.12+j*.083),(.55-j*.06,.38,.13),(.39,.166,.032))
 if t<2.45:
  a=E(t,.32,1.13);eye,target=view(.38+.47*a,1.44-.1*a,1.94+1.5*a,.23-.24*a,.34-.46*a)
  def stage():
   cow(-.7,0,-.36,1,.08*sin(t*4))
   for j in (-1,1):
    pivot=(.34,-.58,2.02+.19*(1-E(t,0,.42)));line(pivot,(.34+j*(.19-.1*a),-.58,1.58),.025,(.26,.31,.34));line(pivot,(.34-j*.27,-.58,2.23),.035,(.53,.024,.011))
   dot(pivot,.046);jose(1.8-.72*a,'stop','Startled')
 elif t<4.6 or 7.6<=t<10 or 49<=t<55 or 81.9<=t:
  x=(-.55 if speaker==5 else .55);a=E(t,float(start),float(start)+.59)
  if t>83.8:x=0
  eye,target=view(x,1.35,3.05-.65*a if t<83.8 else 5.22-.42*a,.12*sin(t))
  def stage():
   field();man();jose(.55,'scratch' if t<54 else 'up','Worried' if t>7 else 'Ready')
   if t>81:
    for j in range(6):dot((.52+.18*sin(j*4),-.53,1.41+.1*cos(j)),.031,(.23,.084,.012))
 elif t<7.6 or 76.4<=t<81.9:
  second=t>70;k=t-(79.84 if second else 6.04);r=min(1,max(0,k/1.02));a=E(k,-.58,.04)
  x=.76+1.68*r;lift=4.905*1.02**2*r*(1-r)
  eye,target=view(x+.49*sin(pi*1.5*r)-.38*a*(1-r),1.29+lift*.79,2.84+2.81*a-.64*r,.085,-.24+.5*r)
  def stage():
   if second:cow(-.81,0,pi+.15,1,.25,0,True,sin(pi*E(k,-.24,.28)),True)
   else:cow(-2.3+1.65*a,0,-.2,1,.57*sin(pi*a),sin(pi*a))
   if second:oval((2.41,0,.02),(.99,.79,.07),(.21,.079,.024))
   else:hay(2.45,0)
   actor(3,x,'Startled' if k>-.21 else 'Ready','up' if k>-.21 else 'hips',lean=pi*1.5*r,elev=lift-.63*r**8,look=-.6)
   for j in range(22):
    u0=max(0,k-1);dot((2.42+sin(13*j)*u0*2,-.42+.18*cos(j),max(.04,.24+u0*(2+j%3)-4.905*u0**2)),.035,(.22,.075,.014) if second else (.85,.54,.06))
 elif t<25 or 70<=t<76.4:
  a=motion(10,14.5);late=t>65
  if t<14.5:eye,target=view(0,1,8-3.5*a,-.38+.54*a,5*(1-a)+.3)
  elif t<20:eye,target=view(.38,1.27,3.1-.58*E(t,14.5,19),.64-.68*E(t,14,20),.46)
  elif late:eye,target=view(.34,1.26,4.8-2.15*motion(70,74),-.16+.49*E(t,70,76),.18)
  else:eye,target=view(-.81,1.22,3.4-.82*E(t,20,23),-.13)
  def stage():
   field();cow(-.48,0,-.49,1,.18+.15*sin(t*2),polled=late,brown=late)
   if 20<=t<25:man(-.86)
 elif t<38.5:
  a=E(t,25,30);impact=abs(sin((t-29)*2.6)) if t>29 else 1
  eye,target=view(0,1,5.8-1.2*a+1.3*E(t,33,34),.35*sin(t*.85),1.75*(1-a)+.19)
  def stage():
   hay(0,.32)
   for j in [-1,1]:cow(j*(1.125+.24*impact),0,pi+.19 if j==1 else -.19,.95,.51+.42*(1-a)+.12*impact,0,brown=j==1)
   if t>34:actor(3,.55-.44*E(t,34,35),'Startled','up',y=-.93,lean=.31*sin(t*9))
 elif t<49 or 62.4<=t<70:
  a=E(t,float(start),end)
  eye,target=view(0 if t<43 or t>62 else .16,.83,5.06-.37*a if t<43 or t>62 else 2.38-.24*a,.24*sin(t*.87),.49)
  def stage():
   field();man(-.67)
   if t>62:
    oval((.65,.35,1.02),(.36,.2,.54),(.035,.4,.5));oval((.65,.35,1.64),(.28,.22,.32),(.94,.58,.33));oval((.65,.35,1.84),(.31,.24,.14),(.042,.42,.5))
    for j in [-1,1]:
     dot((.65+j*.094,.14,1.67),.029);line((.65+.21*j,.23,1.24),(.44+j*.24,-.52,1+.04*sin(t*5)),.067,(.05,.52,.64));dot((.44+j*.24,-.52,1+.04*sin(t*5)),.089,(.68,.83,.93))
    oval((.65,.122,1.52),(.226,.06,.114),(.72,.86,.93))
   cow(.8,-.43,pi+.67,.61,.14+.11*sin(t*3),polled=True,brown=True)
   for j in [-1,1]:dot((.32,-.815+j*.067,.92),.024,(.47,.24,.095))
 else:
  a=E(t,55,58);eye,target=view(.1,1.29,2.82-.42*a,.29*sin(t),.12)
  def stage():
   oval((-.16,0,.76),(.55,.38,.48),(.92,.76,.49))
   for j in range(103):
    f=j/103;pt=(-.16+.62*f,0,1+.88*f-.26*sin(f*3))
    dot(pt,.226*(1-f)+.02,(.83-.67*f,.59-.48*f,.29-.23*f))
    if f<a*.77:dot((pt[0],-.191*(1-f)-.02,pt[2]),.139*(1-f),(.98,.76,.48))
   for j,col in enumerate([(.89,.016,.024),(.012,.15,.77),(.99,.62,.03)]):
    for k in range(int(34*a)):
     f=k/46;dot((-.16+.62*f+(j-1)*.062*(1-f)+.012*sin(k),-.34*(1-f)-.02,1+.88*f-.26*sin(f*3)),.014,col)
 def whole():draw(pasture);stage()
 rot=(target-eye).to_track_quat('-Z','Y').to_matrix().to_4x4()
 C=Matrix(((2.5*h/w,0,0,0),(0,2.5,0,0),(0,0,-1.0001,-.010001),(0,0,-1,0)))@rot.transposed()@T(*(-eye))
 p['eye']=tuple(eye);shadow.use();ctx.clear();p['depth']=True;put('C',L);whole()
 out.use();ctx.clear(.19,.68,.97);depthTex.use(2);p['depth']=False;put('C',C);whole()
 return out.read()
h=w*16//9
if sys.argv[1:]:
 for i in map(int,sys.argv[1:]):Image.frombytes('RGB',(w,h),picture(i)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save('/tmp/ba%d.jpg'%i,quality=95)
else:
 pipe=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{w}x{h}','-framerate','30','-i','-','-i','voice.mp3','-c:a','aac','-b:a','192k','-threads','3','-vf',"vflip,subtitles=Baka.srt:force_style='FontName=Open Sans ExtraBold,FontSize=13,PrimaryColour=&H0000DEFF,Outline=1,MarginV=35,Bold=1,Shadow=0'","-preset","veryfast","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart","Sungay.mp4"],stdin=-1)
 for i in range(2565):
  pipe.stdin.write(picture(i))
  if i%150==0:print(i,flush=True)
 pipe.stdin.close();assert not pipe.wait()
