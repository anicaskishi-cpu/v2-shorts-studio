"""Headless OpenGL renderer for the Blender shot and cast. Render output is RGB."""
import bpy as b,moderngl as gl, numpy as np,sys,os,json,math,pathlib,time,base64
from mathutils import Vector, Matrix
from PIL import Image
root=pathlib.Path(__file__).resolve().parents[1]
cast='cast' in sys.argv
b.ops.wm.open_mainfile(filepath=str(root/('assets/Cast.blend' if cast else 'LastSnack.blend')))
s=b.context.scene
class Geometry:
 def __init__(self):
  dg=b.context.evaluated_depsgraph_get()
  self.oo=[];self.ids=[];self.mats=[];self.raw=[];self.tri=[];self.info=[];cache={};offset=0
  for o in s.objects:
   if o.type not in ('MESH','FONT'):continue
   old=o.evaluated_get(dg);me=old.to_mesh();me.calc_loop_triangles()
   vs=np.empty((len(me.loops),3),'f');ns=np.empty_like(vs);ix=np.empty(len(vs),np.int32)
   points=np.empty((len(me.vertices),3),'f')
   me.vertices.foreach_get('co',points.ravel());me.loops.foreach_get('vertex_index',ix);vs[:]=points[ix];me.corner_normals.foreach_get('vector',ns.ravel())
   tri=np.empty((len(me.loop_triangles),3),np.int32);me.loop_triangles.foreach_get('loops',tri.ravel())
   old.to_mesh_clear()
   if not len(tri): continue
   c=o.material_slots[0].material.name
   id=len(self.oo)
   m=[int(c[i:i+2],16)/255 for i in (0,2,4)]+[o.get('outline',0),o.get('style',0)]
   self.oo.append(o);self.mats.append(m);self.raw.append(np.column_stack((vs,ns,np.full(len(vs),id,'f'))));self.tri.append(tri+offset)
   top=o
   while top.parent:top=top.parent
   self.info.append((offset,len(vs),len(tri)*3,top.name));offset+=len(vs)
  self.vertices=np.concatenate(self.raw);self.indices=np.concatenate(self.tri)
  print(len(self.oo),'objects',len(self.indices),'triangles')
 def matrices(self):
  return np.asarray([o.matrix_world for o in self.oo],dtype='f')
G=Geometry()
if 'exhibit' in sys.argv:
 exec((root/'source'/'exhibit.py').read_text());sys.exit()
if 'web' in sys.argv:
 import gzip
 def encode(m):return base64.b64encode(m.tobytes()).decode()
 F=[m for m in s.timeline_markers]
 frames=[]
 for m in sorted(F,key=lambda m:m.frame):
  s.frame_set(m.frame);frames.append([m.name,encode(G.matrices())])
 data=dict(points=encode(G.vertices),indices=encode(G.indices),objects=G.info,materials=G.mats,poses=frames)
 (root/'assets'/'cast.json').write_text(json.dumps(data,separators=(',',':')))
 sys.exit()
ctx=gl.create_context(standalone=True,backend='egl')
vs='''#version 330
uniform mat4 VP, light;
uniform sampler2D transforms;
uniform int phase;
in vec3 pos,norm;
in float id;
out vec3 N,P,L,c,local;
flat out float type;
void main(){
 local=pos;int i=int(id);
 mat4 M=mat4(texelFetch(transforms,ivec2(0,i),0),texelFetch(transforms,ivec2(1,i),0),texelFetch(transforms,ivec2(2,i),0),texelFetch(transforms,ivec2(3,i),0));
 vec4 info=texelFetch(transforms,ivec2(4,i),0);
 type=texelFetch(transforms,ivec2(5,i),0).r;
 if((phase==1 && info.a<=0.)||dot(M[0].xyz,M[0].xyz)<1e-11||(phase==2 && (type==2.||type==5.))){gl_Position=vec4(2.,2.,2.,1.);return;}
 P=(M*vec4(pos,1.)).xyz;N=normalize(transpose(inverse(mat3(M)))*norm);
 if(phase==1)P+=N*info.a;
 L=(light*vec4(P,1.)).xyz*.5+.5;
 c=info.rgb;
 gl_Position=VP*vec4(P,1.);
}'''
fs='''#version 330
uniform vec3 eye;uniform int phase;
uniform sampler2DShadow depth;
in vec3 P,N,c,L,local;
uniform sampler2D grain;
float dust(vec2 q){return texture(grain,q*.008).r-.5;}
float mottling(vec2 q){return dust(q)*.65+dust(q*3.777)*.26+dust(q*8.22)*.19;}

flat in float type;out vec4 pixel;
float shadow(){
 if(any(greaterThan(abs(L-.5),vec3(.498))))return 1.;
 float val=0.;
 for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++)val+=texture(depth,L+vec3(float(i)*.00072,float(j)*.00072,-.00105));
 return val/9.;
}
void main(){
 if(phase==2){pixel=vec4(1.);return;}
 if(phase==1){pixel=vec4(.109,.074,.132,1.);return;}
 vec3 n=normalize(N),v=normalize(eye-P);
 if(dot(n,v)<0.)n=-n;
 vec3 key=normalize(vec3(-4.,-3.,6.)),warm=normalize(vec3(-4.,3.,3.)),cool=normalize(vec3(2.,-1.,1.));
 float d=dot(n,key),sh=shadow(),rim=pow(max(0.,1.-dot(n,v)),2.7),h=max(0.,dot(n,normalize(v+key)));
 float side=clamp(n.x*.5+.5,0.,1.);
 vec3 ambient=mix(vec3(.585,.56,.61),vec3(.546,.603,.735),side)+.091*n.z;
 vec3 diffuse=ambient+vec3(.573,.537,.392)*smoothstep(-.18,.805,d)*(.072+.928*sh);
 vec3 col=c*diffuse;
 col+=vec3(.98,.39,.11)*pow(max(0.,dot(warm,n)),3.)*(.045+rim*.29)+vec3(.15,.71,1.)*max(0.,dot(n,cool))*(rim*.16+.041);
 col+=vec3(1.,.89,.62)*pow(h,36.)*(type==4.?.34:.06)*sh;
 vec2 uv=P.xz+P.y*vec2(.381,.892);
 if(type==12.){col*=.86+.135*max(n.z,0.)+.23*mottling(P.xz*2.+P.yz);col+=vec3(.13,.12,.018)*max(n.z,0.);}
 if(type==7.){
  float mark=mottling(uv*.87)*.19+mottling(uv*5.6)*.153;
  col*=.944+mark-.18*(1.-smoothstep(.05,.8,P.z));
  col+=.042*smoothstep(.119,.3,dust(uv*7.1));
 }
 if(type==8.){col*=.961+.14*mottling(uv*vec2(1.4,9.));}
 if(type==4.){col+=vec3(.07,.087,.142)*smoothstep(-.04,.3,n.z);col+=.024*mottling(uv*8.);}
 if(type==6.){
  vec2 ground=P.xy;
  col*=.915+.165*mottling(ground*1.34)+.1*mottling(ground*10.);
  col*=1.-.51*exp(-pow(length((ground-vec2(-.78,-.68))*vec2(1.82,5.)),2.))-.56*exp(-pow(length((ground-vec2(1.05,.15))*vec2(.94,1.97)),2.));
  col*=1.-.15*exp(-abs(ground.y-2.6)*3.);
 }
 if(type==1.)col=c;
 if(type==2.)col=c*1.111;
 if(type==9.)col=c*(.766+.265*smoothstep(-.276,.061,local.x)+.069*mottling(local.xz*6.));
 if(type==3.){
  float sideEdge=smoothstep(.182,.432,-local.x-.54*local.z);
  col=mix(vec3(.976,.966,.979),vec3(.823,.787,.862),sideEdge*.98);
  col-=.059*max(0.,.5-local.x)*smoothstep(.075,.231,local.z);
  col+=.014*dust(local.xz*13.);
 }
 if(type==5.) {
  vec2 sky=vec2(P.x*.73,P.z*1.34);
  float cloud=mottling(sky*.049)+.28*mottling(sky*.127)+.08*mottling(sky*.64);
  col=mix(vec3(.82,.879,.947),vec3(.19,.49,.86),smoothstep(1.,14.,P.z));
  col=mix(col,vec3(1.,.997,.977),.87*smoothstep(-.035,.204,cloud));
 }
 if(type!=5.){
  col=mix(col,vec3(.79,.877,.983),smoothstep(3.,29.,P.y)*.74);
  col=mix(col,vec3(.804,.877,.96),smoothstep(1.3,7.2,P.y)*.088);
 }
 pixel=vec4(col,1.);
}'''
post='''#version 330
uniform sampler2D img;uniform sampler2D zbuf;uniform float focus;
out vec4 pix;in vec2 uv;
void main(){
 float z=texture(zbuf,uv).r;
 float dist=.1/(1.-z*(1.-.1/150.));
 float bl=focus==0.?0.:smoothstep(.34,6.8,abs(dist-focus))*1.34;
 vec3 c=textureLod(img,uv,bl).rgb;
 vec3 glow=vec3(0.);
 for(int i=0;i<4;i++){
  vec2 step1=vec2(1./1080.,1./1920.)*exp2(float(i+3))*.61;
  for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){
   vec3 b=textureLod(img,uv+vec2(x,y)*step1,float(i+3)).rgb;
   glow+=b*max(0.,max(max(b.r,b.g),b.b)-.86);
  }
 }
 c+=glow*.009;
 c+=vec3(1.,.35,.08)*max(0.,uv.y-.47)*pow(1.-uv.x,3.)*.12;
 c*=1.025-.21*dot(uv-.5,uv-.5);
 c+=.017*(fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))-.5);
 pix=vec4(c,1.);
}'''
pr=ctx.program(vertex_shader=vs,fragment_shader=fs)
pp=ctx.program(vertex_shader='''#version 330
out vec2 uv;
void main(){uv=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);gl_Position=vec4(uv*2.-1.,0.,1.);}''',fragment_shader=post)
va=ctx.vertex_array(pr,[(ctx.buffer(G.vertices.tobytes()),'3f 3f 1f','pos','norm','id')],ctx.buffer(G.indices.tobytes()))
quad=ctx.vertex_array(pp,[])
tex=ctx.texture((6,len(G.oo)),4,dtype='f4')
matdata=np.zeros((len(G.oo),6,4),'f');matdata[:,4:,:].reshape(len(G.oo),8)[:,:5]=G.mats
shad=ctx.depth_texture((2048,2048));shad.repeat_x=shad.repeat_y=False
shadowpass=ctx.framebuffer([],shad)
noise=ctx.texture((1024,1024),1,np.random.default_rng(33).integers(0,256,size=(1024,1024),dtype=np.uint8).tobytes())
noise.build_mipmaps();noise.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
def setup(w,h):
 global W,H,screen,out,zbuf,img
 W,H=w,h
 img=ctx.texture((W,H),4,dtype='f2');zbuf=ctx.depth_texture((W,H));zbuf.compare_func=''
 img.repeat_x=img.repeat_y=False
 screen=ctx.framebuffer([img],zbuf);out=ctx.simple_framebuffer((W,H))
def put(name,M):pr[name].write(np.array(M,dtype='f').T.tobytes())
def view(eye,targ):
 return (Matrix.Translation(eye)@(Vector(targ)-Vector(eye)).to_track_quat('-Z','Y').to_matrix().to_4x4()).inverted()
ll=Matrix.Diagonal((.1875,.1875,-.078,1.));ll[2][3]=-.87
light=ll@view((-5.2,-3.9,9.3),(0,0,1.5));put('light',light)
def render(f,custom=None):
 s.frame_set(f);ca=s.camera
 matdata[:,:4]=G.matrices().transpose(0,2,1)
 noise.use(3);pr['grain']=3;tex.write(matdata.tobytes());tex.use(0);pr['transforms']=0;pr['depth']=1
 ctx.enable(gl.DEPTH_TEST);ctx.disable(gl.CULL_FACE)
 shadowpass.use();shadowpass.clear();put('VP',light);pr['phase']=2;va.render()
 screen.use();screen.clear(.94,.895,.816)
 if custom:
  a,t,h=custom;eye=Vector(a);m=view(a,t);d=(eye-Vector(t)).length
  proj=Matrix.Diagonal((2*d*H/(W*h),2*d/h,-1.001334,0.));proj[2][3]=-.2001334;proj[3][2]=-1.
 else:
  eye=ca.location;m=ca.matrix_world.inverted();proj=ca.calc_matrix_camera(b.context.evaluated_depsgraph_get(),x=W,y=H)
 put('VP',proj@m);pr['eye']=eye;shad.use(1);pr['phase']=0;va.render()
 ctx.enable(gl.CULL_FACE);ctx.cull_face='front';pr['phase']=1;va.render();ctx.disable(gl.CULL_FACE|gl.DEPTH_TEST)
 img.build_mipmaps(max_level=6);img.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
 out.use();img.use(0);zbuf.use(1);pp['img']=0;pp['zbuf']=1
 pp['focus']=0 if custom else float(ca['focus'] if 'focus' in ca else 4.)
 quad.render(vertices=3)
 return Image.frombytes('RGB',(W,H),out.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
if cast:
 setup(1600,1200)
 render(1,((0,-7,1.86),(0,0,1.43),3.25)).save(root/'assets'/'Lineup.png')
 setup(420,420)
 for i,q in enumerate(sorted(s.timeline_markers,key=lambda m:m.frame)):
  render(q.frame,((-.76,-4,2.31),(-.76,0,2.33),1.213)).save(root/'assets'/(q.name+'.png'))
else:
 width=int(os.getenv('W','1080'));setup(width,width*16//9)
 folder=pathlib.Path(os.getenv('OUT',root/'frames'));folder.mkdir(exist_ok=True)
 for f in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,313)):
  start=time.time();render(f).save(folder/('%04d.png'%f),compress_level=1)
  if f%12==1 or len(sys.argv)>1:print(f,round(time.time()-start,3),flush=True)
