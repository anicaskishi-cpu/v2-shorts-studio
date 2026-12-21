from pathlib import Path
s=Path('episode.cjs').read_text()
s=s[:s.index('for(const key of')]+"""const lips=require('./lips.cjs')
lips.prepare(data.faces)
const cues=JSON.parse(fs.readFileSync(process.env.CUES||'visemes.json'))
"""+s[s.index('const codes='):]
a=s.index(' let emo=');b=s.index(' let woman=',a)
s=s[:a]+""" let lip=cues[Math.floor(t*24+1e-6)]
 let expr=blink?'Blink':e,active=lip&&lip[0]===id
 let emo=active?(data.faces[expr+'Base']?expr:'Ready')+'Base':expr
"""+s[b:]
s=s.replace('if(wet){','if(active)lips.draw(g,a,lip.slice(1));if(wet){').replace("if(pose=='shock')oval","if(!active&&pose=='shock')oval")
a=s.index('const levels=');b=s.index('const cam=',a)
s=s[:a]+'const levels=[]\n'+s[b:]
s=s.replace("if('ILAM'.includes(id)","if(e.endsWith('Base')||'ILAM'.includes(id)").replace("n<7308","n<cues.length")
Path('dialogue.cjs').write_text(s)
P=Path('dialogue.cjs')
P.write_text(P.read_text().replace('shots.txt','final-shots.txt'))
