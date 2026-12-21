const curves=require('../09-Niyog/reference/camera-keys-v07.json').objects.slice(0,3).map(o=>o.keys)
function sample(keys,f){
 let i=keys.findLastIndex(k=>k.frame<=f),a=keys[i],b=keys[i+1]
 if(a.interpolation==='CONSTANT'||!b)return a.value
 function bez(t,x,y,z,w){let v=1-t;return v*v*v*x+3*v*v*t*y+3*v*t*t*z+t*t*t*w}
 let l=0,h=1
 for(let j=0;j<17;j++){let t=(l+h)/2;if(bez(t,a.frame,a.right[0],b.left[0],b.frame)<f)l=t;else h=t}
 return bez(l,a.value,a.right[1],b.left[1],b.value)
}
module.exports=(a,b,u)=>{
 let f=a+(b-a)*u
 return curves.map(c=>sample(c,f)-sample(c,a))
}
