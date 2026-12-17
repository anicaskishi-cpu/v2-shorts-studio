from pathlib import Path
here=Path(__file__).resolve().parent
src=(here.parents[1]/'Cutout/source/render.py').read_text()
src=src.replace("root=pathlib.Path(__file__).resolve().parents[1]","root=here").replace('LastSnack.blend','Lubang.blend')
src=src[:src.index('   old.to_mesh_clear()')]+"""   mids=np.empty(len(tri),np.int32);me.loop_triangles.foreach_get('material_index',mids)
   old.to_mesh_clear()
   if not len(tri):continue
   ids=np.zeros(len(vs),'f')
   for m in np.unique(mids):
    c=o.material_slots[m].material.name
    typ=o.get('style',0)
    if 'style' not in o:
     typ=5 if c.startswith('80b8fe') else 2 if 'lamp' in c else 8 if 'wood' in c or 'timber' in c else 10 if 'water' in c else 12 if 'leaf' in c else 6 if 'soil' in c else 4 if 'metal' in c or 'brass' in c else 7
    ids[tri[mids==m].flatten()]=len(self.oo)
    self.oo.append(o);self.mats.append([int(c[i:i+2],16)/255 for i in (0,2,4)]+[o.get('outline',0),typ])
   self.raw.append(np.column_stack((vs,ns,ids)));self.tri.append(tri+offset);offset+=len(vs)
"""+src[src.index('  self.vertices='):]
src=src.replace('ctx.enable(gl.CULL_FACE);ctx.cull_face=\'front\';pr[\'phase\']=1;va.render();ctx.disable(gl.CULL_FACE|gl.DEPTH_TEST)','ctx.disable(gl.DEPTH_TEST)')
from shots import starts
src=src.replace('range(1,313)','range(1,1081)').replace('compress_level=1','compress_level=1').replace('uniform vec3 eye;', 'uniform vec3 eye;uniform float seconds;')
src=src.replace(' put(\'VP\',proj@m);',""" pr['seconds']=(f-1)/24
 put('VP',proj@m);""")
src=src.replace(' pixel=vec4(col,1.);','''
 if(type==10.){
  float wave=mottling(P.xy*vec2(.43,3.4)+seconds*.45)+mottling(P.xy*vec2(1.,7.)-seconds*.4)*.46;
  col=mix(vec3(.055,.297,.436),vec3(.17,.794,.743),.72+wave-.32*sin(P.y*.49));
  col+=vec3(.84,.88,.74)*smoothstep(.18,.37,wave);
  col*=.69+.31*sh;
 }
 if(type==8.)col*=.886+.38*mottling(P.xy*vec2(.58,12.)+P.z*9.);
 if(type==4.)col+=vec3(.98,.81,.44)*pow(h,19.)*.37;
 if(type==12.)col*=.69+.3*sh;
 float warm=seconds>26.99 && seconds<30.21?.49+.47*sin(seconds*5.):seconds>39.7?smoothstep(39.7,44.8,seconds):.07;
 if(type!=5.){
  col+=vec3(.95,.39,.052)*.071/(.127+pow(abs(P.x)-1.23,2.)+pow(P.y-.36,2.)+pow(P.z-1.,2.));
  col=mix(col,vec3(.84,.84,.69),smoothstep(3.,21.,distance(eye,P))*.41);
 }
 col=mix(col,col*vec3(1.16,.68,.52)+vec3(.11,.005,.04),warm);
 pixel=vec4(col,1.);'''.replace('float warm=', 'float sunfade=').replace(',warm);',',sunfade);').replace('pow(abs(P.x)-1.23,2.)','pow(abs(abs(P.x)-1.23),2.)').replace('pow(P.y-.36,2.)','pow(abs(P.y-.36),2.)').replace('pow(P.z-1.,2.)','pow(abs(P.z-1.),2.)'))
src=src.replace('uniform float focus;', 'uniform float focus;uniform vec2 whip;').replace('6.8,abs(dist-focus))*1.34','3.4,abs(dist-focus))*1.78').replace('float dist=.1/(1.-z*(1.-.1/150.))','float dist=.025/(1.-z*(1.-.025/150.))')
src=src.replace(' vec3 glow=vec3(0.);','''
 if(length(whip)>.001){
 vec2 d=(uv-.5)*whip.x+vec2(whip.y,-.14*whip.y);
 c=vec3(0.);
 for(int i=-7;i<=7;i++)c+=textureLod(img,clamp(uv+d*float(i)/7.,.002,.998),1.).rgb/15.;
 }
 vec3 glow=vec3(0.);''').replace(' quad.render(vertices=3)',""" t=(f-1)/24
 i=min(range(1,len(starts)-1),key=lambda k:abs(t-starts[k]))
 amt=max(0,1-abs(t-starts[i])/.157)**1.4
 pp['whip']=(.32*amt,0) if i in [1,2,3,6,7,10,14,15,17,22] else (0,.172*amt) if i in [4,5,8,9,11,12,13,16,18,20,21] else (0,0)
 quad.render(vertices=3)""")
src=src.replace('i<4;i++','i<2;i++').replace('c+=glow*.009;', 'c+=glow*.023;c=(c-.42)*1.025+.39;')
src=src.replace('uniform float seconds;', 'uniform float seconds;uniform sampler2D plank,earth;').replace('def setup(w,h):','''
maps=[]
for i,n in enumerate(['planks_brown_10','forest_ground_04']):
 tx=ctx.texture((1024,1024),3,Image.open(here/(n+'.jpg')).convert('RGB').tobytes());tx.build_mipmaps();tx.use(i+4);maps.append(tx);pr[['plank','earth'][i]]=i+4
def setup(w,h):''')
src=src.replace(' if(type==10.)','''
 if(type==8.){
  vec2 q=abs(n.z)>.6?P.xy*vec2(.61,.82):vec2(P.z,P.x+P.y)*.62;
  col*=.48+texture(plank,q).rgb*1.34;
 }
 if(type==6.)col*=.62+texture(earth,P.xy*.454).rgb*1.32;
 if(type==4.)col=mix(col,c*diffuse,.44)+.091*mottling(P.xz*vec2(4.,7.)+P.y*6.);
 if(type==10.)''')
src=src.replace('uniform vec2 whip;', 'uniform vec2 whip;uniform float tFilm;').replace(" pp['whip']=", " pp['tFilm']=t\n pp['whip']=")
src=src.replace(' pix=vec4(c,1.);','''
 if(tFilm>27.03 && tFilm<28.61){
  float rain=smoothstep(27.03,27.46,tFilm)*(1.-smoothstep(28.15,28.61,tFilm));
  vec3 moon=vec3(.117,.241,.377)*dot(c,vec3(.43,.91,.57))+.08*c;
  for(int k=0;k<3;k++){
   vec2 xy=vec2(uv.x-uv.y*.25,uv.y+tFilm*(1.14+float(k)*.74))*vec2(90.+27.*float(k),6.7);
   float g=fract(sin(dot(floor(xy),vec2(63.412,27.124)))*1295.);
   float stripe=max(0.,1.-abs(fract(xy.x)-.5)*7.);
   moon+=vec3(.19,.24,.26)*stripe*step(.76,g)*sin(fract(xy.y)*3.14);
  }
  c=mix(c,moon,rain);
 }
 pix=vec4(c,1.);
''')
exec(src)
