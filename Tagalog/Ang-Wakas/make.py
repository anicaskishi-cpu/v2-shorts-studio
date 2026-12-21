from pathlib import Path as P
s=P('../Singsing-Ep03/dialogue.cjs').read_text()
s=s.replace('720*resolution,1280*resolution','1280*resolution,720*resolution').replace("./lips.cjs","../Singsing-Ep03/lips.cjs")
s=s[:s.index('const cues=')]+"""let ep,shots,cues
const cuts=require('./cuts.json')
const lists=['../04-Singsing/shots.txt','../Singsing-Ep02/shots.txt','../Singsing-Ep03/final-shots.txt'].map(file=>fs.readFileSync(file,'utf8').trim().split('\\n').map(x=>x.split(' ')))
const mouths=['lip1.json','lip2.json','../Singsing-Ep03/visemes.json'].map(x=>JSON.parse(fs.readFileSync(x)))
for(let row of lists[1]){
 const [time,b,k]=row
 if(b=='city')row[1]=+time<203?'office':+time<223?'gate':k=='brand'||k=='emblem'?'grille':['motor','stop','family','turn'].includes(k)?'sedan':'convoy'
}
"""+s[s.index('const codes='):]
s=s.replace("const shots=fs.readFileSync('final-shots.txt','utf8').trim().split('\\n').map(r=>r.split(' '))",'')
s=s[:s.index(' let zoom=')]+P('camera.js').read_text()+s[s.index(' let act='):]
s=s.replace("act(a,185,y,z,1,pa);act(b,535","act(a,107,y,z,1,pa);act(b,613")
s=s.replace("rect(-20,727,770","rect(-850,727,2480").replace("rect(-20,733,770","rect(-850,733,2480")
for a in ['0,0,720,1280','-80,-100,880,1560','-100,-100,920,1600','-100,-100,990,1600','-120,-120,980,1640','-90,-90,940,1600','-60,-60,860,1500','-50,416,820,227']:
 s=s.replace('rect('+a+',','rect(-1100,-700,3000,3100,' if a!='-50,416,820,227' else 'rect(-900,416,2600,227,')
s=s.replace('rect(-60,660,840','rect(-950,660,2600').replace("line('M-40 '+(670+j*98)+'h800'","line('M-940 '+(670+j*98)+'h2600'").replace('rect(-70,793,880','rect(-900,793,2600').replace('rect(-70,775,880','rect(-900,775,2600').replace('rect(-25,-30,233,1350','rect(-1000,-100,1208,1650').replace('rect(-42,0,155,1280','rect(-1030,-140,1143,1650')
s=s.replace('M-30 260Q130','M-700 -20Q130').replace('M760 300Q570','M1600 -10Q570').replace('M-40 923L324','M-500 1260L324')
s=s.replace("case 'quake':g.drawImage(f,-99+13*sin(t*69),-40,910,1450);","case 'quake':")
a=s.index("case 'convoy':");s=s[:a]+"""case 'convoy':case 'motor':case 'stop':break;
"""+s[s.index("case 'family':",a):]
s=s.replace(" car(350,719,.79)","").replace("161+j*175","235+j*246").replace("act('GFocus',85,569","act('GFocus',-36,569")
s=s.replace("car(360,576,k=='brand'?2.98:1+1.98*p);","if(k=='brand'){rect(-620,410,2000,193,'#0a101be6');txt('MONTEVERDE',360,504,71,gold);txt('G L O B A L   E N E R G Y',360,561,27)}")
s=s.replace("case 'jewel':glow(396,429,137,'#fff9c73b');spark(402,427,21+16*sin(t*5));","case 'jewel':break;")
s=s.replace("if(false){oval","if(ep==1&&pose=='wash'&&kSafe()){oval").replace("&&kSafe()","&&mode=='clean'")
s=s.replace("rect(-80,511,880","rect(-1200,511,3200").replace('let x=-1;x<18;x++','let x=-20;x<38;x++').replace('rect(-50,428,840','rect(-1200,428,3200')
s=s.replace("if(t>87&&t<160)","if(ep===1&&t>=169&&t<181||ep===2&&t>54&&t<100||ep===3&&t>67&&t<130)")
s=s[:s.index(' for(let n=0;n<18;')]+""" for(let n=0;n<26;n++){let x=(137*n+30*sin(t*.69+n)+1280)%1280,y=(n*153+720-19*t%720+720)%720;oval(x,y,1+n%3,1+n%3,'#ffe8ad44')}
 let shade=g.createRadialGradient(640,327,258,640,342,821);shade.addColorStop(0,'#10061c00');shade.addColorStop(1,'#0d06188a');rect(0,0,1280,720,shade)
 rect(0,485,1280,235,grad(0,485,0,720,'#10071d00','#0d081939','#0a071986'))
 if(ep===1&&t<4.6){g.globalAlpha=Math.min(1,t*4,(4.6-t)*2);rect(38,38,208,43,'#100d21aa',5);txt('ANG WAKAS',142,68,25,gold);g.globalAlpha=1}
}
"""+s[s.index('const levels='):]
s=s[:s.index('async function main')]+P('main.js').read_text()
P('wide.cjs').write_text(s)
s=s.replace('rect(-900,793,2600,600','rect(-900,793,2600,960').replace('act(\'GWorried\',76-154*p','act(\'GWorried\',135-67*p').replace("if(ep==1&&pose=='wash'&&mode=='clean')","if(ep==1&&pose=='wash'&&mode=='clean')")
s=s.replace("rect(-1030,-140,1143","rect(-1030,-140,1075")
s=s.replace("txt('MGE',133","txt(ep==2?'Gabriel':'MGE',133")
s=s.replace("if(k=='pickup'){line('M780 -40L420 ","if(k=='pickup'){line('M1220 -780L420 ")
s=s.replace("case 'skyline':","case 'skyline':")
P('wide.cjs').write_text(s)
