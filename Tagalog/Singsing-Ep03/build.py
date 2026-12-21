from pathlib import Path as P
import textwrap
s=P('../Singsing-Ep02/episode.cjs').read_text()
s=s.replace('B:1','B:1,I:7,L:0').replace("'SMJ'","'SMJIL'").replace("D:['","I:['#59868a','#12505e','#0c3045'],L:['#eec193','#cb7640','#743022'],D:['").replace("if(mode=='boss')","if(mode=='boss'||scene=='office'&&id=='G')").replace("||mode=='boss'){path","||mode=='boss'||scene=='office'&&id=='G'){path")
s=s.replace("if(e.endsWith","if('ILAM'.includes(id)||e.endsWith").replace("if(b=='city'&&t>202)street()","if(['convoy','sedan','estate','office','doorway'].includes(b))rect(-100,-100,930,1600,'#14163124')")
s=s.replace("case 'title':",P('scenes.js').read_text()+"\ncase 'title':").replace('D E   2','D E   3').replace("txt('Gabriel',133","txt('MGE',133")
s=s[:s.index(' if((t>=54')]+" if(t>87&&t<160){glow(110,150,466,'#ffd57580')}\n"+s[s.index(' for(let n=0;n<18;n++'):]
s=s[:s.index('const pcm=')]+"""const levels=Array.from({length:8000},(_,i)=>Math.sin(i*.31)>-.66?.08:0)
const cam=require('../Singsing-Ep02/camera.cjs')
"""+P('magic.js').read_text()+s[s.index('function paper('):]
s=s.replace("loadImage('../04-Singsing/plates/'+k+'.jpg')","loadImage((fs.existsSync('plates/'+k+'.jpg')?'plates/':'../04-Singsing/plates/')+k+'.jpg')").replace('/tmp/screen/','/dev/shm/e3check/').replace("start>200?'GSleep':'GWorried'","'GWorried'").replace("pose=='give','","pose=='give','")
s=s.replace("let zoom=1.055","let zoom=1.055+(k=='view'||k=='carview'?.3*p:0)").replace("k=='convoy'||k=='motor'","k=='view'||k=='carview'")
def ts(n):
 m,t=divmod(round(n*1000/24),60000)
 return f'00:{m:02}:{t//1000:02},{t%1000:03}'
n=0
with open('shots.txt','w') as f,open('Gabriel.srt','w') as g,open('Voice.txt','w') as h:
 for i,row in enumerate(open('story.txt')):
  head,line=row.strip().split('|');dur,key=head.split(' ',1);end=n+round(float(dur)*21)
  print(n/24,key,file=f);print(line,file=h)
  if i and line!='Itutuloy…': print(i,ts(n)+' --> '+ts(end),textwrap.fill(line,25,break_on_hyphens=False),'',sep='\n',file=g)
  n=end
 print(n/24,'end end',file=f)
P('episode.cjs').write_text(s.replace('n<6562',f'n<{n}'))
P('length').write_text(str(n/24))
