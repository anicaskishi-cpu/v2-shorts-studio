const fs=require('fs'),{createCanvas,loadImage,Path2D}=require('@napi-rs/canvas'),{Resvg}=require('@resvg/resvg-js')
const read=n=>fs.readFileSync('../../CastV2/source/'+n,'utf8'),j=n=>JSON.parse(read(n+'.json')),data={people:j('roster').map(([n])=>j(n)),faces:j('expressions')},svg=Function('data',read('art.js')+';return svg')(data)
const resolution=Number(process.env.SCALE||1),C=createCanvas(720*resolution,1280*resolution),g=C.getContext('2d'),{sin,cos,PI}=Math,black='#1d1726',gold='#ffc967',faces={},bg={}
for(const key of ['Deadpan','Focus','Cry','Worried','Startled','Ready']){
 let v=data.faces[key],index=0
 let mouth='<ellipse fill="#211521" cx="0" cy="111" rx="44" ry="31"/><ellipse fill="#ad5c65" cx="0" cy="127" rx="24" ry="9"/>'
 data.faces[key+'Open']=v.replace(/<path[^>]*\/>/g,part=>/d="M(39,110|-68,133)/.test(part)?mouth:part)
 if(!data.faces[key+'Open'].includes('<ellipse fill="#211521"'))data.faces[key+'Open']=data.faces.WorriedOpen||v
}
const codes={G:3,S:2,A:8,M:4,F:5,J:9,D:6,B:1}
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
 let emo=blink?'Blink':talk&&beat>.018&&sin(t*29)>.02?(pose=='yell'?'Shout':data.faces[e+'Open']?e+'Open':'Talk'):e
 let woman='SMJ'.includes(id),shirt=({G:['#7bc1de','#2775a8','#143c66'],S:['#ffd0b9','#e46e6b','#a93350'],D:['#596887','#202535','#101421'],B:['#454254','#151a23','#090a0e'],A:['#515066','#292635','#12121d'],M:['#cb7b91','#9e395c','#591845'],F:['#dab381','#997442','#58372e'],J:['#7ba5a4','#296368','#173747']})[id]
 at(x,y,z);if(mode!='bed')oval(0,350,91,11,'#14062644');let bob=breath*2-Math.abs(step)*8+m*127
 for(let i of [-1,1]){
 let foot=i*(23+step*51),lift=walk?Math.max(0,i*cos(cycle))*29:0
 line(`M${i*21} ${217+bob} Q${i*24+step*31*i+84*m} ${275+bob*.26-lift} ${foot+m*18} ${344-lift}`,black,7)
 oval(foot+i*5+18*m,344-lift,15,6,black)}
 g.translate(0,bob);g.rotate(walk?-.066:pose=='fall'?-.14*m:.016*breath)
 if(mode=='boss')shirt=['#556482','#23344a','#132334'];let f=grad(-56,120,54,130,...shirt)
 path(woman?'M-39 91Q0 70 39 91L35 153L59 235Q0 254 -59 235L-35 153Z':'M-43 90Q0 74 43 90L51 225Q0 233 -51 225Z',f,black,4)
 if(!woman){rect(-49,195,98,29,id=='G'?'#343c50':'#211e29',4);rect(-51,190,102,10,'#482d26',2);rect(-9,189,18,11,gold,2)}
 if('ADBJ'.includes(id)||mode=='boss'){path('M-22 89L0 160L23 89Z','#f7eada');path('M0 97L10 117L0 150L-9 117Z','#ae2740');line('M-38 100L-24 119L-35 124L0 170L31 124L23 116L35 103','#928593',2)}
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
 arm(i*50,133,h,v,i)
 if(id=='A'&&i==u)oval(h-13*i,v+5,7,10,gold)
 if(pose=='give'&&i==u)note(h,v-14,.45,.09)
 if(pose=='hold'&&i==u){rect(h-23,v-37,52,36,'#721830',6);band(h+3,v-39,.39)}
 }
 if(pose=='load'){at(0,161,1,.05*breath);rect(-76,-37,152,74,grad(0,-37,0,37,'#fff0cb','#c19360','#8d5c37'),12);rect(-73,-18,146,31,'#964638');txt('CEMENT',0,4,18);end()}
 if(false){oval(0,172,57,13,'#a6bedd');oval(0,167,55,10,'white');for(let i=0;i<9;i++)oval(-34+i*8+7*breath,155+sin(t*7+i)*9,6,6,'#d2faffbc')}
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

 let [dx,dy,dz]=cam(...(shot?[474,549]:k=='convoy'||k=='motor'?[1543,1637]:i%2?[320,473]:[550,598]),u)
 let zoom=1.055+Math.min(.19,Math.hypot(dx,dy,dz)*.51)
 at(360+20*Math.tanh(dx),525+32*Math.tanh(dz),zoom,.009*Math.tanh(dx));g.translate(-360,-525)
 let f=bg[b],wide=1280*f.width/f.height+(shot?380:65),h=wide*1.4,xx=360-wide/2+sign*(p-.5)*(wide-732)*.68
 g.drawImage(f,xx,(1280-h)*.42,wide,h)
 if(b=='city'&&t>202)street()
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
 case 'title':rect(-60,-60,860,1500,'#0d0a1bda');band(360,456,2+.3*p,-.27);txt('ANG WAKAS',360,697,65,gold);txt('E P I S O D E   2',360,769,29);break
case 'packin':act('GWorried',360,354,1.9,1,'wash');rect(21,742,678,271,'#512534',35);for(let i=0;i<3;i++)rect(101,745-i*44-(i==2?65*(1-p):0),501,62,['#acc5d8','#f8d4ac','#587da7'][i],28);rect(21,780,678,228,'#954938',19);for(let x of [119,528])rect(x,780,59,229,'#361925');break
case 'ask':pair('GWorried','SWorried','','say');break
case 'ringhand':act('SWorried',360,393,2.14,-1,'hold');break
case 'finger':rect(-100,-100,920,1600,'#220d2194');line('M-40 923L324 625',black,34);oval(320,621,71,71,black);glow(390,488,210,'#ffd46475');band(384,535,2.76,-.35+.46*p);break
case 'tin':case 'tinclose':case 'open':
 rect(-80,511,880,479,'#21152a77');for(let x=-1;x<18;x++)rect(x*44,312,42,136,grad(0,312,0,448,'#efc282','#754326'),8)
 rect(-50,428,840,69,'#562e27');for(let x of [22,617])rect(x,490,80,450,'#402221')
 at(364,760,k=='tin'?.68:1);rect(-160,-132,320,250,grad(-160,0,160,0,'#413539','#c6c5aa','#504847'),23);oval(0,-130,160,36,'#171322')
 if(k=='open')rect(-98,-130-99*p,165,96*p,'#fff0be')
 oval(k=='open'?185*p:0,-135-(k=='open'?195*p:0),164,36,'#b9b9ae');end();break
case 'shake':case 'receipt':paper('RESIBO','1  ×  SINGSING');break
case 'envelope':case 'letter':paper('Mahal kong Sofia,','Sampung taon…');break
case 'writing':act('GWorried',355,367,1.81,1);table();rect(157,742,436,118,'#fff2ce');line('M311 784l'+(69+45*p)+' -116','#282036',13);break
case 'question':paper('Sofia,','Pakakasalan mo ba ako?');break
case 'dinner':pair('ASmug','SSmile');table();for(let x of [175,521]){oval(x,760,126,35,'#fff5d4');oval(x,750,85,23,'#ad5d37')}break
case 'sit':act('SCry',353,461+233*p,1.55,-1,'fall');break
case 'papag':for(let i=0;i<21;i++)rect(30+i*32,624,31,112,'#b2875b');rect(30,736,672,65,'#543224');act('GSigh',358,418,1.58,1);break
case 'dial':rect(156,214,408,729,'#111323',44);rect(170,230,380,684,grad(0,233,0,912,'#467a89','#17172c'),35);txt('PAPA',360,440,57);txt('Tumatawag…',360,506,28);oval(360,797,46,46,'#d34141');break
case 'office':case 'father':case 'dad':rect(-80,-100,880,1560,'#0d182f77');act('DCry',360,465,k=='office'?1.69:2.61,-1,'call');if(k=='office')table();break
case 'sunday':case 'gate':glow(410,173,411,'#fffed899');if(k=='sunday')txt('LINGGO',360,611,74);break
case 'leave':act('GReady',230+167*p,396,1.48,1,'walk');rect(266+167*p,667,224,161,'#783d31',15);rect(336+167*p,645,77,25,'#452432',10);break
case 'rival':pair('ASmug','SReady');break
case 'mock':pair('GDeadpan','ASmug','','say');break
case 'convoy':for(let i=3;i>=0;i--)car(940-i*343-563*p,697-i*68,.43-i*.055);break
case 'motor':car(870-1000*p,692,1.27);break
case 'stop':car(612-251*p,736,.82);break
case 'family':act('MStartled',126,449,1.18,1);act('FStartled',571,418,1.17,-1);act('SStartled',355,545,1.54,0);break
case 'guards':case 'lineup':case 'meet':case 'bow':case 'salute':
 car(350,719,.79)
 for(let j=0;j<3;j++){
 let bow=k=='bow'?Math.min(1,p*2):k=='salute'?1:0
 at(161+j*175+(k=='guards'?103*(1-p):0),832,1,-.32*bow)
 act('BFocus',0,-307+45*bow,.9,-1,k=='guards'?'walk':k=='salute'?'say':'',j);end()}
 if(['meet','bow','salute'].includes(k))act('GFocus',85,569,1.4,1);break
case 'phonefall':act('SStartled',349,391,1.94,0,'shock');at(529,544+675*p,1,4*p);rect(-33,-69,66,138,'#151824',10);rect(-28,-64,56,125,'#768196',7);end();break
case 'emblem':case 'brand':car(360,576,k=='brand'?2.98:1+1.98*p);break
case 'turn':act('GFocus',360,488,2.6,p<.32?-1:p<.76?0:1);break
case 'endcard':rect(-100,-100,990,1600,'#100c1b');band(360,475,1.7,.24);txt('ITUTULOY…',360,682,64,gold);break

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
 if((t>=54.9&&t<72.5)||(t>=77.5&&t<99.6)||(t>=132.7&&t<141.2)||t>=170&&t<172){rect(0,0,720,1280,'#ffb33c30');glow(130,40,540,'#ffefbabb')}
 for(let n=0;n<18;n++){let x=(97*n+30*sin(t*.69+n)+715)%720,y=(n*153+1280-19*t%1280+1280)%1280;oval(x,y,1+n%4,1+n%4,'#ffe8ad55')}
 let shade=g.createRadialGradient(360,546,300,360,546,765);shade.addColorStop(0,'#12082300');shade.addColorStop(1,'#0d061870');rect(0,0,720,1280,shade)
 rect(0,823,720,457,grad(0,823,0,1280,'#10071d00','#0d081965','#0a071983'))
 if(false)txt('P I T O N G   A R A W',360,171,32,gold)
}
const pcm=new Int16Array(require('child_process').execFileSync('ffmpeg',['-v','error','-i','voice.mp3','-ar','12000','-f','s16le','-'],{maxBuffer:2e7}).buffer)
const levels=Array.from({length:6562},(_,i)=>pcm.subarray(i*500,i*500+500).reduce((s,x)=>s+Math.abs(x),0)/16384000)
const cam=require('./camera.cjs')
function street(){
 rect(-100,-120,920,1600,grad(0,0,0,1280,'#487fb6','#ffe1ac','#927764'))
 glow(564,224,280,'#fffcd4bd')
 for(let i=-1;i<10;i++){let x=i*93,y=370+76*sin(i*5)
 rect(x,y,97,400,'#8b9da2');for(let j=0;j<5;j++)rect(x+15,y+22+38*j,56,18,'#bbcac8')}
 for(let i=-1;i<25;i++)oval(i*39,468+32*sin(i*4),68,68,grad(0,382,0,562,'#cbd678','#48652d','#224231'))
 rect(-80,505,900,320,'#e7c192');for(let i=0;i<43;i++)rect(-60+i*21,532,7,220,'#ae7e5e')
 for(let x of [12,303,623]){rect(x,466,60,347,grad(x,0,x+60,0,'#ffe7bd','#bd8a60'));rect(x-8,462,76,15,'#8a5741')}
 path('M-90 411L235 235L547 415Z','#814735');path('M-70 410L230 260L486 410L486 514H-70Z','#ffda9e')
 rect(75,404,241,102,'#355064');for(let i=0;i<5;i++)rect(70+i*60,402,9,105,'#82583d')
 for(let x of [19,692]){rect(x,153,22,655,'#584031');for(let i=0;i<29;i++)oval(x+112*sin(i*3),225+97*cos(i*2),60,49,i%2?'#728a3c':'#4b6c33')}
 rect(-100,781,920,700,grad(0,781,0,1360,'#605968','#ad9787','#645767'));rect(-100,799,920,18,'#ffd995')
}
function car(x,y,z){
 at(x,y,z);oval(0,140,432,41,'#1d122bab')
 for(let h of [-268,260]){oval(h,89,74,79,'#141420');oval(h,89,52,54,'#647183');oval(h,89,46,46,'#171725');for(let j=0;j<10;j++){at(h,89,1,j*.628);rect(-3,0,6,45,'#bdc6ce');end()}oval(h,89,11,11,gold)}
 path('M-426 78Q-449 -42 -401 -61L-242 -95Q-164 -206 -82 -209L114 -209Q161 -207 275 -96L395 -68Q433 -41 425 72L347 87Q321 -84 267 -77Q182 -76 172 90H-178Q-184 -73 -265 -75Q-342 -77 -357 86Z',grad(0,-209,0,97,'#444f66','#09111f','#50586a','#090b15','#1b2439'),'#101321',5)
 path('M-209 -96Q-139 -191 -78 -191H107Q152 -190 233 -99Z',grad(0,-190,0,-90,'#99bacb','#213046','#0e1623'),'#bbbfcc',5)
 rect(-8,-192,19,94,'#151727');rect(-168,-48,37,6,'#dedeea');rect(103,-48,37,6,'#dedeea')
 rect(-410,-44,62,17,'#fff6cb',7);glow(-397,-39,94,'#fff0ad99');rect(379,-49,37,19,'#ff3c37')
 txt('M',0,-19,48,gold);txt('MONTEVERDE',0,8,22,gold);txt('GLOBAL ENERGY',0,28,13)
 end()
}
function paper(a,b){
 at(360,548,1,-.08+.11*p+(mode=='shake'?.028*sin(41*t):0))
 rect(-265,-340,540,713,'#210e2477',10);rect(-271,-355,535,711,grad(0,-345,0,355,'#fff5cc','#fffbee','#dfbf93'),8)
 for(let y=-180;y<300;y+=39)rect(-226,y,448,2,'#87684733')
 txt(a,0,-222,36,'#522d32');txt(b,0,18,31,'#593443');txt('Gabriel',133,248,30,'#774340')
 oval(-255,141,33,55,black);oval(258,141,33,55,black);end()
}

async function main(){
 for(let k of new Set(shots.slice(0,-1).map(s=>s[1])))bg[k]=await loadImage('../04-Singsing/plates/'+k+'.jpg')
 for(let id in codes)for(let e of Object.keys(data.faces))for(let a of [-1,0,1])if(e.endsWith('Open')||id=='G'||id=='S'||id=='D'||'Ready Smile Focus Talk Shout Blink Clench Suspicious Startled Smug'.split(' ').includes(e))await face(id,e,a)
 if(process.argv[2]=='test'){
 for(let i=0;i<shots.length-1;i++){let T=(Number(shots[i][0])+Number(shots[i+1][0]))/2;render(T,i);fs.writeFileSync('/tmp/screen/'+shots[i][0]+'.jpg',C.toBuffer('image/jpeg',90))}
 return}
 for(let n=0;n<6562;n++){
 if(process.argv[2]=='fix'&&!['bed','listen','fall','drop','found','pickup'].includes(shots[shots.findLastIndex(r=>n/24>=r[0])][2]))continue
 let t=n/24;render(t,shots.findLastIndex(r=>t>=r[0]));if(n%480==0)console.error(n/24)
 if(!process.stdout.write(Buffer.from(C.data())))await new Promise(r=>process.stdout.once('drain',r))
 }
}
main().catch(e=>{console.error(e);process.exit(1)})
