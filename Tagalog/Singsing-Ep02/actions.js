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
