from pathlib import Path
here=Path(__file__).resolve().parent
base=(here.parent/'render.py').read_text().split('exec(src)')[0]
exec(base.replace('here.parents[1]','here.parents[2]').replace('here/(n+', 'here.parent/(n+').replace('Lubang.blend','Wharf.blend').replace('from shots import starts','starts=[0,1.2,2.067,2.7,3.7,4.633,5.6]').replace('range(1,1081)','range(1,241)').replace('(f-1)/24','(f-1)/30').replace('1-abs(t-starts[i])/.157','1-abs(t-starts[i])/.104').replace('i in [1,2,3,6,7,10,14,15,17,22]','i in [2,3,4]').replace('i in [4,5,8,9,11,12,13,16,18,20,21]','i in [1,5]').replace('(.32*amt','(.18*amt').replace('(0,.172*amt)','(.025*amt,.057*amt)'))
src=src.replace('vec3(.976,.966,.979),vec3(.823,.787,.862)','c*vec3(1.,1.02,1.06),c*vec3(.735,.65,.68)').replace('col-=.059','col-=.033').replace('col+=.014*dust','col+=.01*dust')
src=src.replace('if(type!=5.){\n  col+=vec3(.95','if(type>4. && type!=5.){\n  col+=vec3(.95').replace('3.4,abs(dist-focus))*1.78','4.7,abs(dist-focus))*2.05')
src=src.replace('typ=5 if','typ=14 if "deck" in c else 5 if').replace('uniform float seconds;', '''uniform sampler2D ocean,deck,relief,mirror;
uniform mat4 mp;
uniform float seconds;
vec3 skyRay(vec3 D){
 vec3 u=normalize(D);
 vec2 st=vec2(.531+atan(u.x,u.y)/6.283185,.5-asin(clamp(u.z,-1.,1.))/3.14159);
 return texture(ocean,st).rgb;
}
''')
src=src.replace('def setup(w,h):','''
for i,n in enumerate(['secluded_beach','deck_diff','deck_nor_gl']):
 pic=Image.open(here/(n+'.jpg')).convert('RGB')
 tx=ctx.texture(pic.size,3,pic.tobytes());tx.build_mipmaps();tx.use(i+6);maps.append(tx);pr[['ocean','deck','relief'][i]]=i+6
reflect=ctx.texture((512,768),3);reflect.repeat_x=reflect.repeat_y=False
pool=ctx.framebuffer([reflect],ctx.depth_renderbuffer((512,768)))
pr['mirror']=9
def setup(w,h):''')
src=src.replace('if(phase==2){pixel','if(phase==3 && (P.z<-.812||type==10.))discard; if(phase==2){pixel')
src=src[:src.index(' if(type==10.){')]+'''
 if(type==5.)col=skyRay(-v);
 if(type==14.){
  vec2 coord=P.xy*vec2(.286,.409);
  vec3 grain=texture(deck,coord).rgb;
  vec3 dn=texture(relief,coord).rgb*2.-1.;
  col=(grain*vec3(1.26,1.28,1.24)+.015)*diffuse*(1.+dot(dn.xy,vec2(-.39,.46)));
 }
 if(type==10.){
  vec2 pt=P.xy;float t=seconds;
  vec2 shift=vec2(t*.039,t*.12);
  vec2 wave=vec2(mottling(pt*vec2(.58,1.7)+shift),mottling(pt*vec2(1.2,3.6)-shift));
  wave+=.6*vec2(dust(pt*vec2(2.,6.)-shift*2.),dust(pt*vec2(3.,9.)+shift*3.));
  wave+=.51*vec2(sin(pt.x*3.+t*1.6),cos(pt.y*7.+pt.x*1.7-t*2.));
  vec3 wn=normalize(vec3(wave*.139,1.));
  vec3 ray=reflect(-v,wn);
  vec4 proj=mp*vec4(P,1.);
  vec2 coord=proj.xy/proj.w*.5+.5+wave*.034;
  vec3 shine=texture(mirror,coord).rgb;
  float f=pow(1.-max(0.,dot(v,wn)),3.);
  vec3 water=mix(vec3(.038,.22,.239),vec3(.14,.48,.46),clamp(.46+wave.y*.32+.32*mottling(pt*.12),0.,1.));
  vec2 pos=pt-vec2(.41,7.38);
  pos=mat2(.977,.208,-.208,.977)*pos;
  float hull=smoothstep(.18,.83,abs(pos.y)+.082*pos.x*pos.x);
  water*=.56+.44*hull;
  col=mix(water,mix(shine,skyRay(ray),.14),.22+.68*f);
  col+=vec3(1.,.91,.76)*1.23*pow(max(dot(ray,normalize(vec3(.14,1.,.57))),0.),240.);
  col=mix(col,skyRay(-v),smoothstep(8.,27.,P.y));
 }
''' +src[src.index(' if(type==8.)col*=.886'):]
src=src.replace(" put('VP',proj@m);pr['eye']=eye;shad.use(1);pr['phase']=0;va.render()", """ flip=Matrix.Diagonal((1.,1.,-1.,1.));flip[2][3]=-1.63
 mirrorproj=proj@m@flip
 put('mp',mirrorproj);shad.use(1)
 pool.use();pool.clear(.56,.71,.78);put('VP',mirrorproj);pr['eye']=flip@eye;pr['phase']=3;va.render()
 screen.use();reflect.use(9);put('VP',proj@m);pr['eye']=eye;pr['phase']=0;va.render()""")
src=src.replace('abs(dist-focus))*2.05','abs(dist-focus))*1.46').replace('.1875,.1875,-.078','.109,.109,-.061').replace('(-5.2,-3.9,9.3),(0,0,1.5)','(-7.,-2.,12.),(0,3.25,.3)')
src=src.replace("if(phase==2){pixel","if(type==5.){pixel=vec4(skyRay(P-eye),1.);return;} if(phase==2){pixel").replace("if(type==14.){","if(type==14.){").replace("vec3 grain=texture(deck,coord).rgb;","vec3 grain=texture(deck,coord).rgb;").replace("1.28,1.24","1.22,1.13")
if 'boat' in __import__('sys').argv:
 src=src[:src.index('if cast:\n setup')]+'''
setup(450,800)
for j,(e,a,h) in enumerate([((-4.82,4.37,2.68),(-.6,7.55,-.16),8.67),((-5.6,4.88,1.77),(-.69,7.63,-.21),7.88),((-.5,4.39,2.37),(-.1,7.54,-.31),11.4)]):
 render(12,(e,a,h)).save('/tmp/inspect%d.jpg'%j,quality=96)
'''
src=src.replace('uniform float seconds;', 'uniform vec3 heel0,heel1,heel2,heel3; uniform float seconds;').replace(" pr['seconds']=", """ for k,o in enumerate(boots):
  pr['heel'+str(k)]=o.matrix_world.translation
 pr['seconds']=""").replace('G=Geometry()',"""G=Geometry()
boots=[o for o in s.objects if o.name.startswith('Sandals')]""")
src=src.replace('if(type==14.){','''if(type==14.){''').replace('*.034;','*.029;').replace('smoothstep(8.,27.,P.y)','smoothstep(9.5,19.5,length(P.xy-eye.xy))')
src=src.replace(' pixel=vec4(col,1.);','''
 if(type==14.){
  vec3 feet[4]=vec3[4](heel0,heel1,heel2,heel3);
  for(int j=0;j<4;j++){
   vec3 delta=feet[j]-P;
   float q=length(delta*vec3(4.6,7.,4.));
   col*=1.-.77*exp(-q*q)-.14*exp(-q*.38);
  }
 }
 pixel=vec4(col,1.);''')
src=src.replace('vec3 c=textureLod(img,uv,bl).rgb;', '''
 vec3 c=textureLod(img,uv,bl).rgb;
 vec2 px=1./vec2(textureSize(img,0));
 vec3 weights=vec3(.3,.59,.11);
 float w=dot(weights,textureLod(img,uv-vec2(px.x,0.),0.).rgb);
 float e=dot(weights,textureLod(img,uv+vec2(px.x,0.),0.).rgb);
 float n=dot(weights,textureLod(img,uv+vec2(0.,px.y),0.).rgb);
 float s=dot(weights,textureLod(img,uv-vec2(0.,px.y),0.).rgb);
 vec2 gradient=vec2(n-s,w-e);
 if(length(gradient)>.14 && bl<.65){
  vec2 off=normalize(gradient)*px*.82;
  c=.42*c+.29*(textureLod(img,uv+off,.03).rgb+textureLod(img,uv-off,.03).rgb);
 }
''')
exec(src)
