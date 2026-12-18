from pathlib import Path
import sys,os
home=Path(__file__).resolve().parent
here=home.parent/'Wharf'
kind=sys.argv.pop(1)
code=(here/'render.py').read_text().rsplit('exec(src)',1)[0]
exec(code[code.index('base='):])
src=src.replace("root/('assets/Cast.blend' if cast else 'Wharf.blend')","home/(kind+'.blend')")
src=src[:src.index(' if(length(whip)')]+src[src.index(' vec3 glow=vec3(0.);'):]
src=src[:src.index(' i=min(range(1,len(starts)')]+src[src.index(' quad.render(vertices=3)'):]
src=src.replace('uniform vec2 whip;','').replace('6.8,abs(dist-focus)','7.5,abs(dist-focus)')
src=src.replace('for f in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,241)):', '''for f in (map(int,sys.argv[1:]) if len(sys.argv)>1 else range(1,s.frame_end+1)):''')
src=src.replace("start=time.time();render(f).save(folder/('%04d.png'%f),compress_level=1)","""start=time.time()
  ix=(f+616 if f<=168 else f+125) if kind=='Harbour' else f-1
  render(f).save(folder/('%04d.jpg'%ix),quality=97,subsampling=0)""")
here=home.parent/'Wharf'
if kind=='Island':
 src=src.replace('  render(f).save','  if 294<=ix<377 or 617<=ix<785:continue\n  render(f).save')
 src=src.replace(' for k,o in enumerate(boots):', ''' for k,o in enumerate(boots[:4] if f>900 else boots[4:]):''')
 src=src.replace("boots=[o for o in s.objects if o.name.startswith('Foot contact')]", """boots=sorted([o for o in s.objects if o.name.startswith('Foot contact')],key=lambda o:o.name,reverse=True)""")
 src=src.replace(' pool.use();pool.clear',' if f>900 and (f<1092 or f>1194):pool.use();pool.clear')
 src=src.replace('return texture(ocean,st).rgb;', '''if(seconds<2.86 || (seconds>=26.16 && seconds<30.23))return texture(forest,st).rgb;
 return texture(ocean,st).rgb;''').replace('uniform sampler2D ocean,','uniform sampler2D forest,ocean,')
 src=src.replace('def setup(w,h):',"""forest=ctx.texture((4096,2048),3,Image.open(home/'trail.jpg').convert('RGB').tobytes());forest.build_mipmaps();forest.use(10);pr['forest']=10
def setup(w,h):""")
 src=src.replace('vec3(.95,.39,.052)*.071','vec3(.95,.39,.052)*.046').replace('float sunfade=seconds>26.99 && seconds<30.21?.49+.47*sin(seconds*5.):seconds>39.7?smoothstep(39.7,44.8,seconds):.07;', '''float sunfade=seconds>26.99 && seconds<30.21?.36+.25*sin(seconds*5.):seconds>39.7?.37*smoothstep(39.7,44.8,seconds):.056;''')
 src=src.replace(' t=(f-1)/30\n quad.render', " t=(f-1)/30\n pp['tFilm']=t\n quad.render")
 src=src.replace('if(type==14.){\n  vec3 feet','if(type==14.||type==6.){\n  vec3 feet')
 src=src.replace('smoothstep(.34,4.7,abs(dist-focus))*1.46','smoothstep(.69,5.,abs(dist-focus))*1.15')
exec(src)
