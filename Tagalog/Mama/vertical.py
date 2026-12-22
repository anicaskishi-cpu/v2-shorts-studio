from pathlib import Path
src=Path('film.py').read_text().replace('960,540','1080,1920').replace('960.,540.','1080.,1920.').replace('1.72,0,0,0','3.36,0,0,0').replace('0,3.058,0,0','0,1.89,0,0')
a=src.index(' focus=x');b=src.index(' brown=',a)
src=src[:a]+""" group=both or sc in ['grave','table','wake','cake']
 focus=0 if group else x
 Y=1.44 if group else 1.64+.10*sin(.49*t)
 dist=(5.15 if both else 4.8 if group else 3.45)+.24*cos(t*.62)
 if sc=='grave' and (t<6 or 551<t<579):
  focus=-.23;dist=4.06+.24*cos(.56*t);Y=1.59
 if sc=='table':dist+=max(0,t-595)*.22
 if both:focus=.062*sin(.54*t)
 cam(focus+.45*sin(.4*t),Y+.27+.22*cos(.37*t),dist,focus,Y)
"""+src[b:]
src=src.replace('2,-3.6,22,8','2,-3.6,22,18').replace('2,-3.5,.018,7','2,-3.5,.018,16').replace('40,20,.1','40,36,.1').replace('960x540','1080x1920').replace('-r 12 -i - -vf vflip -threads 3 -preset veryfast -crf 17 -pix_fmt yuv420p /dev/shm/mama.mp4','-r 30 -i - -i Mama-Review.mp4 -map 0:v -map 1:a -c:a copy -vf vflip,ass=vertical.ass,fade=in:d=0.4,fade=out:st=598:d=2 -threads 3 -preset veryfast -crf 19 -maxrate 5200k -bufsize 8000k -pix_fmt yuv420p -movflags +faststart /dev/shm/Mama-Vertical.mp4').replace('range(7200)','range(18000)').replace('scene(i/12)','scene(i/30)')
Path('vertical.ass').write_text(Path('film.ass').read_text().replace('PlayResX: 1280','PlayResX: 1080').replace('PlayResY: 720','PlayResY: 1920').replace('ExtraBold,43','ExtraBold,69').replace('1,3,1,2,32,32,48','1,5,2,2,92,108,347').replace('Sans,26','Sans,39').replace('7,44,44,38','8,48,48,153'))
src=src.replace("2,-2.9,.085,6","2,-2.9,.085,16").replace("2.8,-2.9","2.8,-2.9").replace("1.31;yy=1.73","1.23;yy=1.73")
src=src[:src.index(' if city:')]+Path('setpiece').read_text()+src[src.index(' for j in range(-8,9)'):]
src=src.replace('cube=[]',"""mouth=np.load('mouth.npy')
panel=mesh(grid(lambda x,y:[x-.5,y-.5,0,0,0,1],1,1))
cube=[]""")
src=src.replace('if g==skin:texture(c).use();mode=1',"if g==skin:texture(c).use();mode=2 if len(c)>4 else 1")
src=src.replace('if(mode<-.5)',"""if(mode>2.5){
 vec3 a=texture(tex,U).rgb;
 v=mix(a,a*vec3(.38,.53,.82),night*.64);
 light=1.12;
} else if(mode>.5){
 vec2 f=(U-.5)*vec2(2.64,2.77);
 float key=clamp(.56-.43*f.x+.27*f.y,0.,1.);
 float strip=exp(-160.*pow(abs(f.x-.69+.16*f.y*f.y),2.))*exp(-2.8*f.y*f.y);
 float edge=smoothstep(.57,1.,length(f));
 float glint=exp(-pow(abs(f.x+.46)*6.,2.)-pow(abs(f.y-.5)*13.,2.));
 float ink=smoothstep(.14,.45,max(v.r,max(v.g,v.b)));
 v*=vec3(.59,.58,.71)+key*vec3(.52,.47,.35)-edge*.06;
 v+=ink*(vec3(.34,.39,.48)*strip+vec3(.29)*glint+vec3(.21,.105,.05)*smoothstep(.6,.98,-f.x));
 light=1.055;
} else if(mode==0.){
 float n=sin(P.y*91.+P.x*9.+P.z*2.2+sin(P.y*7.+P.x*9.)*2.);
 light*=.95+.044*n+.11*sin(P.x*2.5+P.z*.9+P.y);
 if(abs(P.y)<.03)light*=.8+.15*sin(P.x*3.3+P.z*1.1)+.09*sin(P.x*11.+P.z*4.7);
}
if(mode<-.5)""")
a=src.index("  E=em");b=src.index('  yaw=',a)
src=src[:a]+"""  E=em if active else ('Worried' if name=='Luz' else 'SideEye') if sc=='lobby' else 'Smile'
  quiet=s=='n' or sc in ['past','memory','letter'] or not active
  if E=='Sigh':E='Worried'
  if E=='Cry' and a<1.3 and sc!='grave':E='Worried'
  if sc=='lobby' and name=='Luz' and t>282:E='Smile' if 291<t<296 else 'Worried'
  if sc=='lobby' and name=='Rafi' and t>284:E='SideEye'
  if sc=='call' and t>379:E='Cry'
  if sc=='tv' and s=='n':E='Smile'
  if (t+X)%3.64<.13 and E!='Cry':E='Blink'
  E+=str(0 if quiet else mouth[min(59999,int(t*100)+2)])
"""+src[b:]
src=src.replace("E=='Cry'","E.startswith('Cry')").replace("yaw=dir*.32+.12*sin(t*1.53)","yaw=dir*.31+.1*sin(t*1.53)+(.08*sin(a*3) if active else 0)")
src=src.replace("1.31;yy=1.73","1.23;yy=1.73").replace("1.23;yy=1.73+b","xx=1.23;yy=1.73+b").replace('xx=xx=','xx=')
src=src.replace('(.45,','(.45,').replace('[(1,-.12)','[(.72,-.12)').replace('focus=-.23;dist=4.06','focus=-.12;dist=4.32').replace('on=g==dir and active','on=g==dir and active and not quiet').replace("xx=1.23;yy=1.73+b","u=min(1,(t-289)*1.8,(296-t)*1.8);xx=.45+.78*u;yy=1.1+.63*u+b")
src=src.replace(' if sc==\'grave\':\n  for X,Z',""" if sc=='lobby' and 225<t<298:
  slide=max(0,min(1,(t-285)/2))
  obj(-.32+.56*slide,1.16,.33,.44,.25,.31,'b43933')
  obj(-.32+.56*slide,1.31,.33,.48,.065,.33,'fff1d2')
 if sc=='grave':
  for X,Z""").replace("if phone:xx=.42;yy=2.08+b","if phone:xx=.42;yy=2.08+b\n   if sc=='lobby' and name=='Luz' and g==1 and t<289:xx=.41+.53*max(0,min(1,(t-285)/2));yy=1.08")
src=src.replace("if sc=='tv' and s=='n':E='Smile'","if sc=='tv' and s=='n':E='Smile'\n  if sc=='memory' and t>585:E='Smile'\n  if sc=='table':E='Cry'").replace("or sc in ['past','memory','letter']","or sc in ['past','letter']")
src=src.replace('if sc==\'cake\':\n    for','if sc==\'cake\':\n    for')
exec(src)
