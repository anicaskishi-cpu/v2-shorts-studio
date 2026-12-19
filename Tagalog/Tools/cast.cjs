const fs=require('fs'),{Resvg}=require('@resvg/resvg-js'),read=n=>fs.readFileSync('../../CastV2/source/'+n,'utf8'),j=n=>JSON.parse(read(n+'.json')),r=j('roster'),data={people:r.map(([n])=>j(n)),faces:j('expressions')};
const {svg}=Function('data',read('art.js')+';return {svg}')(data)
let defs='<radialGradient id="ivory" cx=".46" cy=".41" r=".59" fx=".36" fy=".23">'+['fffefa','fff9f3','f8edf0','d5d1e4','abaecb','ececff'].map((c,i)=>'<stop offset="'+[0,.48,.7,.87,.96,1][i]+'" stop-color="#'+c+'"/>').join('')+'</radialGradient>'
let lights=[[.24,.29,.13,.064,.96],[.36,.21,.039,.028,.99],[.8,.69,.08,.15,.68],[.43,.89,.22,.033,.72]]
lights.forEach(([x,y,w,h,a],i)=>defs+='<radialGradient id="g'+i+'" cx="0" cy="0" r="1" gradientTransform="translate('+x+' '+y+') rotate(-28) scale('+w+' '+h+')"><stop stop-color="white" stop-opacity="'+a+'"/><stop offset=".74" stop-color="white" stop-opacity="'+a*.85+'"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>')
for(let i of [3,5,7])for(let emo of 'Blink Smile Focus Laugh Talk Shout Worried Startled Suspicious Panic SideEye Smug Sigh Delighted Round'.split(' ')){
let s=svg(i,i,emo,0,i==5?4:-4,false).replace(/<g id="Arms".*$/,'</g></svg>')
s=s.replace(/<defs>.*?<\/defs>/,'<defs>'+defs+'</defs>').replace(/<path[^>]*url\(#ivory\)[^>]*\/>/,p=>p+lights.map((_,k)=>p.replace('#ivory','#g'+k)).join(''))
fs.writeFileSync("generated/"+i+emo+".png",new Resvg(s,{fitTo:{mode:"width",value:720}}).render().asPng())}
