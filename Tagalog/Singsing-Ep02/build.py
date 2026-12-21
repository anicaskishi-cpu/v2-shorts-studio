from pathlib import Path
import textwrap
lines=[x.strip().split('|') for x in open('timeline.txt')]
Path('shots.txt').write_text('\n'.join(a for a,b in lines))
def ts(a):
 m,t=divmod(round(float(a.split()[0])*1000),60000)
 return f'00:{m:02}:{t//1000:02},{t%1000:03}'
with open('Gabriel.srt','w') as f:
 for i,((a,b),(c,_)) in enumerate(zip(lines,lines[1:]),1):
  assert ts(a)<ts(c)
  if b in ["ANG WAKAS","Itutuloy…"]:continue
  print(i-1,ts(a)+' --> '+ts(c),textwrap.fill(b,26,break_on_hyphens=False),'',sep='\n',file=f)
s=Path('../04-Singsing/film.cjs').read_text().replace("J:9","J:9,D:6,B:1").replace("A:['","D:['#596887','#202535','#101421'],B:['#454254','#151a23','#090a0e'],A:['").replace("id=='A'||id=='J'","'ADBJ'.includes(id)").replace("['Ready'", "['Ready'")
s=s.replace("if(id=='G'||id=='S'||","if(id=='G'||id=='S'||id=='D'||").replace("loadImage('plates/","loadImage('../04-Singsing/plates/").replace("if(pose=='wash'){oval","if(false){oval").replace("22*sin(t*9)","16*sin(t*4)").replace("t>307","false")
s=s[:s.index(' let zoom=')]+"""
 let [dx,dy,dz]=cam(...(shot?[474,549]:k=='convoy'||k=='motor'?[1543,1637]:i%2?[320,473]:[550,598]),u)
 let zoom=1.055+Math.min(.19,Math.hypot(dx,dy,dz)*.51)
 at(360+20*Math.tanh(dx),525+32*Math.tanh(dz),zoom,.009*Math.tanh(dx));g.translate(-360,-525)
"""+s[s.index(' let f=bg[b]'):]
s=s.replace('if(room)rect',"""if(b=='city'&&t>202)street()
 if(room)rect""").replace("case 'load':",Path('actions.js').read_text()+"\n case 'load':")
s=s.replace('if(flash){','if((t>=54.9&&t<72.5)||(t>=77.5&&t<99.6)||(t>=132.7&&t<141.2)||t>=170&&t<172){').replace("if(t>190","if(t>190")
s=s.replace('async function main',Path('props.js').read_text()+'\nasync function main')
s=s.replace("for(let n=0;n<7440;n++){","for(let n=0;n<6562;n++){").replace('length:7440','length:6562').replace('maxBuffer:1e7','maxBuffer:2e7')
Path('episode.cjs').write_text(s)
s=s.replace("const codes=", """for(const key of ['Deadpan','Focus','Cry','Worried','Startled','Ready']){
 let v=data.faces[key],index=0
 let mouth='<ellipse fill="#211521" cx="0" cy="111" rx="44" ry="31"/><ellipse fill="#ad5c65" cx="0" cy="127" rx="24" ry="9"/>'
 data.faces[key+'Open']=v.replace(/<path[^>]*\\/>/g,part=>/d="M(39,110|-68,133)/.test(part)?mouth:part)
 if(!data.faces[key+'Open'].includes('<ellipse fill="#211521"'))data.faces[key+'Open']=data.faces.WorriedOpen||v
}
const codes=""").replace("pose=='yell'?'Shout':'Talk'","pose=='yell'?'Shout':data.faces[e+'Open']?e+'Open':'Talk'").replace("if(id=='G'||id=='S'||id=='D'||","if(e.endsWith('Open')||id=='G'||id=='S'||id=='D'||")
Path('episode.cjs').write_text(s)
