const fs=require('node:fs'),path=require('node:path'),{Resvg}=require('@resvg/resvg-js');
process.chdir(__dirname);
const read=x=>fs.readFileSync(x,'utf8'), j=x=>JSON.parse(read(x+'.json'));
const data={people:j('roster').map(([n])=>j(n)),faces:j('expressions')};
const art=read('art.js');
const {cutout,svg,definitions,accents,tilt,portraitPose}=Function('data',art+';return {cutout,svg,definitions,accents,tilt,portraitPose}')(data);
const faces=Object.keys(data.faces);
const ink='#202133',dark='#153c39';
function render(s,file){let p=new Resvg(s,{font:{defaultFontFamily:'Open Sans'}}).render();fs.writeFileSync('../'+file+'.png',p.asPng())}
const txt=(x,y,q,size=24,color=ink,bold=700,align='start')=>'<text x="'+x+'" y="'+y+'" font-family="Open Sans" font-size="'+size+'" fill="'+color+'" font-weight="'+bold+'" text-anchor="'+align+'">'+q+'</text>';
const rect=(x,y,w,h,bg,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+bg+'"/>';
const wrap=(w,h,body)=>'<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+definitions+rect(0,0,w,h,'#faf7ef')+body+'</svg>';
let p=rect(0,0,2400,202,dark)+txt(66,63,'CUTOUT STUDIO     /     V2      +      CAST  01',26,'#ffcc5c',800)+txt(62,153,'Meet the cast',76,'#fffdf5',800)+txt(2330,95,'12 NEW CHARACTERS',30,'#fffdf7',800,'end')+txt(2330,142,'24 expressions per character',27,'#d1e8d9',500,'end');
for(let i=0;i<12;i++){
 const [name,role,hair,cloth,ex,color]=data.people[i].info;
 let x=54+(i%6)*383,y=245+Math.floor(i/6)*770;
 p+=rect(x,y,362,630,'#'+color,19)+txt(x+20,y+40,'0'+(i<9?'0':'')+(i+1),21,ink,800);
 p+='<ellipse cx="'+(x+181)+'" cy="'+(y+592)+'" rx="84" ry="8" fill="'+ink+'" opacity=".1"/>';
 p+='<g transform="translate('+(x+181)+' '+(y+596)+') scale(.182)">'+cutout(i,i,ex,portraitPose[i],tilt[faces.indexOf(ex)])+'</g>';
 p+=txt(x+181,y+682,name,38,ink,800,'middle')+txt(x+181,y+719,role,25,'#4c5255',500,'middle');
}
render(wrap(2400,1784,p),'Lineup');
let q=rect(0,0,1920,150,dark)+txt(50,95,'Reaction library',59,'#fffdf7',800)+txt(1870,89,'V2    /    BLENDER FRAME INDEX',25,'#ffcc5c',800,'end');
faces.forEach((n,i)=>{
 let x=43+i%6*308,y=185+Math.floor(i/6)*357;
 q+=rect(x,y,290,268,'#f7dcaf',16)+'<g transform="translate('+(x+145)+' '+(y+151)+') scale(.237)">'+cutout(12,12,n,0,0,true)+'</g>'+txt(x,y+309,n,26,ink,800)+txt(x+288,y+309,'F '+String(1+i*12).padStart(3,'0'),18,dark,700,'end');
});
render(wrap(1920,1611,q),'Reactions');
if(fs.existsSync('library.html'))fs.writeFileSync('../CastStudio.html',read('library.html').replace('__ART__',()=>art).replace('__DATA__',()=>JSON.stringify(data)));
if(process.argv.includes('preview'))process.exit(0);
for(let i=0;i<data.people.length;i++){
 const n=data.people[i].info[0];
 fs.mkdirSync('../PNG/'+n,{recursive:true});
 faces.forEach((e,k)=>render(svg(i,i,e,accents[k],tilt[k]),'PNG/'+n+'/'+n+'-'+e));
 console.log('Rendered',n);
}
