const definitions='<defs><linearGradient id="ivory" x1="0" y1=".75" x2=".6" y2=".46"><stop stop-color="#d4cddd"/><stop offset=".45" stop-color="#f6f2f8"/><stop offset="1" stop-color="#fffdfb"/></linearGradient></defs>';
// Ivory paper is sandwiched between its dark backing and hand-drawn outline.
for (const castMember of data.people){
 const layers=castMember.head.match(/<path[^>]*\/>/g);
 const base=layers.findIndex(l=>l.includes('url(#ivory)'));
 if(base<1)throw Error('Missing head contour');
 castMember.back=layers.slice(0,base-1).join('');
 castMember.faceShape=layers.slice(base-1,base+2).join('');
 castMember.front=layers.slice(base+2).join('');
}
const gestures=['Rest','Wave','Hands on hips','Shrug','Point','Cheer','Brace','Thinking','Slump','Gasp'];
const accents=['Rest','Wave','Hands on hips','Gasp','Thinking','Brace','Gasp','Point','Rest','Rest','Slump','Point','Thinking','Wave','Shrug','Rest','Brace','Thinking','Wave','Cheer','Slump','Gasp','Slump','Hands on hips'].map(g=>gestures.indexOf(g));
const portraitPose=[1,2,9,6,7,5,9,1,2,7,4,9,4,5];
const tilt=[0,-6,5,-5,-6,6,-6,4,0,1,9,-7,8,-5,0,2,-5,6,-7,-8,7,5,12,-4];
function cutout(head,wardrobe,emotion,gesture=0,roll=0,close=false,style=head){
 const h=data.people[head],top=data.people[wardrobe],m=data.faces[emotion];
 const lines=(d,w=39)=>'<path fill="none" stroke="#1d1924" stroke-linecap="round" stroke-linejoin="round" stroke-width="'+w+'" d="'+d+'"/>';
 const hand=(d,x,y)=>lines(d)+'<ellipse cx="'+x+'" cy="'+y+'" rx="50" ry="47" fill="#1d1924"/>';
 const rest=hand('M205 -916 Q355 -674 321 -172',321,-172);
 const hips=hand('M204 -914 Q727 -554 188 -494',188,-494);
 const up=hand('M203 -912 Q551 -856 657 -1338',657,-1338);
 const down=hand('M196 -921 Q354 -562 354 -118',354,-118);
 const palms=hand('M201 -897 Q453 -252 687 -733',687,-733);
 const fist=hand('M201 -913 Q499 -242 412 -865',412,-865);
 const cheek=hand('M215 -893 Q580 -267 365 -1200',365,-1200);
 const think=hand('M198 -898 C684 -305 437 -718 97 -1105',97,-1105);
 const point=hand('M195 -919 Q378 -710 775 -905',775,-905);
 const sides=[[rest,rest],[rest,up],[hips,hips],[palms,palms],[hips,point],[up,up],[fist,fist],[hips,think],[down,down],[cheek,cheek]][gesture];
 const drop=[0,0,0,19,0,-35,94,10,60,42][gesture];
 const step=[0,21,42,49,55,55,97,22,6,56][gesture];
 let legs='';
 for(const dir of [-1,1])legs+='<g transform="scale('+dir+' 1)">'+lines('M104 '+(-879+drop)+' Q'+(127+step*1.3)+' -394 '+(117+step)+' -40 l74 21',32)+'</g>';
 const hair=data.people[style];
 const face='<g id="Head" transform="rotate('+roll+')"><g id="HairBack">'+hair.back+'</g><g id="Contour">'+h.faceShape+'</g><g id="HairFront">'+hair.front+'</g><g id="Reaction">'+m+'</g></g>';
 if(close)return face;
 return '<g id="Legs">'+legs+'</g><g transform="translate(0 '+(-810+drop)+')"><g id="Clothing">'+top.outfit+'</g><g transform="translate(0 -1480)">'+face+'</g><g id="Arms"><g transform="scale(-1 1)">'+sides[0]+'</g>'+sides[1]+'</g></g>';
}
function svg(head,wardrobe,emotion,gesture,roll,close=false,style=head){
 const sizes=close?'width="1280" height="1280" viewBox="-760 -760 1520 1520"':'width="1080" height="1920" viewBox="-900 -3110 1800 3200"';
 return '<svg xmlns="http://www.w3.org/2000/svg" '+sizes+'>'+definitions+cutout(head,wardrobe,emotion,gesture,roll,close,style)+'</svg>'
}
