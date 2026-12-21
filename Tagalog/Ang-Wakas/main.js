async function main(){
 const test=process.argv[2]==='test'
 const keys=new Set(lists.flatMap(list=>list.slice(0,-1).map(x=>x[1])))
 async function plate(k){
 let file='plates/'+k+'.jpg'
 while(!test&&!fs.existsSync(file))await new Promise(ok=>setTimeout(ok,1000))
 if(test&&k=='gate'&&!fs.existsSync(file))file='plates/home.jpg'; if(!fs.existsSync(file))file=fs.existsSync('../04-Singsing/'+file)?'../04-Singsing/'+file:'../Singsing-Ep03/'+file
 bg[k]=await loadImage(file)
 }
 for(let id in codes)for(let e of Object.keys(data.faces))for(let a of [-1,0,1])if(e.endsWith('Base')||'ILAMGSDJ'.includes(id)||'Ready Smile Focus Talk Shout Blink Clench Suspicious Startled Smug'.split(' ').includes(e))await face(id,e,a)
 for(let [e,l,r,out] of cuts){
 ep=e;shots=lists[e-1];cues=mouths[e-1]
 const frames=test?shots.slice(0,-1).map((x,i)=>Math.floor((+x[0]+ +shots[i+1][0])*12)).filter(n=>n>=l&&n<r):Array.from({length:r-l},(_,i)=>l+i)
 for(let n of frames){
 let t=n/24,i=shots.findLastIndex(row=>t>=row[0]),k=shots[i][1]
 if(!bg[k])await plate(k)
 render(t,i)
 if(test){fs.writeFileSync('/dev/shm/wide/test/'+String(out+n-l).padStart(5,'0')+'.jpg',C.toBuffer('image/jpeg',90));continue}
 if((out+n-l)%480===0)console.error((out+n-l)/24)
 if(!process.stdout.write(Buffer.from(C.data())))await new Promise(r=>process.stdout.once('drain',r))
 }
 }
}
main().catch(e=>{console.error(e);process.exit(1)})
