from pathlib import Path
here=Path(__file__).resolve().parent
src=(here.parents[1]/'Cutout/source/render.py').read_text()
src=src.replace("root=pathlib.Path(__file__).resolve().parents[1]","root=here").replace('LastSnack.blend','Courtyard.blend')
src=src[:src.index('   old.to_mesh_clear()')]+"""   mids=np.empty(len(tri),np.int32);me.loop_triangles.foreach_get('material_index',mids)
   old.to_mesh_clear()
   if not len(tri):continue
   ids=np.zeros(len(vs),'f')
   for m in np.unique(mids):
    c=o.material_slots[m].material.name
    typ=o.get('style',0)
    if 'style' not in o:
     typ=5 if c.startswith('80b8fe') else 2 if 'lamp' in c else 8 if 'wood' in c or 'timber' in c else 10 if "rock" in c else 6 if "paving" in c else 4 if 'glass' in c or 'brass' in c else 7
    ids[tri[mids==m].flatten()]=len(self.oo)
    self.oo.append(o);self.mats.append([int(c[i:i+2],16)/255 for i in (0,2,4)]+[o.get('outline',0),typ])
   self.raw.append(np.column_stack((vs,ns,ids)));self.tri.append(tri+offset);offset+=len(vs)
"""+src[src.index('  self.vertices='):]
src=src.replace('ctx.enable(gl.CULL_FACE);ctx.cull_face=\'front\';pr[\'phase\']=1;va.render();ctx.disable(gl.CULL_FACE|gl.DEPTH_TEST)','ctx.disable(gl.DEPTH_TEST)')
src=src.replace('vec3 col=c*diffuse;', '''vec3 col=c*diffuse;
 if(false && P.y>2.9 && P.y<3.86 && P.z<2.7)col+=vec3(.28,.116,.023)*max(0.,1.-abs(P.z-1.7))*.65;
 if(type==0.)col+=vec3(.21,.07,.014)*max(n.z,0.);
''').replace('col*=1.-.51*exp','col*=1.-.0*exp').replace('-.56*exp','-.0*exp')
src=src.replace('uniform float focus;','uniform float focus;uniform float streak;').replace('vec3 glow=vec3(0.);','''if(streak!=0.){
  c=vec3(0.);
  for(int j=-9;j<=9;j++)c+=textureLod(img,uv+vec2(float(j)*streak/9.,0.),1.1).rgb/19.;
 }
 vec3 glow=vec3(0.);''').replace(' quad.render(vertices=3)',""" pp['streak']=max(0,1-abs(f-54)/4,1-abs(f-228)/4)*.124
 quad.render(vertices=3)""")
src=src.replace('*.74);','*.53);').replace('6.8,abs(dist-focus))*1.34','5.8,abs(dist-focus))*1.05')
src=src.replace('uniform float streak;', 'uniform float streak; uniform float frame;').replace(" pp['streak']=", " pp['frame']=float(f)\n pp['streak']=")
src=src.replace(' pix=vec4(c,1.);','''
 vec2 dp=uv-vec2(.5,.5);
 float rad=length(dp*vec2(.72,1.));
 float ang=atan(dp.y,dp.x);
 float k=fract(sin(floor(ang*19.)+floor(frame*.5))*317.6);
 float reach=smoothstep(.215+.205*k,.49,rad);
 float blade=smoothstep(.19,.005,abs(fract(ang*19.)-.51));
 float run=max(max(0.,1.-abs(frame-134.)/13.),max(0.,1.-abs(frame-191.)/9.));
 run=max(run,max(0.,1.-abs(frame-201.)/6.));
 c=mix(c,vec3(1.,.96,.76),run*reach*blade*.83);
 if(frame==201.)c=mix(c,vec3(1.,.876,.49),.31);
 pix=vec4(c,1.);
'''.replace('smoothstep(.19,.005,abs(fract(ang*19.)-.51))','(1.-smoothstep(.005,.19,abs(fract(ang*19.)-.51)))'))
src=src.replace('uniform vec3 eye;', 'uniform sampler2D stone,sett,stoneN,settN; uniform vec3 eye;')
src=src.replace('def setup(w,h):','''
maps=[]
for i,name in enumerate(['stone','stoneN','sett','settN']):
 p=('rustic_stone_wall' if i<2 else 'cobblestone_floor_03')+('_nor_gl' if i%2 else '_diff')
 texel=ctx.texture((1024,1024),3,Image.open(here/(p+'.jpg')).convert('RGB').transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes())
 texel.build_mipmaps();texel.use(i+4);pr[name]=i+4;maps.append(texel)
def setup(w,h):''')
src=src.replace(' if(type==1.)col=c;', '''
 if(type==10.||type==6.){
  bool flooring=type==6.;
  vec2 hit=flooring?P.xy*.225:(abs(n.z)>.73?P.xy:vec2(P.x+.72*P.y,P.z))*.32;
  vec3 texel=flooring?texture(sett,hit).rgb:texture(stone,hit).rgb;
  vec3 bump=(flooring?texture(settN,hit).rgb:texture(stoneN,hit).rgb)*2.-1.;
  float l=dot(texel,vec3(.33,.5,.17));
  col=(.35*texel+.65*l)*vec3(1.38,1.16,.98)*diffuse*(.97+dot(bump.xy,vec2(-.53,.67)));
  if(!flooring)col*=c*1.52*(.67+.33*smoothstep(0.,1.5,P.z));
  else col*=.96-.46*exp(-length((P.xy-vec2(-.94,0.))*vec2(2.,5.)))-.38*exp(-length((P.xy-vec2(2.32,.15))*vec2(2.,5.)));
 }
 if(type>=6.){
  float dist=length(vec3(abs(P.x-1.06)-2.14,P.y-4.72,P.z-2.72));
  col+=vec3(1.,.45,.12)*.48/(.33+dist*dist*4.);
 }
 if(type==1.)col=c;''').replace('vec3(.976,.966,.979),vec3(.823,.787,.862)','vec3(.99,.813,.626),vec3(.743,.468,.355)').replace('vec3(.19,.49,.86)','vec3(.205,.327,.587)').replace('if(type==2.)col=c*1.111','if(type==2.)col=c*2.35')
src=src.replace(' pix=vec4(c,1.);','''
 float rush=max(0.,1.-abs(frame-22.)/10.)*.12+max(0.,1.-abs(frame-100.)/4.)*.16+max(0.,1.-abs(frame-128.)/4.)*.13;
 if(rush>0.){
  vec3 sum=c;
  for(int i=1;i<=12;i++)sum+=textureLod(img,uv-dp*rush*float(i)/12.,.75).rgb;
  c=sum/13.;
 }
 c=clamp((c-.44)*1.066+.44,0.,1.);
 pix=vec4(c,1.);''')
src=src.replace("vec3(.99,.813,.626),vec3(.743,.468,.355)","vec3(.885,.692,.537),vec3(.65,.414,.303)").replace("vec3(.205,.327,.587)","vec3(.225,.318,.521)").replace("col+=vec3(.07,.087,.142)","col*=.79;col+=vec3(.06,.071,.096)").replace("vec3(1.38,1.16,.98)","vec3(1.29,1.135,1.01)")
src=src.replace(' pix=vec4(c,1.);','''
 if(frame>=122. && frame<=132.){
  float a=frame<=126.?smoothstep(121.,126.,frame):1.-smoothstep(127.,133.,frame);
  vec2 pos=frame<=126.?vec2(.514+.06*(frame-122.),.39+.033*(frame-122.)):vec2(.51,.53);
  vec3 total=vec3(0.);
  for(int j=-7;j<=7;j++){
   float p=clamp(a+float(j)*.015,0.,1.);
   total+=textureLod(img,mix(vec2(.5),pos,p)+dp*pow(.087,p),p*2.25).rgb/15.;
  }
  c=mix(c,total,smoothstep(.0,.21,a));
 }
 pix=vec4(c,1.);''')
if 'poster' in __import__('sys').argv:
 src=src[:src.index('if cast:\n setup')]+"""
setup(1080,1920)
render(1,((1.42,-8.4,1.35),(.675,.28,2.35),9.37)).save(here/'Gate.png')
"""
exec(src)
