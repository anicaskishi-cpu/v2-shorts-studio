const fs0=require('fs'),src=fs0.readFileSync('dialogue.cjs','utf8')
eval(src.slice(0,src.indexOf('async function main'))+`
;(async()=>{
 let out=createCanvas(900,480),q=out.getContext('2d')
 q.fillStyle='#1b2439';q.fillRect(0,0,900,480)
 let i=0
 for(const [id,e,a] of [['G','Focus',1],['S','Cry',0]]){
 await face(id,e+'Base',a)
 for(let shape of ['mbp','a','e','i','o','u','fv','rest','cons']){
 let x=i%9*100+50,y=Math.floor(i/9)*240+111
 q.save();q.translate(x,y);q.scale(.47,.47);q.drawImage(faces[id+e+'Base'+a],-159,-159,318,318);lips.draw(q,a,[shape]);q.restore()
 q.font='16px sans-serif';q.textAlign='center';q.fillStyle='white';q.fillText(shape,x,y+96);i++
 }
 }
 fs.writeFileSync('Lip-test.png',out.toBuffer('image/png'))
})()`)
