src0=(here.parent/"build.py").read_text()
# Reuse props, retaining the original coordinate system.
exec(src0[src0.index("start('Desk')"):src0.index("start('Shore')")])
start('Trail')
box(0,0,-.125,26,27,.242,'946b41:soil')
for i in range(19):
 x=pick([-1,1])*U(2.65,6.4);y=U(-.7,9);w=U(.081,.433)
 pipe((x,y,-.12),(x+.28,y+.19,10),w,'503a2a:timber',w*.48,11)
 for j in range(5):
  a=tau*j/5
  pipe((x,y,.96),(x+2.7*w*cos(a),y+2.7*w*sin(a),-.06),w*.43,'503a2a:timber',.076,7)
for x,y in [(-2.33,-.48),(2.52,.45),(-2,3.5),(2.6,4.1),(.84,7.66),(-.71,6.9)]:
 for k in range(12):frond((x,y,.005),k*2.4,U(.71,1.45),U(.088,.22),U(1.15,2.1),pick(leafs[:4]),False)
for i in range(310):
 x=U(-4.3,4.3);y=U(-3,7);h=U(.037,.37)
 if abs(x)<1.8 and y<3.8:h*=.14
 for k in range(3):
  poly([(x-.024,y,0),(x+.024,y,0),(x+U(-h,h),y+.06,h)],[(0,1,2)],pick(leafs))
for i in range(100):
 x=U(-2.8,2.8);y=U(-2,6)
 ball(x,y,0,.04,.072,.028,pick(['695637','463b26','ad8849']),6)
for x,y in [(-1.91,1.65),(-1.04,2.1),(2,2.6),(-2.08,2.52)]:crate(x,y,.318,1)
# A-frame canvas shelter, guy lines and stacked field boxes.
for d in [-1,1]:
 poly([(0,3.88,2.76),(0,6.55,2.76),(d*1.92,6.55,.034),(d*1.92,3.88,.034)],[(0,1,2,3)],'687146:cloth')
 poly([(0,3.89,2.74),(d*1.93,3.89,.02),(d*.91,3.89,.02)],[(0,1,2)],'9c955f:cloth')
 pipe((0,3.85,2.72),(d*2.14,2.83,.01),.013,'bda270')
pipe((0,3.9,0),(0,3.9,2.84),.035,'6e4930:wood')
poly([(-1.83,6.52,0),(1.83,6.52,0),(0,6.52,2.75)],[(0,1,2)],'393328')
finish('Trail')
start('Station')
for i in range(32):box(0,-3.2+i*.225,-.085,12,.221,.164,'886135:deck',.004)
for x in [-4.2,4.2]:
 for j in range(20):box(x,.74,.113+j*.224,.117,6.78,.218,pick(wood))
for j in range(19):
 for x,w in [(0,3.85),(-3.08,2.3),(3.08,2.3)]:
  if x and 5<j<14:continue
  box(x,3.76,.113+j*.224,w,.148,.222,pick(wood))
for x in [-4.1,-1.93,1.93,4.1]:
 box(x,3.55,2.21,.19,.21,4.5,'4c291b:timber',.014)
for x in [-2.95,2.95]:
 for j in range(-4,5):box(x+j*.218,3.54,2.248,.023,.05,1.86,'4e3121:wood')
 for j in range(8):box(x,3.55,1.412+j*.228,2.13,.05,.029,'50321f:wood')
for j in range(18):
 box(0,3.755,4.35+j*.22,9,.18,.218,pick(wood))
for z in [3.72,4.49,5.43]:
 box(0,3.41,z,8.64,.34,.17,'472819:timber',.014)
for x in [-3.8,-2.,0.,2.,3.8]:
 pipe((x,3.31,3.74),(x+1.2,3.31,5.42),.095,'432717:timber',n=7)
for h in [.65,1.57,2.45,3.37]:
 box(0,3.24,h,3.74,.64,.086,'513325:wood',.01)
 if h<3:
  for j in range(30):
   x=-1.71+j*.117;z=U(.43,.79)
   box(x,3.24,h+.048+z/2,.114,.47,z,pick(['35393c','714639','623427','a18756','375651','494124']),.006)
   box(x,2.998,h+.17,.079,.014,.108,ivory)
for x in [-2.07,2.07]:
 pipe((x,2.11,3.98),(x,2.11,2.94),.014,dark)
 pipe((x,2.11,2.96),(x,2.11,2.71),.075,'27423c:metal',.34)
 ball(x,2.11,2.698,.115,.115,.156,'ffd874:lamp2')
 crate(x,2.02,.318,1.13)
finish('Station')
start('Folder')
box(0,0,0,1.74,1.12,.04,'624229',.014)
for x in [-.405,.405]:box(x,0,.031,.775,1.025,.018,'e6d5af')
label(-.41,.39,.046,'ASSIGNMENT',.08)
label(-.41,.24,.046,'HIROO',.109,red)
label(-.41,.108,.046,'ONODA',.13,red)
label(-.41,-.145,.046,'LUBANG ISLAND',.069)
label(-.41,-.31,.046,'DEC 1944',.083)
for y in [.32,-.036,-.38]:box(-.405,y,.044,.646,.006,.005,'71371f')
for i in range(11):box(.418,.384-.074*i,.046,.657,.003,.005,'9e9264')
for i in range(9):box(.135+i*.07,0,.046,.003,.81,.005,'9e9264')
# Illustrative coast on the map
coast=[(.097,-.18),(.14,-.051),(.238,-.064),(.347,.09),(.507,.18),(.63,.116),(.674,.056),(.528,-.011),(.31,-.158),(.15,-.235)]
poly([(x,y,.055) for x,y in coast],[tuple(range(len(coast)))],'67816a')
label(.45,-.31,.068,'L U B A N G',.062)
pipe((.504,.117,.05),(.504,.117,.2),.009,dark)
ball(.504,.117,.21,.043,.043,.044,red)
finish('Folder')
start('Receiver')
box(0,0,0,.012,.009,.088,'b12616')
finish('Receiver')
start('Post')
pipe((0,0,-.01),(0,0,2.93),.081,'693919:wood')
box(0,0,2.36,1.87,.14,.56,'3a625d:wood',.014)
label(0,-.078,2.36,'L U B A N G',.214,'ffe5ae',False)
finish('Post')
