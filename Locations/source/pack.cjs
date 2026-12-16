const fs=require('fs');
process.chdir(__dirname);
const read=f=>fs.readFileSync(f,'utf8'),j=n=>JSON.parse(read('art/'+n+'.json'))
const library={people:j('roster').map(([name])=>j(name)),faces:j('expressions')}
const backgrounds=['Gate','Bakery','Evening'].map(n=>'data:image/png;base64,'+fs.readFileSync('../Shots/'+n+'-Empty.png').toString('base64'))
let page=read('studio.html').replace('__ART__',()=>read('art/art.js')).replace('__CAST__',()=>JSON.stringify(library)).replace('__SETS__',()=>JSON.stringify(backgrounds));
fs.writeFileSync('../LocationStudio.html',page)
