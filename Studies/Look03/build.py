from pathlib import Path
here=Path(__file__).resolve().parent
base=here.parents[1]
ep=(base/'Episodes/02-Salo/animate.py').read_text()
exec(ep.split('# Bring in')[0])
lib=base/'Locations/source'
a=(lib/'build.py').read_text()
env=dict(b=b,s=s,here=here)
exec(a[:a.index('root=')]+'''town=False
random.seed(104)
U=random.uniform
pick=random.choice
'''+a[a.index('def col('):a.index('def camera(')],env)
g=(lib/'gate.py').read_text()
g=g[:g.index('for j in range(12):tree')]+g[g.index("col('20"):g.index("col('30")]+g[g.index("col('44"):g.index('cask(1.39')]
exec(g.replace("sun((7,-4,6)","col('Atmosphere');sky();sun((-4,-3,6)").replace('1.78;Y','1.06;Y')+'''
col('31  Setts')
box(0,2,-.122,46,40,.24,'cfa980:paving')
cask(-2,1.66,1.48);cask(-1.45,2.65,1.21);cask(-2.64,.65,1.04)
cask(3.84,1.43,1.76);cask(3.34,2.45,1.46);cask(4.24,.26,1.17)
cask(-2.65,-2,1.2);cask(4.69,-2.1,1.31)
col('33  Portcullis')
for j in range(17):
 x=1.06+(j-8)*.219
 box(x,6.64,2.15,.209,.16,4.3,pick(['593421:timber','683d28:timber','472a24:timber']),.009)
for z in (.29,1.85,3.04):
 box(1.06,6.53,z,3.78,.08,.145,'312227:metal',.012)
 for j in range(15):ball(1.06+(j-7)*.24,6.48,z,.03,.03,.03,'b88144:brass')
for x in (-1.08,3.2):
 pipe((x,5.24,1.75),(x,4.72,2.5),.06,'342224:metal')
 pipe((x,4.72,2.41),(x,4.72,2.56),.08,'41261a:metal',.18)
 ball(x,4.72,2.72,.109,.11,.26,'ffcc60:lamp5')
 lamp(x,4.48,2.75,130)
flush()
''',env)
# Box projected stone in Blender. The realtime pass uses the paired normal maps.
for code,m in env['mats'].items():
 if not code.endswith((':rock',':paving')):continue
 floor='paving' in code
 t=m.node_tree;N=t.nodes.new;L=t.links.new;bs=t.nodes['Principled BSDF']
 tex=N('ShaderNodeTexImage');tex.projection='BOX';tex.projection_blend=.1
 tex.image=b.data.images.load(str(here/('cobblestone_floor_03_diff.jpg' if floor else 'rustic_stone_wall_diff.jpg')),check_existing=True)
 if not tex.image.packed_file:tex.image.pack()
 pos=N('ShaderNodeNewGeometry');v=N('ShaderNodeVectorMath');v.operation='SCALE';v.inputs[3].default_value=.22 if floor else .31
 L(pos.outputs[0],v.inputs[0]);L(v.outputs[0],tex.inputs[0]);L(tex.outputs[0],bs.inputs['Base Color'])
 bump=N('ShaderNodeBump');bump.inputs['Distance'].default_value=.055;L(tex.outputs[0],bump.inputs['Height']);L(bump.outputs[0],bs.inputs['Normal'])
paper='edbe93'
orig=newHair
def newHair(o,n):
 if n!=1:return orig(o,n)
 cut(o,[(-445,153),(-399,366),(-207,493),(78,510),(352,407),(439,153),(0,201)],6,'9096ab',22)
 cut(o,[(-455,153),(-445,245),(0,286),(448,246),(457,151),(0,185)],9,'d6ccbc',17)
 for x in (-370,-207,0,207,370):disc(o,x,229-x*x*.0002,22,21,14,'402e28');disc(o,x,234-x*x*.0002,16,15,15,'efb954')
 cut(o,[(-54,285),(-166,605),(-57,695),(102,636),(32,297)],11,'284aa6',17)
 pen(o,[(-15,301),(-45,534),(-70,627)],15,19,'7eabff')
def kit(A):
 t=A.torso
 for j in (-1,1):
  ball(t,(j*.29,-.04,.864),(.154,.118,.119),'abb0bd',.013,4,'Pauldrons')
  ball(t,(j*.32,-.153,.87),.035,'e9ae47',0,4)
 cut(t,[(-331,12),(-233,905),(237,905),(324,10),(0,-25)],29,'355bc0',23,14,'Surcoat',9)
 star(t,0,641,142,36,'fff1ce',8)
 pen(t,[(-293,292),(0,266),(291,292)],38,79,'3e2621')
 disc(t,0,266,61,60,39,'edb252')
 pen(t,[(-309,61),(0,26),(309,61)],38,36,'f1e8d7')
forold=ep[ep.index('def ease'):].replace('M,N,G=actors','M,N,G=actors;kit(N)').replace(' actors.append(ac)',' actors.append(ac)')
forold=forold.replace('actors.append(ac)','''actors.append(ac)
 for j in range(2):
  ball(ac.legs[j][3],((2*j-1)*.042,-.018,.046),(.108,.091,.081),'573627',.01,0,'Boot')
  ball(ac.arms[j][3],(0,-.012,0),.073,'d49c70',.01,0,'Glove')''')
forold=forold[:forold.index(' if f<15:')]+''' if f<37:
  a=1-(1-w(f,1,36))**1.45
  eye=(3.46-3.98*a,-14+10.28*a,7.5-6.02*a);t=(.93-1.65*a,3.6-3.6*a,4.47-2.49*a);size=14.7-11.28*a;r=-5*(1-a)+4*sin(a*pi)
'''+forold[forold.index(' elif f<68:'):]
forold=forold.replace("gx=4.44-4.27*t","gx=4.44-4.27*t+2*(1-w(f,126,175))").replace("Bun macro","Gate reveal").replace("Crane dive","Crane dive")
exec(forold.replace("save('Salo.blend')","save('Courtyard.blend')"))
