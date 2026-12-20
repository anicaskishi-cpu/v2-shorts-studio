const fs=require('fs'),{Resvg}=require('@resvg/resvg-js'),read=n=>fs.readFileSync('../../CastV2/source/'+n,'utf8'),j=n=>JSON.parse(read(n+'.json')),r=j('roster'),data={people:r.map(([n])=>j(n)),faces:j('expressions')};
const {svg}=Function('data',read('art.js')+';return {svg}')(data)
let defs='<radialGradient id="ivory" cx=".46" cy=".41" r=".59" fx=".36" fy=".23">'+['fffefa','fff9f3','f8edf0','d5d1e4','abaecb','ececff'].map((c,i)=>'<stop offset="'+[0,.48,.7,.87,.96,1][i]+'" stop-color="#'+c+'"/>').join('')+'</radialGradient>'
let lights=[[.24,.29,.13,.064,.96],[.36,.21,.039,.028,.99],[.8,.69,.08,.15,.68],[.43,.89,.22,.033,.72]]
lights.forEach(([x,y,w,h,a],i)=>defs+='<radialGradient id="g'+i+'" cx="0" cy="0" r="1" gradientTransform="translate('+x+' '+y+') rotate(-28) scale('+w+' '+h+')"><stop stop-color="white" stop-opacity="'+a+'"/><stop offset=".74" stop-color="white" stop-opacity="'+a*.85+'"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>')
let parts={Ready:[4],Focus:[2],Smug:[4],Smile:[0],Blink:[0],Worried:[2],Suspicious:[4],Startled:[6],Laugh:[2,3,4],SideEye:[2],Delighted:[4,5]}
const wanted=JSON.parse(fs.readFileSync('../07-Niyog/poses.json'))
for(let name of wanted){if(!name.includes('_5'))continue;if(fs.existsSync("faces/"+name+".png"))continue;
 let [a,ie,mouth]=name.split("_"),emo=ie.slice(1),i=+ie[0];a=+a
 let eye=data.faces[emo].match(/<path[^>]*\/>/g).filter((_,j)=>!parts[emo].includes(j)).join('')
 let sad=['Worried','Suspicious','Startled','Focus'].includes(emo)
 let [w,h]=({rest:[52,0],small:[39,10],mid:[55,22],ah:[66,36],open:[73,48],wide:[80,18],o:[30,29],oh:[37,43],cheer:[82,58]})[mouth]
 let Y=i==5?154:115,bend=sad?6:-10
 let m='<g transform="translate(0 '+Y+')">'
 if(!h)m+='<path d="M-'+w+' 0 Q0 '+(sad?-24:34)+' '+w+' 0" stroke="#291b27" stroke-linecap="round" fill="none" stroke-width="15"/>'
 else{
 let top=-h*.84,bot=h*1.14
 m+='<path fill="#391827" stroke="#251922" stroke-width="10" d="M-'+w+' '+bend+' C-'+w+' '+top+' '+w+' '+top+' '+w+' '+bend+' C'+(w*.83)+' '+(1.33*bot)+' -'+(w*.83)+' '+(1.33*bot)+' -'+w+' '+bend+'"/>'
 if(h>20)m+='<path fill="#ed7972" d="M-'+w*.49+' '+bot*.69+' Q0 '+(bot*.04)+' '+w*.49+' '+bot*.69+' Q0 '+bot*1.08+' -'+w*.49+' '+bot*.69+'"/>'
 if(w>49&&h>14)m+='<path fill="#fff7ec" d="M-'+w*.71+' '+(-h*.4)+' Q0 '+(-h*.8)+' '+w*.71+' '+(-h*.4)+' Q0 '+(h*.06)+' -'+w*.71+' '+(-h*.4)+'"/>'
 }
 m+='</g>'
 let s=svg(i,i,emo,0,i==5?4:-4,false).replace(/<g id="Arms".*$/,'</g></svg>')
 s=s.replace(/<g id="Clothing">.*?<\/g><g transform="translate\(0 -1480\)">/,'<g transform="translate(0 -1480)">')
 s=s.replace(/<defs>.*?<\/defs>/,'<defs>'+defs+'</defs>').replace(/<path[^>]*url\(#ivory\)[^>]*\/>/,p=>p+lights.map((_,k)=>p.replace('#ivory','#g'+k)).join(''))
 if(i===5){let paths=data.people[5].head.match(/<path[^>]*\/>/g);for(let k of [5,6,11,12,13,14])s=s.replace(paths[k],"");m+='<g transform="translate(0 40)"><path fill="#efe3cd" stroke="#30252b" stroke-width="13" d="M0 6Q-28 -12 -78 13Q-131 41 -157 14Q-126 107 0 44Q126 107 157 14Q131 41 78 13Q28 -12 0 6Z"/></g>'}
 s=s.replace(data.faces[emo],eye+m)
 let v=a/3;s=s.replace('id="Reaction"','id="Reaction" transform="translate('+(192*v)+' 0) scale('+(1-.28*v*v)+' 1)"')
 fs.writeFileSync('stripped/'+name+'.png',new Resvg(s,{fitTo:{mode:'width',value:720}}).render().asPng())
}
