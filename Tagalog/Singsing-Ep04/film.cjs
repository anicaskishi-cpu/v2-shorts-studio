const fs=require('fs'),{createCanvas,loadImage,Path2D}=require('@napi-rs/canvas'),{Resvg}=require('@resvg/resvg-js')
const read=n=>fs.readFileSync('../../CastV2/source/'+n,'utf8'),j=n=>JSON.parse(read(n+'.json')),data={people:j('roster').map(([n])=>j(n)),faces:j('expressions')},svg=Function('data',read('art.js')+';return svg')(data)
const resolution=Number(process.env.SCALE||1),C=createCanvas(720*resolution,1280*resolution),g=C.getContext('2d'),{sin,cos,PI}=Math,black='#1d1726',gold='#ffc967',faces={},bg={}
const lips=require('../Singsing-Ep03/lips.cjs')
lips.prepare(data.faces)
const cues=JSON.parse(fs.readFileSync(process.env.CUES||'visemes.json'))
const codes={G:3,S:2,A:8,M:4,F:5,J:9,D:6,B:1,I:7,L:0}
async function face(id,e,a){
 let i=codes[id],key=id+e+a;if(faces[key])return
 let s=svg(i,i,e,0,0,true).replace(/<defs>.*?<\/defs>/,'<defs><radialGradient id="ivory" cx=".46" cy=".39" r=".61"><stop stop-color="#fffefd"/><stop offset=".57" stop-color="#fff4ec"/><stop offset=".86" stop-color="#e1cfd7"/><stop offset=".97" stop-color="#aaa6c5"/><stop offset="1" stop-color="#fffbee"/></radialGradient></defs>').replace('id="Reaction"',`id="Reaction" transform="translate(${a*132},10) scale(${a?.83:1},1)"`)
 if(id=='S')s=s.replaceAll('#f9bc5e','#ea6a74')
 faces[key]=await loadImage(new Resvg(s,{fitTo:{mode:'width',value:resolution>1?750:540}}).render().asPng())
}
function path(d,f,s,w=3){let q=new Path2D(d);if(f){g.fillStyle=f;g.fill(q)}if(s){g.strokeStyle=s;g.lineWidth=w;g.stroke(q)}}
function line(d,s=black,w=6){path(d,null,s,w)}
function rect(x,y,w,h,f,r=0){g.fillStyle=f;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
function oval(x,y,w,h,f){g.fillStyle=f;g.beginPath();g.ellipse(x,y,w,h,0,0,PI*2);g.fill()}
function txt(t,x,y,n,f='white'){g.font='900 '+n+'px "DejaVu Sans"';g.textAlign='center';g.fillStyle=f;g.fillText(t,x,y)}
function grad(x,y,u,v,...cols){let f=g.createLinearGradient(x,y,u,v);cols.forEach((c,i)=>f.addColorStop(i/(cols.length-1),c));return f}
function at(x,y,s=1,r=0){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s)}
function end(){g.restore()}
function spark(x,y,r){at(x,y,r,.2);path('M0 -1Q.03 -.04 .8 0Q.03 .04 0 1Q-.03 .04 -.8 0Q-.03 -.04 0 -1','#fffde6');end()}
function glow(x,y,r,c){let f=g.createRadialGradient(x,y,0,x,y,r);f.addColorStop(0,c);f.addColorStop(1,'#ffb53400');rect(x-r,y-r,r*2,r*2,f)}
function note(x,y,s,r=0){at(x,y,s,r)
 for(let [u,v,c,h,n] of [[-9,-24,'#b697d9','#503a83','100'],[7,12,'#f59998','#a12640','50']]){
 at(u,v,1,v*.004);rect(-73,-33,146,66,c,3);rect(-69,-29,138,58,'#ffffff55');oval(-36,1,21,25,c);oval(-36,-6,10,13,h);oval(-36,14,16,7,h);rect(-10,-33,6,66,'#ffdca4');txt('PILIPINAS',29,-15,7,h);txt(n,31,14,24,h);end()}
 end()}
function band(x,y,s,r=0){
 at(x,y,s,r);let f=grad(-36,-30,36,31,'#a45e19','#fff1a2','#c27718','#fff4ae','#dc8b26')
 g.beginPath();g.ellipse(0,0,35,28,0,0,PI*2);g.strokeStyle=f;g.lineWidth=8;g.stroke()
 path('M-15 -34L-8 -43H9L15 -34L0 -19Z','#b8e4ff','#ae7629',2);path('M-14 -34H14L0 -20Z','#fbffff');path('M-6 -34L0 -20L6 -34Z','#81acd6');spark(9,-40,8+6*sin(t*6));end()}
let t,p,dt,start,mode,scene,beat
function arm(x,y,u,v,a){line(`M${x} ${y} Q${(x+u)/2+a*12} ${(y+v)/2+25} ${u} ${v}`,black,7);oval(u,v,10,9,black)}
function actor(id,e,x,y,z,a=0,pose='',delay=0){
 let walk=['walk','run','load'].includes(pose),cycle=t*(pose=='run'?13:7)+delay,step=walk?sin(cycle):0,breath=sin(t*3+delay),wet=e=='Cry',droop=['Sigh','Cry','Worried'].includes(e),talk=pose=='say'||pose=='yell'||pose=='call',m=pose=='fall'?Math.min(1,1):mode=='proposal'&&id=='G'?.7:0
 let blink=(t+delay*1.2+id.charCodeAt(0)*.71)%3.8<.12
 let lip=cues[Math.floor(t*24+1e-6)]
 let expr=blink?'Blink':e,active=lip&&lip[0]===id
 let emo=active?(data.faces[expr+'Base']?expr:'Ready')+'Base':expr
 let woman='SMJIL'.includes(id),shirt=({G:['#7bc1de','#2775a8','#143c66'],S:['#ffd0b9','#e46e6b','#a93350'],I:['#59868a','#12505e','#0c3045'],L:['#eec193','#cb7640','#743022'],D:['#596887','#202535','#101421'],B:['#454254','#151a23','#090a0e'],A:['#515066','#292635','#12121d'],M:['#cb7b91','#9e395c','#591845'],F:['#dab381','#997442','#58372e'],J:['#7ba5a4','#296368','#173747']})[id]
 at(x,y,z);if(!['sleep','find','launch','catch','thrown','child'].includes(mode))oval(0,350,91,11,'#14062644');let bob=breath*2-Math.abs(step)*8+m*127
 for(let i of [-1,1]){
 let foot=i*(23+step*51),lift=walk?Math.max(0,i*cos(cycle))*29:0
 line(`M${i*21} ${217+bob} Q${i*24+step*31*i+84*m} ${275+bob*.26-lift} ${foot+m*18} ${344-lift}`,black,7)
 oval(foot+i*5+18*m,344-lift,15,6,black)}
 g.translate(0,bob);g.rotate(walk?-.066:pose=='fall'?-.14*m:.016*breath)
 if(id=='G'&&t>=239)shirt=['#fffefa','#e6e9f6','#a7b3cb'];if(mode=='boss'||scene=='office'&&id=='G'&&t<239)shirt=['#556482','#23344a','#132334'];let f=grad(-56,120,54,130,...shirt)
 path(woman?'M-39 91Q0 70 39 91L35 153L59 235Q0 254 -59 235L-35 153Z':'M-43 90Q0 74 43 90L51 225Q0 233 -51 225Z',f,black,4)
 if(!woman){rect(-49,195,98,29,id=='G'?'#343c50':'#211e29',4);rect(-51,190,102,10,'#482d26',2);rect(-9,189,18,11,gold,2)}
 if(id=='D'&&t>276){path('M-52 33Q-51 106 0 145Q49 100 52 33Z','#ddd4c3',black,3);line('M-40 99L16 210',gold,8)}else if('ADBJ'.includes(id)||mode=='boss'||scene=='office'&&id=='G'&&t<239){path('M-22 89L0 160L23 89Z','#f7eada');path('M0 97L10 117L0 150L-9 117Z','#ae2740');line('M-38 100L-24 119L-35 124L0 170L31 124L23 116L35 103','#928593',2)}
 else if(id=='S'){line('M-27 100Q0 153 27 100',gold,2);oval(0,126,5,6,gold);rect(-37,151,74,8,'#80213c');for(let i=-2;i<=2;i++)line(`M${i*13} 163l${i*5} 66`,'#79152b44',2)}
 else{path('M-32 95L-15 126L0 109L15 126L32 95',shirt[0],shirt[2],3);for(let i=0;i<3;i++)oval(0,132+20*i,2.6,2.6,'#e4ceae');rect(12,138,25,23,shirt[2],4);rect(11,137,27,5,shirt[0]);if(id=='G'&&mode!='boss')for(let i=0;i<12;i++)oval(-32+i*4,175+9*sin(i*15),i%4+1,2,'#ac754566')}
 for(let i of [-1,1]){
 at(0,0);g.scale(i,1);path('M37 95Q56 98 62 134L41 140L34 120',f,black,3);end()
 let h=i*63+step*i*38,v=219+breath*3,u=a||1
 if(i==u){
 if(['say','give','reach'].includes(pose)){h=i*(105+10*breath);v=140+10*sin(t*5)}
 if(pose=='yell'){h=i*140;v=85+18*sin(t*8)}
 if(pose=='take'){h=i*(112-75*p);v=147}
 if(pose=='hold'||pose=='case'){h=13;v=163}
 if(pose=='hug'){h=167*i;v=161}
 if(pose=='call'||pose=='drink'||pose=='wipe'){h=i*(pose=='call'?90:36);v=pose=='call'?37:53+8*breath}
 if(pose=='shock'){h=36*i;v=76}
 }
 if(pose=='load'){h=i*67;v=172}
 if(pose=='wash'){h=i*28+16*sin(t*4);v=165+7*cos(t*7)}
 if(pose=='fall'){h=i*72;v=209}
 if(pose=='punch'&&i==u){h=166*i;v=107}
 arm(i*50,133,h,v,i)
 if(id=='A'&&i==u)oval(h-13*i,v+5,7,10,gold)
 if(pose=='give'&&i==u)note(h,v-14,.45,.09)
 if(pose=='hold'&&i==u){rect(h-23,v-37,52,36,'#721830',6);band(h+3,v-39,.39)}
 }
 if(pose=='load'){at(0,161,1,.05*breath);rect(-76,-37,152,74,grad(0,-37,0,37,'#fff0cb','#c19360','#8d5c37'),12);rect(-73,-18,146,31,'#964638');txt('CEMENT',0,4,18);end()}
 if(false){oval(0,172,57,13,'#a6bedd');oval(0,167,55,10,'white');for(let i=0;i<9;i++)oval(-34+i*8+7*breath,155+sin(t*7+i)*9,6,6,'#d2faffbc')}
 at(0,breath*2,1,(droop?.105:-.04)*uSign(a)+.034*breath+(e=='Laugh'?.059*sin(16*t):0))
 let turn=(.5+.5*sin(t*1.9+delay))*Math.abs(a);g.scale(1-.078*turn,1+.012*breath);g.translate(6*a*turn,0);g.drawImage(faces[id+emo+a],-159,-159,318,318)
 if(id=='D'&&t>276){path('M-65 50Q-36 67 0 57Q37 68 65 50Q63 117 0 150Q-62 113 -65 50','#eee4d6',black,3);line('M-20 78L-4 123','#b7a891',2)}
 if(active)lips.draw(g,a,lip.slice(1));if(wet){for(let i of [-1,1]){let b=(dt*.72+(i+1)*.21)%1,Y=19+b*118,X=i*36+a*23;line(`M${X} 18q${i*7} 18 ${i*4} ${Math.min(40,b*110)}`,'#65c8ef99',4);oval(X+i*4,Y,4,7,'#7bcfee');oval(X+i*4-1,Y-3,1.5,2.5,'white')}}
 end()
 if(pose=='call'){at(95*(a||1),28,1,-.14);rect(-14,-32,28,67,'#161628',5);rect(-10,-29,20,59,'#373e53',3);oval(-4,-22,4,4,black);end()}
 if(pose=='drink'){at(29,62,1,-.3);rect(-17,-13,36,50,'#afeaffbb',4);rect(-15,2,32,32,'#60bde3aa');end()}
 if(!active&&pose=='shock')oval(30*(a||1),67,11,11,black)
 end()
}
function uSign(a){return a||1}
const shots=fs.readFileSync('final-shots.txt','utf8').trim().split('\n').map(r=>r.split(' '))
function aura(x,y,r,t,opacity){
 at(x,y,1);g.scale(1,.34);g.rotate(t);g.globalAlpha=opacity;g.strokeStyle='#87fffa';g.lineWidth=6
 g.beginPath();g.arc(0,0,r,0,2*PI);g.stroke()
 for(let n=0;n<60;n++){g.rotate(PI/30);rect(r-16,0,n%5?8:24,4,gold)}
 end()
}
function seal(x,y,z,a){
 at(x,y,z,a);glow(0,0,161,'#19fffaaa');oval(0,0,76,76,gold);oval(0,0,70,70,grad(-56,-56,48,64,'#90ffe2','#0b9386','#013d54'));oval(0,0,36,36,'#003445');oval(0,0,29,29,'#ffda6b')
 for(let n=0;n<8;n++){g.rotate(PI/4);path('M0 32L11 51L0 65L-11 51Z','#cfffe8');spark(0,77,7)}
 end()
}
const ease=v=>{v=Math.min(1,Math.max(0,v));return v*v*(3-2*v)}
function burst(x,y,rad,c){
 at(x,y,rad);for(let n=0;n<23;n++){g.rotate(2.4);let l=55+45*sin(n*49+t*4);path('M-4 20L0 '+(130+l)+'L3 30Z',c)}end()
}
function cracks(x,y,r){
 at(x,y,r);g.scale(1,.57)
 for(let i=0;i<12;i++){g.rotate(.52);let d='M0 0L12 54L-6 80L20 133L9 '+(205+52*sin(i*14));line(d,'#211526',7);line(d,'#ffdc92',2)}
 end()
}
function wyrm(x,y,z){
 at(x,y,z)
 glow(0,0,440,'#ffb921a8')
 for(let i=66;i>=0;i--){
 let u=i/66,xx=225*sin(u*10+t*.68),yy=150+u*640-149*cos(u*8),w=70*(1-u*.92)
 at(xx,yy,w/65);path('M-42 -24L-98 -75L-43 32Z','#f6991d',gold,3)
 oval(0,0,65,59,'#7b3009');oval(0,-5,62,54,grad(-55,0,55,0,'#ffd34e','#b34d06','#ffbe26','#fffbbc'))
 for(let l=-1;l<2;l++)line('M'+(l*30-15)+' 5q12 -21 30 0','#ffe498',3)
 end()}
 at(225*sin(t*.68),43+22*sin(3*t),1.12,.09*sin(2*t))
 for(let d of [-1,1]){
 at(0,0);g.scale(d,1)
 path('M33 -50Q105 -128 105 -184L120 -124L171 -143L106 -77L72 -19','#ee9d21','#ffed94',5)
 path('M0 -62L59 -103L48 -61L162 -85L115 -26L158 -21L92 10L114 52L36 102L-4 75Z','#e28615','#ffdb4d',6)
 path('M8 -13L99 -54L61 -3L28 7Z','#661a0c');path('M17 -12L72 -34L55 -10L34 -3Z','#fffed8')
 line('M19 60Q210 -45 229 106T320 82','#fff6a4',5);end()}
 path('M-63 46Q0 13 63 46L48 134Q0 172 -48 134Z','#661c18','#ffca44',7)
 for(let d of [-1,1]){oval(d*24,48,10,6,'#5e2011');path('M'+d*46+' 71l'+(-d*19)+' 33v-32Z','ivory')}
 end();end()
}
function render(T,i){
 t=T;g.reset();g.scale(resolution,resolution);g.lineCap='round';g.lineJoin='round'
 let [a,b,k,q]=shots[i];scene=b;mode=k;start=+a;dt=t-a;let u=dt/(shots[i+1][0]-a);p=ease(u);beat=0
 let sign=i%2?1:-1,img=bg[b],zoom=1.08+.12*(sign>0?p:1-p),w=Math.max(720,1280*img.width/img.height)*zoom,h=w*img.height/img.width
 let shake=[22.4,136.3,157.2,213,257.4,284.94].reduce((sum,v)=>sum+Math.exp(-Math.abs(t-v)*10),0)
 g.translate(10*shake*sin(t*83),14*shake*cos(59*t))
 g.drawImage(img,(720-w)*(.5+.26*sign*(p-.5)),(1280-h)*.52,w,h)
 rect(-20,-20,760,1320,grad(0,0,0,1280,'#080f246b','#14112810','#0a092678'))
 let A=actor,X=360,Y=540,fore=t>189&&t<265
 function flecks(col=gold){for(let l=0;l<35;l++)oval((l*137+11*sin(l+t))%720,1280-((l*73+t*(40+l))%1300),1+l%3,2+l%4,col)}
 if(/^[A-Z]/.test(k)){
 let id=k[0],e=k.slice(1),dir='GAF'.includes(id)?1:-1,z=(i%3==0?2.22:1.74)+.23*p,x=360-dir*(54-20*p)
 if(id=='A'&&fore){glow(x,600,550,'#ab0effaa');flecks('#e1aaff')}
 if(id=='L'&&q=='dragon')wyrm(300,253,.84)
 if(id=='D')glow(360,593,467,'#ffb62c99')
 if(q=='fall')z=1.66
 A(id,e,x,493+36*sin(i),z,dir,q)
 if(id=='I'&&t<15.6){seal(x+(q=='take'?123*p:0),492+36*sin(i)+z*130,.53,.2*sin(t*3))}
 if(id=='B')rect(0,0,720,1280,'#12082b78')
 if(id=='D'||id=='L')flecks()
 }else switch(k){
 case 'door':case 'doorway':case 'reveal':{
 let U=k=='door',v=U?p:k=='doorway'?.15:1
 rect(-550+585*v,0,520,1280,grad(0,0,500,0,'#351b19','#8a5133','#402224'));rect(-45+585*v,0,8,1280,gold)
 if(k!='door')A('A',k=='reveal'?'Startled':'Focus',530,478,1.54,-1,k=='reveal'?'shock':'')
 if(k!='doorway')A('I','Focus',U?420-130*p:177,504,1.48,1,U?'reach':'')
 break}
 case 'jade':{
 rect(0,0,720,1280,'#15102455')
 if(q=='crack')cracks(360,600,2.5*ease(u*4))
 let r=q=='two'?1-p:0
 seal(244,600,1.38,-.22+t*.1)
 if(q!='one')seal(474+r*380,600-r*280,1.38,t*.16)
 if(q=='crack'){burst(360,600,2*p,'#fff3a086');glow(360,600,410*p,'#ffffbacc');flecks()}
 break}
 case 'air':
 for(let d of [-1,1]){let w=q=='shade'?p*245:0;rect(d<0?0:720-w,0,w,1280,'#321e37');for(let x=8;x<w;x+=19)rect(d<0?x:720-x,0,5,1280,'#8f546944')}
 A('G','Startled',188,551,1.26,1,'shock');A('I','Focus',525,560,1.28,-1)
 for(let l=0;l<12;l++){at((l*149+t*88)%850-55,1150-((t-24.7)*250+l*99)%1300,1,l+t*2);rect(-54,-36,108,72,'#fff2d9');for(let h=-24;h<22;h+=9)rect(-41,h,67,2,'#897f76');end()}break
 case 'memory':txt('12 TAON ANG NAKALIPAS',360,313,41,gold);break
 case 'find':A('L','Worried',102+163*(q=='walk'?p:1),540,1.4,1,q);at(475,940,1,-1.45);A('I','Sleep',0,0,.73);end();break
 case 'child':at(345,579,1,-1.12);A('I','Sleep',0,0,1.96);end();break
 case 'teach':A('L','Smile',182,528,1.33,1,'reach');A('I','Ready',536,690,.88,-1,'reach');glow(360,742,75+50*p,'#85ffebef');aura(360,738,125,t,.83);break
 case 'wheel':{
 rect(0,0,720,1280,'#080e25bc');let n=q=='five'?5:9
 for(let j=0;j<n;j++){let v=j*2*PI/n+t*.28;if(q=='break'&&j==0){burst(360+218*sin(v),584+218*cos(v),p,'#ffec95');continue}seal(360+218*sin(v),584+218*cos(v),.74,v)}
 txt(q=='break'?'8':String(n),360,644,154,gold);flecks();break}
 case 'elders':for(let l=-1;l<=1;l++)A(['B','D','F'][l+1],'Startled',360+l*238,555,1.1,l,'fall');burst(360,780,p*3,'#ffffa888');break
 case 'hit':case 'block':case 'flick':case 'thrown':case 'duel':case 'kneel':{
 let f=k=='thrown'?ease(u*1.5):0,duel=k=='duel'||k=='kneel',drop=k=='kneel'?(q=='drop'?ease(3*u):1):0
 let thrust=q=='punch'||q=='palm'?ease(u*2.2):1
 let z=q=='tight'?1.47:q=='eyes'?1.45:1
 at(360,608,z);g.translate(-360,-608)
 if(drop)cracks(219,961,drop*1.4)
 let mx=193-216*(1-thrust)-135*f
 at(mx+66*f,527-134*sin(PI*f)+348*f+25*drop,1,-1.35*f)
 A('A',f||drop?'Startled':'Clench',0,0,1.21,1,f?'shock':drop?'fall':duel?'run':'punch');end()
 A(duel?'G':'I',q=='palm'?'Startled':'Focus',544+51*f,526,1.21,-1,duel?'':'reach')
 if(!duel&&!f&&thrust>.76){let v=q=='palm'?470:392
 if(q=='palm')arm(mx+60,664,470,654,1)
 else for(let d of [-1,1])line('M416 700L'+(389+d*5)+' 651',black,7)
 glow(v,658,30+80*thrust,'#fff091c9');spark(v,658,10+18*absin(t*8))}
 end();break}
 case 'sleep':at(165,772,1,-1.54);A('G','Sleep',0,0,1.37);end();break
 case 'ring':rect(0,0,720,1280,'#25122488');band(360,570,4+p,.19+.15*sin(t));break
 case 'dark':case 'pill':{
 let pill=k=='pill';A('A','Smug',337,421,1.91,1,pill?'wipe':'')
 if(pill){let v=ease(u*1.7);oval(537-139*v,770-222*v,19*(1-v),19*(1-v),'#120725')}
 else{line('M64 901L590 726',black,58);for(let l=0;l<9;l++)line('M'+(75+l*48)+' '+(896-16*l)+'l31 -22 11 12 22 -20','#b558ff',p*4)}
 break}
 case 'power':glow(360,601,555,'#c43fffdd');aura(360,972,310,t*3,.92);A('A','Clench',360,475,1.43,0,'yell');flecks('#f790ff');txt('ANTAS '+(q=='four'?4:q=='rise'?4+Math.floor(p*4):8),360,214,65,'#ffe4ff');break
 case 'dash':A('A','Clench',60+468*p,550,1.28+.12*p,1,'run');for(let n=0;n<12;n++)rect(500*p-210,400+n*43,200+62*sin(n),3,'#edbeffbb');break
 case 'launch':case 'catch':{
 let v=k=='launch'?p:1,d=q=='lower'?p:0
 A('G','Worried',530,530,1.31,-1,'reach');arm(467,694,277,762+150*d,-1)
 at(25+355*v,540-155*sin(v*PI)+122*v+245*d,1,1.02*v+.33*d);A('I','Sigh',0,0,1.05);end();break}
 case 'coat':A('G','Focus',216,478,1.4,1,'reach');rect(477,658,199,495,'#492827',42);at(353+210*(q=='chair'?p:0),670,1,.11);path('M-85 0L-33 -38L0 -16L37 -38L84 0L100 215L-80 186Z','#263957',black,5);line('M-32 -28L0 116L29 -26','#9ea9c5',4);end();break
 case 'dragon':{rect(0,0,720,1280,'#0e0d29a1');let v=ease((t-264.2)/3.4);wyrm(360,760-v*455,.44+v*.52);aura(360,991,282,t,.92);A('G','Focus',360,675,1.04,0);flecks();break}
 case 'shrine':flecks();break
 case 'master':A('D',q=='sleep'?'Sleep':'Focus',360,560,q=='sleep'?1.66+.41*p:2.43,0);flecks();break
 case 'bell':at(360,516,1.6,.24*sin(10*t));path('M-105 92Q-66 64 -68 -31Q-60 -150 0 -118Q60 -150 68 -31Q66 64 105 92Z',grad(-100,0,100,0,'#58311c','#ffed91','#b66f24','#40241a'),black,4);oval(0,92,106,22,'#502614');line('M0 -115L-21 -21L9 5L-25 89','#241425',10*p);end();flecks();break
 case 'title':rect(0,0,720,1280,'#100e22ba');txt('ITUTULOY…',360,622,74,gold);flecks()
 }
 if(t>47&&t<76.4||t>173&&t<182.8)rect(0,0,720,1280,'#ffaf501c')
 rect(0,914,720,366,grad(0,914,0,1280,'#09071900','#08061888'))
}
function absin(a){return Math.abs(sin(a))}
async function main(){
 for(let k of new Set(shots.slice(0,-1).map(s=>s[1])))bg[k]=await loadImage((fs.existsSync('plates/'+k+'.jpg')?'plates/':fs.existsSync('../Singsing-Ep03/plates/'+k+'.jpg')?'../Singsing-Ep03/plates/':'../04-Singsing/plates/')+k+'.jpg')
 for(let id of 'GIALBSDF')for(let e of Object.keys(data.faces))for(let a of [-1,0,1])if('Ready ReadyBase Focus FocusBase Blink BlinkBase Startled StartledBase Sigh SighBase Worried WorriedBase Cry CryBase Laugh Clench ClenchBase Smug Smile Sleep'.split(' ').includes(e))await face(id,e,a)
 if(process.argv[2]=='test'){
 for(let i=0;i<shots.length-1;i++){let T=(Number(shots[i][0])+Number(shots[i+1][0]))/2;render(T,i);fs.writeFileSync('/tmp/ep4review/'+String(i).padStart(3,'0')+'.jpg',C.toBuffer('image/jpeg',90))}
 return}
 for(let n=0;n<cues.length;n++){
 if(process.argv[2]=='fix'&&!['bed','listen','fall','drop','found','pickup'].includes(shots[shots.findLastIndex(r=>n/24>=r[0])][2]))continue
 let t=n/24;render(t,shots.findLastIndex(r=>t>=r[0]));if(n%480==0)console.error(n/24)
 if(!process.stdout.write(Buffer.from(C.data())))await new Promise(r=>process.stdout.once('drain',r))
 }
}
main().catch(e=>{console.error(e);process.exit(1)})
