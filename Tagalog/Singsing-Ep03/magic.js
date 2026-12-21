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
