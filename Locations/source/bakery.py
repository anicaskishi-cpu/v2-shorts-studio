sun((-6,-4,5),4.3,'ffce94',5.8)
ink='283339:metal'; brass='d49950:brass'; mint='256463:paint'; pine='194243:paint';jade='357976:paint';ivory='f6d798:paint'
def typeface():
 p=root/'source'/'URWBookman-Demi.otf'
 if p.exists():return b.data.fonts.load(str(p))
 return b.data.fonts.load('/usr/share/fonts/opentype/urw-base35/URWBookman-Demi.otf')
font=typeface()
def text(x,y,z,body,w,c):
 cu=b.data.curves.new(body,'FONT');cu.body=body;cu.font=font;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.008;cu.bevel_depth=.002
 o=add(body,cu);o.location=(x,y,z);o.rotation_euler.x=pi/2;cu.materials.append(material(c));b.context.view_layer.update();o.scale=(w/o.dimensions.x,)*3
def pot(x,y,z,r,h,flowers=True):
 pipe((x,y,z),(x,y,z+h),r*.68,'ae5532:paint',r,n=22)
 pipe((x,y,z+.81*h),(x,y,z+.98*h),1.08*r,'cc7143:paint',n=22)
 pipe((x,y,z+h),(x,y,z+h+.02),.91*r,'553b2b:soil',n=22)
 for i in range(95):
  a=U(0,tau);d=U(.05,.88)*r
  p=(x+d*cos(a),y+d*sin(a),z+h)
  leaf(p,a,U(.35,1.25)*r,r*.156,pick(['1c5033','397a3c','90ad48','5f8c32']),U(-.4,2.75))
 if flowers:
  for i in range(24):
   a=U(0,tau);X=x+r*cos(a)*U(.1,1.2);Y=y+r*sin(a)*U(.1,1.2);Z=z+h+r*U(.68,1.53)
   pipe((x,y,z+h),(X,Y,Z),.007,'51802d',n=4)
   c=pick(['e33932','f99b23','fa654b','ffc435'])
   for j in range(6):ball(X+r*.12*cos(j*tau/6),Y,Z+r*.12*sin(j*tau/6),r*.125,r*.095,r*.106,c,6)
   ball(X,Y-r*.062,Z,r*.086,r*.09,r*.09,'ffc961',6)
col('12  Stone paving')
box(0,3,-.154,40,40,.18,'50423d')
for j in range(53):
 y=-4+j*.344
 for i in range(-12,13):
  x=i*.64+(j%2)*.32
  box(x,y,-.057+U(-.004,.004),.63,.336,.11,pick(['ae9987:rock','a89a90:rock','b8a594:rock','ac9c97:rock','908887:rock','948575:rock']),.015)
for i in range(230):
 x=U(-3,3);y=U(-2.5,4)
 if abs(x)<.7 and i%4:continue
 leaf((x,y,.007),U(0,tau),U(.027,.143),U(.018,.039),pick(['dc8731','ad4932','e8ac3f','86512c','bc7025']),.02)
col('18  Lane beyond the corner')
for x,y,c in [(-7,10,'de9c72:paint'),(-1,16,'e0b45f:paint'),(-8,21,'ca7150:paint'),(5,14,'7e9b91:paint')]:
 box(x,y,5.3,6.8,6,10.6,c)
 for j in range(4):
  z=1.5+j*2.5
  for i in range(-1,2):
   a=x+i*1.86
   box(a,y-3.02,z,1.4,.12,1.87,'f3d5aa')
   box(a,y-3.1,z,1.22,.12,1.67,pick(['3e5a70:glass','688196:glass','ffd181:lamp1.5']))
   box(a,y-3.19,z,.06,.09,1.72,ivory)
   box(a,y-3.19,z+.24,1.3,.09,.08,ivory)
   box(a,y-3.12,z-.89,1.62,.27,.18,ivory)
  box(x,y-3.09,z+1.32,6.8,.24,.15,ivory)
tree(-3.19,6,0,5.3);tree(-4,2,0,6.4)
col('20  Baked clay brickwork')
box(2.77,6.36,5.26,8.1,4.55,10.52,'a58165:rock')
for j in range(45):
 for i in range(15):
  x=-1.06+i*.534+.266*(j%2)
  box(x,4.041,.118+j*.238,.519,.17,.225,pick(['b15c3f:brick','ac5535:brick','b74f37:brick','c46949:brick','a9553f:brick','d37c53:brick']),.011)
for z in [4.49,7.52,10.41]:
 box(2.6,3.86,z,8.25,.43,.24,'ead4af:rock',.036)
 box(2.6,3.83,z-.2,8.3,.38,.1,'c5a17a:rock',.018)
col('22  Sash windows and flower boxes')
for x in [-.34,1.71,3.76]:
 for z in [5.96,8.96]:
  box(x,3.875,z,1.42,.22,2.22,'f6d9af:paint',.045)
  box(x,3.71,z,1.21,.14,1.98,pine,.019)
  for i in [-1,1]:
   for j in [-1,1]:
    box(x+i*.28,3.613,z+j*.462,.514,.06,.865,pick(['35556b:glass','44556a:glass','627995:glass']),.012)
  for side in [-1,1]:
   for i in range(5):box(x+side*(.75+.081*i),3.72,z,.075,.114,2.02,mint,.01)
   for d in [-.67,.67]:box(x+side*.914,3.62,z+d,.39,.12,.118,jade,.015)
  box(x,3.665,z-1.08,1.74,.42,.15,'eddaba:rock',.021)
  for i in [-1,0,1]:pot(x+i*.38,3.41,z-1.04,.174,.2)
  box(x,3.23,z-.934,1.39,.14,.23,'8f4530:wood',.02)
  for i in [-1,1]:box(x+i*.49,3.145,z-.961,.046,.066,.36,ink,.01)
col('28  Painted bakery frontage')
box(1.32,3.89,1.73,5.34,.18,3.44,pine,.028)
for i in range(34):box(-1.26+i*.155,3.6,.38,.144,.29,.76,mint,.009)
for x in [-1.22,.21,2.04,3.81]:
 box(x,3.62,1.96,.164,.45,3.92,jade,.016)
 box(x,3.37,1.9,.103,.081,3.53,mint,.009)
 for z in [.16,.33,2.98,3.13]:
  box(x,3.57,z,.29,.58,.13,pine,.018)
  box(x,3.55,z+.073,.285,.56,.021,brass,.005)
for x,w in [(-.48,1.21),(1.125,1.58),(2.92,1.58)]:
 box(x,3.777,1.96,w,.076,2.45,'442421:wood')
 for z in [.74,2.57,3.09]:box(x,3.44,z,w,.28,.108,jade,.018)
 for j in range(4):
  box(x+(j-1.5)*w*.25,3.57,2.84,w*.25-.036,.085,.39,'edab56:lamp1.6',.012)
  box(x+(j-1.5)*w*.25,3.475,2.84,.08,.075,.21,ivory,.012)
 if x<0:
  box(x,3.55,1.58,w,.2,3,mint,.019)
  for j in [-1,1]:
   for k in [-1,1]:box(x+.231*j,3.42,1.73+.391*k,.403,.04,.729,'6c4641:glass',.008)
   box(x+j*.224,3.415,.515,.37,.105,.66,jade,.021)
  pipe((x+.404,3.278,1.03),(x+.404,3.278,1.39),.034,brass)
  box(x,3.18,.082,1.38,.71,.164,'cba275:rock',.031)
  continue
 for z in [.86,1.44,2.03]:
  box(x,3.49,z,w,.49,.069,'9f5d33:wood',.015)
  box(x,3.24,z,w,.047,.038,brass,.004)
  box(x,3.64,z+.42,w-.14,.036,.04,'ffbc56:lamp4')
  lamp(x,3.48,z+.36,9,'ffaf48',.23)
  for i in range(4):
   t=x+(i-1.5)*.376
   if z==2.03:
    for a in [-1,1]:
     pipe((t-.064+a*.064,3.38,z+.02),(t+.023+a*.062,3.56,z+.403),.065,'da8937:bread',.035)
     ball(t+.023+a*.062,3.56,z+.403,.035,.039,.049,'eab54b:bread',10)
   else:
    ball(t,3.431,z+.123,.17,.153,.119,pick(['bc6224:bread','d68a34:bread','e19848:bread']),16)
    for j in [-1,0,1]:pipe((t+j*.065-.022,3.303,z+.16),(t+j*.065+.03,3.417,z+.238),.011,'ffcb76')
  box(x-.23,3.196,z+.018,.239,.019,.116,'fff0be',.006)
 for i in [-1,1]:box(x+i*.426,3.222,1.67,.031,.051,1.76,brass,.006)
col('31  Gilded lettering')
box(1.275,3.47,3.758,5.49,.42,.98,pine,.049)
for z in [3.307,4.212]:box(1.275,3.217,z,5.53,.18,.092,jade,.022)
for z in [3.388,4.122]:box(1.275,3.226,z,5.29,.035,.024,brass,.004)
text(.90,3.196,3.783,'PANADERIA',3.44,'ffda86:lamp.62')
for x in [-1.096,2.91]:
 pipe((x,3.16,3.524),(x,3.16,3.914),.014,brass)
 for j in range(4):
  for side in [-1,1]:
   z=3.61+j*.094
   pipe((x,3.16,z),(x+side*.112,3.16,z+.104),.032,'ffce72:lamp.45',.008)
col('34  Scalloped sunshade')
for i in range(21):
 x=-1.385+.26*i;c='c34532:cloth' if i%2==0 else 'ffdfa3:cloth'
 for j in range(9):
  def p(side,k):return (x+side*.13,3.23-k*.116,3.296-.037*k-.0045*k*k)
  poly([p(-1,j),p(-1,j+1),p(1,j+1),p(1,j)],[(0,1,2,3)],c)
 P=[(x-.13,2.617),(x+.13,2.617)]+[(x+.13*cos(t*pi/10),2.445-.115*sin(t*pi/10)) for t in range(11)]
 extr(P,2.172,.028,c)
pipe((-1.54,2.228,2.552),(3.96,2.228,2.552),.034,brass)
for x in [-1.299,.22,2.04,3.81]:pipe((x,3.437,1.96),(x,2.23,2.545),.019,brass)
col('40  Wrought iron lamp')
def post(x,y,h):
 pipe((x,y,0),(x,y,h),.085,ink,.047,n=16)
 for z,r,d in [(0,.19,.14),(.14,.133,.48),(.62,.141,.07),(h-.12,.093,.074),(h,.225,.076)]:pipe((x,y,z),(x,y,z+d),r,ink,n=16)
 pipe((x,y,h+.078),(x,y,h+.61),.133,'ffbc67:lamp4.3',.231,n=6)
 for j in range(6):
  a=tau*j/6
  pipe((x+.14*cos(a),y+.14*sin(a),h+.04),(x+.242*cos(a),y+.242*sin(a),h+.627),.019,ink)
 pipe((x,y,h+.61),(x,y,h+.842),.31,ink,.06,n=6);ball(x,y,h+.867,.049,.049,.071,brass)
 lamp(x,y-.222,h+.25,42)
post(-1.41,1.28,2.46);post(-2.1,7.6,2.46)
col('42  Festoon cable')
for j in range(2):
 def chain(t):return (-6+t*8.9,2.86-t*.1+j*1.5,4.9-.86*sin(pi*t)+j*2.93)
 cable([chain(i/40) for i in range(41)],.013,ink)
 for i in range(18):
  x,y,z=chain((i+.3)/18)
  pipe((x,y,z),(x,y,z-.097),.023,ink)
  ball(x,y,z-.15,.051,.051,.074,'ffcd79:lamp5.4')
col('45  Daily specials')
x=1.076;y=1.378
for i in [-1,1]:
 box(x+i*.417,y,.666,.078,.084,1.33,'8f532a:timber',.013)
 pipe((x+i*.417,y,1.31),(x+i*.417,y+.69,0),.039,'874420:timber')
box(x,y,.766,.842,.067,1.029,'213737:paint',.016)
for z in [.231,1.29]:box(x,y-.026,z,.963,.104,.088,'a15c31:wood',.018)
text(x,y-.045,1.057,'FRESH',.584,'fff4c9:lamp.29')
text(x,y-.045,.839,'PANDESAL',.695,'ffca68:lamp.38')
for i in [-1,0,1]:
 ball(x+.16*i,y-.05,.529,.093,.027,.064,'ecb566')
 for j in [-1,1]:pipe((x+.16*i+.031*j-.015,y-.079,.523),(x+.16*i+.031*j+.011,y-.079,.576),.009,'fff4bc')
col('48  Patio planters')
pot(1.94,1.03,0,.31,.44);pot(-1.24,.82,0,.244,.376);pot(-1.61,2.68,0,.31,.48);pot(-1.55,-1.38,0,.38,.463)
pot(1.214,-1.18,0,.251,.331,False)
hero('Maya-Delighted',-.26,.256,2.98)
# Bake only the sign outlines. No font dependency in the saved file.
for ob in list(s.objects):
 if ob.type=='FONT':
  b.context.view_layer.objects.active=ob
  ob.select_set(True)
  b.ops.object.convert(target='MESH')
  ob.select_set(False)
b.data.fonts.remove(font)
