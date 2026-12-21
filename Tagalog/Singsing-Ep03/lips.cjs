// V2 closeup viewBox is 1520 units wide. Keep the eye/brow paths intact.
const cuts={Blink:[0],Smile:[0],Sigh:[2,3,4],Ready:[4],Deadpan:[2],Clench:[2,3,4,5,6,7,8],Focus:[2],Cry:[0],Startled:[6],Worried:[2]}
const forms={rest:[41,0,0,0],mbp:[51,0,0,0],a:[69,62,.28,.34],e:[75,35,.48,.21],i:[84,21,.68,.08],o:[44,57,.04,.19],u:[30,33,0,.12],fv:[57,16,.94,0],cons:[53,15,.48,0]}
function prepare(faces){
 for(let [name,indices] of Object.entries(cuts)){
 let i=0
 faces[name+'Base']=faces[name].replace(/<path[^>]*\/>/g,part=>indices.includes(i++)?'':part)
 }
}
function draw(g,direction,cue){
 const [from,to=from,mix=0,strength=1]=cue
 const v=forms[from].map((x,j)=>x+(forms[to][j]-x)*mix)
 let [w,h,teeth,tongue]=v;h*=.63+.37*strength
 g.save();g.scale(318/1520,318/1520);g.translate(132*direction,120);g.scale(direction?.83:1,1)
 g.fillStyle='#211421';g.strokeStyle='#211421';g.lineWidth=12;g.lineCap='round';g.beginPath()
 if(h<4){g.moveTo(-w,1);g.quadraticCurveTo(0,-5,w,1);g.stroke()}
 else{
 g.ellipse(0,0,w,h,0,0,Math.PI*2);g.fill();g.stroke();g.clip()
 g.fillStyle='#fff5e6';g.fillRect(-w,-h,w*2,h*teeth*1.4)
 g.fillStyle='#df777c';g.beginPath();g.ellipse(0,h*1.06,w*.83,h*tongue*1.55,0,0,Math.PI*2);g.fill()
 }
 g.restore()
}
module.exports={prepare,draw,forms}
