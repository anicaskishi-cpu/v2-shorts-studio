import bpy as b,moderngl as gl,numpy as np,sys,os
from PIL import Image
from mathutils import Vector,Matrix
b.ops.wm.open_mainfile(filepath=os.path.abspath('Bolo.blend'));s=b.context.scene;c=s.camera
ctx=gl.create_standalone_context(backend='egl');ctx.enable(gl.DEPTH_TEST)
p=ctx.program(vertex_shader="""#version 330
in vec3 pos,nor,col;in float kind;uniform mat4 M,C,L;
out vec3 P,N,B,S,Q;flat out int k;out vec2 uv;
void main(){Q=pos;uv=pos.xy/1.96+.5;P=(M*vec4(pos,1)).xyz;N=mat3(transpose(inverse(M)))*nor;B=col;k=int(kind);S=(L*vec4(P,1)).xyz*.5+.5;gl_Position=C*vec4(P,1);}
""",fragment_shader="""#version 330
in vec3 P,N,B,S,Q;flat in int k;in vec2 uv;out vec4 color;uniform sampler2D tex,soil,shadowMap,bg;uniform vec3 eye;uniform bool depth;
void main(){
 vec4 a=vec4(1);if(k==1){a=texture(tex,uv);if(a.a<.5)discard;}
 if(depth){color=vec4(1);return;}
 if(k==6){color=vec4(mix(textureLod(bg,vec2(.38+P.x*.017,.54-P.z*.028),2.).rgb*vec3(.66,.92,.72),vec3(.28,.6,.57),.43),1);return;}
 vec3 n=normalize(N),v=normalize(eye-P),l=normalize(vec3(-.65,-.76,1.15));if(dot(n,v)<0.)n=-n;
 float sh=0.;
 for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)sh+=step(S.z-.00065,texture(shadowMap,S.xy+vec2(x,y)*.00034).r)/9.;
 float sun=sh*max(0.,dot(l,n)),spec=pow(max(dot(n,normalize(l+v)),0.),32.);
 vec3 base=B;
 if(k==2)base=pow(texture(soil,P.xy*.39).rgb,vec3(2.2))*vec3(1.55,1.29,1.1);
 if(k==3){base*=vec3(.65,1.,1.36)*(.95+.05*cos(82.*P.z+P.x*14.));sun+=.43*sh;}
 if(k==4){base*=vec3(.74,1.14,1.);sun+=.12;}
 vec3 rgb=base*(vec3(.32,.52,.81)*(.73+.36*n.z)+vec3(1.52,1.24,.75)*sun)+vec3(1.,.9,.66)*spec*(.12+.86*sun)*(k==2?.03:.41);
 if(k==5)rgb=vec3(.055,.115,.185)+vec3(.99,.65,.51)*smoothstep(-.14,.22,reflect(-v,n).z)+vec3(.35);
 vec3 R=reflect(-v,n);
 float band=sin(Q.x*23.+R.z*5.+R.x*2.5);
 float scratch=sin(2530.*(Q.z+.43*Q.x)+4.*sin(Q.x*32.));
 if(k==5||k==7){
 float e=.17+.105*band+.33*pow(max(0.,band),7.)+.18*smoothstep(-.07,.14,R.z)+.026*scratch;
 if(k==7)e=.64+.23*cos(19.*Q.x+R.x*3.)+.09*scratch;
 rgb=vec3(.79,.91,1.)*e+vec3(.09,.052,.019)*max(0.,-R.z);}
 if(k==8)rgb*=.78+.21*sin((Q.z+.39*Q.x)*1150.+sin(Q.x*80.)*2.)+.12*sin(1880.*Q.z+741.*Q.x);
 if(k==9)rgb=vec3(.96,.49,.105)*(.22+1.2*pow(abs(R.y),5.)+.25*sun)+.15*spec;
 if(k==1)rgb=pow(a.rgb,vec3(2.2))*vec3(.99,.96,1.);
 float ao=1.-.48*exp(-14.*max(P.z,0.));if(k==2)ao=1.-.63*exp(-13.*length(P.xy-vec2(-.23,-.65)))-.56*exp(-6.*length(P.xy-vec2(-.39,-.2)));
 rgb*=ao;rgb=mix(rgb,vec3(.22,.51,.49),.25*smoothstep(.75,9.,P.y));
 rgb=pow(max(rgb,vec3(0.)),vec3(.465));color=vec4(clamp((rgb-.38)*1.09+.38,0.,1.),1);
}""")
for i,(name,path) in enumerate([('tex','Focus.png'),('soil','forest_ground_04.jpg')]):
 im=Image.open(path).convert('RGBA').transpose(Image.Transpose.FLIP_TOP_BOTTOM);tex=ctx.texture(im.size,4,im.tobytes());tex.build_mipmaps();tex.use(i);p[name]=i
def arr(x,k,n):
 a=np.empty(len(x)*n,'f' if n==3 else 'i');x.foreach_get(k,a);return a.reshape(-1,n)
def vao(a):return ctx.vertex_array(p,[(ctx.buffer(a.astype('f').tobytes()),'3f 3f 3f 1f','pos','nor','col','kind')])
static=[];dyn=[]
for o in s.objects:
 if o.type!='MESH' or o.hide_render:continue
 m=o.active_material;d=o.data;k={'Jose':1,'Soil':2,'Leaf':3,'Saba':4,'Carbon':5,'Hone':7,'Kamagong':8,'Tanso':9}.get(m.name.split('.')[0],0)
 xyz=arr(d.vertices,'co',3);nn=arr(d.vertices,'normal',3);idx=np.empty(3*len(d.loop_triangles),'i');d.loop_triangles.foreach_get('vertices',idx)
 if not o.animation_data:
  M=np.array(o.matrix_world);xyz=xyz@M[:3,:3].T+M[:3,3];nn=nn@np.linalg.inv(M[:3,:3])
 a=np.column_stack((xyz,nn,np.tile([*m.node_tree.nodes['Principled BSDF'].inputs[0].default_value[:3],k],(len(xyz),1))))[idx]
 if o.animation_data:dyn.append((o,vao(a)))
 else:static.append(a)
for j in range(5):
 a=np.concatenate([x for x in static if x[0,9]==3 or x[0,9]==0]);a[:,1]+=6+j*3;a[:,0]+=(-1)**j*1.25;a[:,2]*=1.22;static.append(a);break
a=np.zeros((6,10));a[:,:3]=[(-42,12,-4),(42,12,-4),(42,12,22),(-42,12,-4),(42,12,22),(-42,12,22)];a[:,9]=6;static.append(a)
im=Image.open("trail.jpg").convert("RGB");bg=ctx.texture(im.size,3,im.tobytes());bg.build_mipmaps();bg.use(3);p["bg"]=3
dyn.append((None,vao(np.concatenate(static))))
def put(n,m):p[n].write(np.array(m,'f').T.tobytes())
L=Matrix.Diagonal((.32,.32,-.093,1))@Vector((-.65,-.76,1.15)).to_track_quat('Z','Y').to_matrix().to_4x4().inverted()@Matrix.Translation((0,0,-1.3));put('L',L)
z=ctx.depth_texture((3072,3072));z.compare_func='';shadow=ctx.framebuffer(depth_attachment=z);p['shadowMap']=2
w=1620;h=2880;out=ctx.simple_framebuffer((w,h));dg=b.context.evaluated_depsgraph_get()
for i in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,181)):
 s.frame_set(i);p['eye']=tuple(c.location)
 for depth in [True,False]:
  if depth:shadow.use();tex.use(2);put('C',L)
  else:out.use();z.use(2);put('C',c.calc_matrix_camera(dg,x=w,y=h)@c.matrix_world.inverted())
  ctx.clear(.53,.84,.96);p['depth']=depth
  for o,g in dyn:put('M',o.matrix_world if o else Matrix.Identity(4));g.render()
 Image.frombytes('RGB',(w,h),out.read()).transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((1080,1920),Image.Resampling.LANCZOS).save('frames/%03d.jpg'%i,quality=96,subsampling=0)
