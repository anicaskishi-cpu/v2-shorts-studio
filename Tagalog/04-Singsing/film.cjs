const fs=require('fs'),{createCanvas,loadImage,Path2D}=require('@napi-rs/canvas'),{Resvg}=require('@resvg/resvg-js')
const read=n=>fs.readFileSync('../../CastV2/source/'+n,'utf8'),j=n=>JSON.parse(read(n+'.json')),data={people:j('roster').map(([n])=>j(n)),faces:j('expressions')},svg=Function('data',read('art.js')+';return svg')(data)
const resolution=Number(process.env.SCALE||1),C=createCanvas(720*resolution,1280*resolution),g=C.getContext('2d'),{sin,cos,PI}=Math,black='#1d1726',gold='#ffc967',faces={},bg={}
const codes={G:3,S:2,A:8,M:4,F:5,J:9}
async function face(id,e,a){
 let i=codes[id],key=id+e+a;if(faces[key])return
 let s=svg(i,i,e,0,0,true).replace(/<defs>.*?<\/defs>/,'<defs><radialGradient id="ivory" cx=".46" cy=".39" r=".61"><stop stop-color="#fffefd"/><stop offset=".57" stop-color="#fff4ec"/><stop offset=".86" stop-color="#e1cfd7"/><stop offset=".97" stop-color="#aaa6c5"/><stop offset="1" stop-color="#fffbee"/></radialGradient></defs>').replace('id="Reaction"',`id="Reaction" transform="translate(${a*132},10) scale(${a?.83:1},1)"`)
 if(id=='S')s=s.replaceAll('#f9bc5e','#ea6a74')
 faces[key]=await loadImage(new Resvg(s,{fitTo:{mode:'width',value:resolution>1?900:660}}).render().asPng())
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
 let walk=['walk','run','load'].includes(pose),cycle=t*(pose=='run'?13:7)+delay,step=walk?sin(cycle):0,breath=sin(t*3+delay),wet=e=='Cry',droop=['Sigh','Cry','Worried'].includes(e),talk=pose=='say'||pose=='yell'||pose=='call',m=pose=='fall'?Math.min(1,dt/2.6):mode=='proposal'&&id=='G'?.7:0
 let blink=(t+delay*1.2+id.charCodeAt(0)*.71)%3.8<.12
 let emo=blink?'Blink':talk&&beat>.018&&sin(t*29)>.02?(pose=='yell'?'Shout':'Talk'):e
 let woman='SMJ'.includes(id),shirt=({G:['#7bc1de','#2775a8','#143c66'],S:['#ffd0b9','#e46e6b','#a93350'],A:['#515066','#292635','#12121d'],M:['#cb7b91','#9e395c','#591845'],F:['#dab381','#997442','#58372e'],J:['#7ba5a4','#296368','#173747']})[id]
 at(x,y,z);if(mode!='bed')oval(0,350,91,11,'#14062644');let bob=breath*2-Math.abs(step)*8+m*127
 for(let i of [-1,1]){
 let foot=i*(23+step*51),lift=walk?Math.max(0,i*cos(cycle))*29:0
 line(`M${i*21} ${217+bob} Q${i*24+step*31*i+84*m} ${275+bob*.26-lift} ${foot+m*18} ${344-lift}`,black,7)
 oval(foot+i*5+18*m,344-lift,15,6,black)}
 g.translate(0,bob);g.rotate(walk?-.066:pose=='fall'?-.14*m:.016*breath)
 if(mode=='boss')shirt=['#556482','#23344a','#132334'];let f=grad(-56,120,54,130,...shirt)
 path(woman?'M-39 91Q0 70 39 91L35 153L59 235Q0 254 -59 235L-35 153Z':'M-43 90Q0 74 43 90L51 225Q0 233 -51 225Z',f,black,4)
 if(!woman){rect(-49,195,98,29,id=='G'?'#343c50':'#211e29',4);rect(-51,190,102,10,'#482d26',2);rect(-9,189,18,11,gold,2)}
 if(id=='A'||id=='J'||mode=='boss'){path('M-22 89L0 160L23 89Z','#f7eada');path('M0 97L10 117L0 150L-9 117Z','#ae2740');line('M-38 100L-24 119L-35 124L0 170L31 124L23 116L35 103','#928593',2)}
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
 if(pose=='wash'){h=i*28+22*sin(t*9);v=165+7*cos(t*7)}
 if(pose=='fall'){h=i*72;v=209}
 arm(i*50,133,h,v,i)
 if(id=='A'&&i==u)oval(h-13*i,v+5,7,10,gold)
 if(pose=='give'&&i==u)note(h,v-14,.45,.09)
 if(pose=='hold'&&i==u){rect(h-23,v-37,52,36,'#721830',6);band(h+3,v-39,.39)}
 }
 if(pose=='load'){at(0,161,1,.05*breath);rect(-76,-37,152,74,grad(0,-37,0,37,'#fff0cb','#c19360','#8d5c37'),12);rect(-73,-18,146,31,'#964638');txt('CEMENT',0,4,18);end()}
 if(pose=='wash'){oval(0,172,57,13,'#a6bedd');oval(0,167,55,10,'white');for(let i=0;i<9;i++)oval(-34+i*8+7*breath,155+sin(t*7+i)*9,6,6,'#d2faffbc')}
 at(0,breath*2,1,(droop?.105:-.04)*uSign(a)+.034*breath+(e=='Laugh'?.059*sin(16*t):0))
 g.drawImage(faces[id+emo+a],-159,-159,318,318)
 if(wet){for(let i of [-1,1]){let b=(dt*.72+(i+1)*.21)%1,Y=19+b*118,X=i*36+a*23;line(`M${X} 18q${i*7} 18 ${i*4} ${Math.min(40,b*110)}`,'#65c8ef99',4);oval(X+i*4,Y,4,7,'#7bcfee');oval(X+i*4-1,Y-3,1.5,2.5,'white')}}
 end()
 if(pose=='call'){at(95*(a||1),28,1,-.14);rect(-14,-32,28,67,'#161628',5);rect(-10,-29,20,59,'#373e53',3);oval(-4,-22,4,4,black);end()}
 if(pose=='drink'){at(29,62,1,-.3);rect(-17,-13,36,50,'#afeaffbb',4);rect(-15,2,32,32,'#60bde3aa');end()}
 if(pose=='shock')oval(30*(a||1),67,11,11,black)
 end()
}
function uSign(a){return a||1}
const shots=fs.readFileSync('shots.txt','utf8').trim().split('\n').map(r=>r.split(' '))
function render(T,i){
 t=T;g.reset();g.scale(resolution,resolution);g.lineCap='round';g.lineJoin='round';let [a,b,k,pose]=shots[i];scene=b;mode=k;start=+a;dt=t-a;let u=dt/(shots[i+1][0]-a);p=u*u*(3-2*u);beat=levels[Math.floor(24*t)]||0
 let sign=i%2?1:-1,room=['night','room','hall','door'].includes(b),flash=(t>=169&&t<180.93)||pose=='dream'||k=='proposal'||i>0&&start==215
 let shot=['close','say','yell','shock','call','side','drink'].includes(pose)
 let zoom=1+(shot?.15:.09)*(sign>0?p:1-p)+.09*Math.exp(-dt*6)
 at(360,525,zoom,.012*sin(t*1.57)+(pose=='shock'?-.06*(1-p):0));g.translate(-360,-525)
 let f=bg[b],wide=1280*f.width/f.height+(shot?380:65),h=wide*1.4,xx=360-wide/2+sign*(p-.5)*(wide-732)*.68
 g.drawImage(f,xx,(1280-h)*.42,wide,h)
 if(room)rect(-40,-40,800,1380,b=='night'?'#09164273':'#240e302b')
 if(b=='work')glow(610,190,390,'#ffeb9fbb')
 if(b=='shop'&&k!='reveal')glow(84,130,270,'#ffda854d')
 let act=(code,x,y,z,a,m='',v=.7)=>actor(code[0],code.slice(1),x,y,z,a,m,v)
 let pair=(a,b,pa='',pb='',y=432,z=1.53)=>{act(a,185,y,z,1,pa);act(b,535,y+16,z,-1,pb,1.61)}
 let table=()=>{rect(-20,727,770,240,grad(0,727,0,967,'#bc835b','#63332e','#291a29'));rect(-20,733,770,8,gold)}
 if(codes[k[0]]){
 let go=pose=='walk'||pose=='run',dir=k[0]=='S'?-1:1
 if(go){let z=1.53+.44*p;act(k,360+dir*(p-.5)*405,414-70*p,z,dir,pose)}
 else if(pose=='hold')act(k,350,398,2.2,dir,pose)
 else if(pose=='dream')act(k,360,466,2.36,-1)
 else act(k,360+sign*25,pose=='close'?537:468,pose=='close'?3.32:pose=='side'?2.74:2.49,['close','shock'].includes(pose)?0:dir,pose)
 }else switch(k){
 case 'load':act('GGrit',190+295*p,411+10*sin(t*7),1.69,1,'load');break
 case 'clean':act('GSigh',365,394,2,0,'wash');table();for(let j=0;j<7;j++){oval(118,769-15*j,104,18,'#9ea9bd');oval(118,764-15*j,106,17,'#fff5df')}break
 case 'plates':table();for(let a of [154,413,597])for(let j=0;j<10;j++){oval(a,767-j*21,127,29,'#8795ab');oval(a,760-j*21,127,22,'#e7e7e1');oval(a,760-j*21,99,15,'#bf8554')}break
 case 'scold':pair('MClench','GSigh','yell','',424,1.61);break
 case 'parents':pair('MClench','FSuspicious','yell','',465,1.83);break
 case 'gift':pair('GSmile','SSmile','reach','give',430,1.54);break
 case 'couple':pair('GWorried','SReady','reach','',430,1.64);break
 case 'cash':case 'save':
 rect(0,0,720,1280,'#0f0c2766');oval(360,869,242,56,'#12071999')
 rect(190,584,340,290,grad(190,0,530,0,'#222337','#a5a6a0','#555d62','#141824'),34)
 for(let y of [610,648,804,833])rect(187,y,346,11,grad(187,0,530,0,'#524b42','#ded9ce','#343034'),6)
 oval(360,582,170,45,'#c3bab1');oval(360,581,157,38,'#151520')
 for(let i=0;i<(t>80?7:3);i++)note(356+sin(i*4)*61,560-i*9,.75,.26*sin(i))
 if(k=='cash')note(360,392,2.83,-.12+.12*p)
 else {g.save();g.beginPath();g.rect(0,0,720,603);g.clip();note(360,310+420*p,1.65,-.3+.6*p);end()}
 band(360,722,1.65);break
 case 'bed':
 for(let X of [80,600])rect(X,757,37,309,'#45271f')
 rect(42,725,636,66,grad(0,725,0,791,'#9e643c','#452927'),9)
 for(let X=52;X<674;X+=28)rect(X,670,27,74,grad(0,670,0,744,'#f2c389','#a16837','#543722'),6)
 rect(412,667,222,50,'#9393ad',24)
 at(517,614,1,PI/2);act(start>200?'GSleep':'GWorried',0,0,1.09,0);end()
 path('M95 668Q169 599 238 602Q338 567 380 612L393 843Q236 877 87 834Z',grad(100,588,110,880,'#8aabc5','#394e72','#1f2944'),'#1b2338',4)
 for(let X=116;X<360;X+=34)line('M'+X+' 663l10 171','#c1eaf328',5)
 break
 case 'hands':case 'touch':{
 let d=k=='touch'?0:179*p
 rect(0,0,720,1280,'#30112440');line('M-30 260Q130 530 355 611',black,40);oval(343,610,55,47,black)
 line('M760 300Q570 630 '+(393+d)+' '+(610-90*p),black,40);oval(393+d,610-90*p,53,46,black)
 if(k=='touch'){line('M265 611l31 -57',gold,17);oval(282,581,28,28,gold);oval(282,581,21,21,'#1f3046');line('M281 565v16l13 6',gold,3)}
 break}
 case 'sale':pair('GSmile','JReady','hold','say');table();break
 case 'proposal':act('GLovestruck',175,456,1.54,1,'hold');act('SDelighted',521,353,1.65,-1);break
 case 'jewel':glow(396,429,137,'#fff9c73b');spark(402,427,21+16*sin(t*5));break
 case 'lovers':case 'reveal':case 'hide':{
 let X=k=='reveal'?830-487*p:k=='hide'?525:353
 act('ASmug',X-126,453,1.44,1,'hug');act('SLaugh',X+114,467,1.41,-1,'reach',1.2)
 if(k!='lovers'){act('GWorried',76-154*p,555,2.34,1);rect(-42,0,155,1280,grad(0,0,105,0,'#18101a','#784536','#ffdb88'))}
 break}
 case 'follow':case 'arrive':act('ASmug',322+80*p,464,1.15,-1,'walk');act('SSmile',503+80*p,475,1.1,-1,'walk',2);if(k=='follow')act('GFocus',75+56*p,655,2.16,1,'walk');break
 case 'number':rect(188,398,344,151,gold,18);rect(196,406,328,135,'#371e29',12);txt(t<190?'309':'308',360,510,99,gold);break
 case 'listen':case 'fall':
 rect(-70,793,880,600,grad(0,793,0,1270,'#191022','#4e3a49','#242235'))
 for(let x=-3;x<=4;x++)line('M'+(350+130*x)+' 795L'+(350+380*x)+' 1350','#180d1b88',4)
 rect(-70,775,880,26,'#362030')
 rect(-25,-30,233,1350,grad(0,0,200,0,'#090e20','#493444','#170e20'));act(k=='fall'?'GCry':'GWorried',371,404,1.55,-1,k);break
 case 'drop':case 'pickup':case 'found':{
 rect(-60,660,840,760,grad(0,660,0,1200,'#311524','#884339','#311524'))
 for(let j=0;j<5;j++)line('M-40 '+(670+j*98)+'h800','#35162188',3)
 let v=k=='pickup'?1-p:k=='found'?1:Math.min(1,4*u*u)-.16*Math.abs(sin(Math.max(0,u-.5)*PI*4))*(1-u)*2
 oval(375,834,89,13,'#10091570');band(322+53*v,120+645*v,1.93,k=='found'?.22:v*6.6)
 if(k=='pickup'){line('M780 -40L420 '+(65+644*v),black,36);oval(420,65+644*v,51,44,black)}
 break}
 case 'case':case 'pack':if(k=='pack')act('GFocus',351,356,1.57,1,'wash')
 rect(91,649,538,300,'#552921',36);rect(98,660,524,277,'#994c34',31);rect(278,577,164,110,'#311926',26);rect(293,593,134,70,'#a96142',18)
 for(let x of [170,501]){rect(x,650,46,293,'#482325');rect(x-4,715,54,28,gold,4)}break
 case 'phone':at(360+3*sin(56*t),537,1,-.14);rect(-184,-336,368,687,'#16151c',43);rect(-172,-324,344,660,grad(0,-324,0,336,'#284d61','#0c1321'),33);txt('MANILA',0,-120,49);txt('Incoming call',0,-72,25);oval(0,210,60+9*sin(8*t),60+9*sin(8*t),'#65e9a9');txt('☎',0,224,42,black);end();break
 case 'fuel':rect(0,240,720,127,'#122744');rect(0,352,720,14,gold);txt('MONTEVERDE',360,320,57,gold)
 for(let x of [132,360,588]){rect(x-72,570,144,411,'#e6e6e6',14);rect(x-71,695,142,286,'#0b3959');rect(x-55,593,110,81,'#161927',6);txt('₱ '+Math.floor(2000*p),x,639,19,'#98ef93');line(`M${x+63} 607q68 234 24 278q-23 19 -24 -125`,black,11);txt('M',x,834,67,gold)}break
 case 'boss':act('GFocus',360,608,2.17,0);break
 case 'logo':rect(0,0,720,1280,'#080e2188');txt('MONTEVERDE',360,514,70,gold);txt('G L O B A L   E N E R G Y',360,571,28);break
 }
 end()
 if(flash){rect(0,0,720,1280,'#ffb33c30');glow(130,40,540,'#ffefbabb')}
 for(let n=0;n<18;n++){let x=(97*n+30*sin(t*.69+n)+715)%720,y=(n*153+1280-19*t%1280+1280)%1280;oval(x,y,1+n%4,1+n%4,'#ffe8ad55')}
 let shade=g.createRadialGradient(360,546,300,360,546,765);shade.addColorStop(0,'#12082300');shade.addColorStop(1,'#0d061870');rect(0,0,720,1280,shade)
 rect(0,823,720,457,grad(0,823,0,1280,'#10071d00','#0d081965','#0a071983'))
 if(t>307)txt('P I T O N G   A R A W',360,171,32,gold)
}
const pcm=new Int16Array(require('child_process').execFileSync('ffmpeg',['-v','error','-i','voice.mp3','-ar','12000','-f','s16le','-'],{maxBuffer:1e7}).buffer)
const levels=Array.from({length:7440},(_,i)=>pcm.subarray(i*500,i*500+500).reduce((s,x)=>s+Math.abs(x),0)/16384000)
async function main(){
 for(let k of new Set(shots.slice(0,-1).map(s=>s[1])))bg[k]=await loadImage('plates/'+k+'.jpg')
 for(let id in codes)for(let e of Object.keys(data.faces))for(let a of [-1,0,1])if(id=='G'||id=='S'||'Ready Smile Focus Talk Shout Blink Clench Suspicious Startled Smug'.split(' ').includes(e))await face(id,e,a)
 if(process.argv[2]=='test'){
 for(let i=0;i<shots.length-1;i++){let T=(Number(shots[i][0])+Number(shots[i+1][0]))/2;render(T,i);fs.writeFileSync('/tmp/screen/'+shots[i][0]+'.jpg',C.toBuffer('image/jpeg',90))}
 return}
 for(let n=0;n<7440;n++){
 if(process.argv[2]=='fix'&&!['bed','listen','fall','drop','found','pickup'].includes(shots[shots.findLastIndex(r=>n/24>=r[0])][2]))continue
 let t=n/24;render(t,shots.findLastIndex(r=>t>=r[0]));if(n%480==0)console.error(n/24)
 if(!process.stdout.write(Buffer.from(C.data())))await new Promise(r=>process.stdout.once('drain',r))
 }
}
main().catch(e=>{console.error(e);process.exit(1)})
