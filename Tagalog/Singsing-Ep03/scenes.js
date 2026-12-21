case 'badge':rect(-50,416,820,227,'#0d1327dd');txt('MONTEVERDE',360,522,66,gold);txt('G L O B A L   E N E R G Y',360,584,25);break
case 'mock3':pair('GFocus','AStartled','say','');break
case 'carview':case 'view':break
case 'fatherpair':pair('DWorried','GReady','reach','');break
case 'embrace':act('DCry',176+96*p,458,1.54,1,'hug');act('GCry',545-99*p,491,1.42,-1,'hug');break
case 'lesson':pair('LReady','GFocus','reach','',475,1.39);break
case 'mentor':act('LReady',357,429,2.14,1,'say');break
case 'quarrel':pair('GClench','DWorried','yell','');break
case 'lunch':pair('GWorried','SSmile','reach','givefood');at(407-100*p,666,1);rect(-72,-42,144,66,'#477690',15);oval(0,-33,66,22,'#fff2d1');oval(24,-37,27,14,'#aa5032');end();break
case 'charm':case 'twin':
 if(k=='twin')act('IWorried',355,360,1.91,-1)
 else rect(-90,-90,940,1600,'#0b1228bd')
 seal(360,k=='twin'?603:566,k=='twin'?.43:1.39,.65+t*.14);break
case 'quake':g.drawImage(f,-99+13*sin(t*69),-40,910,1450);glow(351,694,360,'#52f6ec66');break
case 'sparkup':case 'orbit':case 'meditate':case 'breathe':case 'release':{
 let q=k=='release'?p:k=='sparkup'?.4:.06
 rect(-120,-120,980,1640,'#07143977')
 for(let n=0;n<4;n++)aura(360,718,182+53*n+q*310,t+n,.26)
 act(k=='release'&&p>.62?'GFocus':'GBlink',360,409-41*p,1.64,0)
 let y=717-120*Math.sin(p*Math.PI)
 glow(360,y,133+q*181,'#43fffba8')
 for(let j=0;j<65;j++){
 let a=t*2+j*2.4,d=86+j*4+q*265,x=360+cos(a)*d,Y=709-((j*19+t*103)%704)+34*sin(a)
 spark(x,Y,3+j%8,j%3?gold:'#83fff2')}
 if(k=='release'){seal(360,565,.75+p*3.8,t);glow(360,596,390,'#ffde847d')}
 else seal(360,y,.32,t);break}
case 'away':act('SCry',359,437,1.8,0,'hold');break
case 'sec':act('JReady',363,442,2.21,-1,'say');break
case 'boss3':act('GFocus',360,396,1.85,0,'say');table();break
case 'file':case 'marriage':paper(k=='file'?'MONTEVERDE':'KASAL',k=='file'?'Marco Villareal':'Marco   &   Isabella');break
case 'knock':act('GStartled',406,441,2.03,-1,'shock');break
