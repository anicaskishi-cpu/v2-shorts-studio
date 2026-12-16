import * as T from 'three';
const $=s=>document.getElementById(s),bytes=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
const decoder=async s=>JSON.parse(await new Response(new Blob([bytes(s)]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
const hints=['Begin with the hands relaxed. Let the eyes find the object first.','Lift the torso and open both hands as the prize arrives.','Raise one shoulder and look down at the challenge.','Snap back with both palms out. Hold the rings long enough to read.','Tilt toward the problem. Keep the inner eyebrows high.','Compress the body and bring the elbows in before exertion.','Freeze the hands. Let the change in the eyes carry the escalation.','Lean forward. Aim one hand before moving the rest of the body.','Lower both arms and let the silence run for a beat.','Close for two to four frames on a change of intention.','Drop the shoulders while the mouth opens.','Lead with the chest and point outward on the accented syllable.','Angle the head toward the lower eyebrow. Delay the hand gesture.','Settle after a bounce. Keep the mouth small.','Use for a short vowel between closed mouth holds.','Keep the brows fixed for a rounded vowel.','Brace the feet first. Add rings only when the situation gets worse.','Lift the chin and pinch the mouth for a small gasp.'];
async function init(){
const d=await decoder(window.CAST), pos=new Float32Array(bytes(d.points).buffer),ix=new Uint32Array(bytes(d.indices).buffer);
const scene=new T.Scene(),camera=new T.OrthographicCamera(-1,1,1,-1,.1,80),host=$('stage');
let renderer;
try{renderer=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});}catch(e){$('stat').textContent='WebGL 2 unavailable. Open the PNGs in assets.';return}
host.append(renderer.domElement);
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
const vsh=`varying vec3 n;varying vec3 local;
uniform float edge;
void main(){
local=position;n=normalize(normalMatrix*normal);
vec4 q=modelViewMatrix*vec4(position,1.);
q.xyz+=n*edge;gl_Position=projectionMatrix*q;}`;
const fsh=`varying vec3 n;varying vec3 local;uniform vec3 c;uniform float k;void main(){
vec3 N=normalize(n);float f=dot(N,normalize(vec3(-.45,.8,.62)));
vec3 col=c*(vec3(.67,.63,.77)+vec3(.52,.45,.29)*smoothstep(-.28,.68,f));
if(k==3.)col=mix(vec3(.76,.79,.88),vec3(1.,.99,.965),1.-smoothstep(.182,.432,-local.x-.54*local.z));
if(k==1.)col=c;if(k==9.)col=c*(.79+.24*smoothstep(-.276,.06,local.x));gl_FragColor=vec4(col,1.);}`;
function mat(m,e){return new T.ShaderMaterial({uniforms:{c:{value:new T.Vector3(...(e?[.104,.079,.139]:m.slice(0,3)))},edge:{value:e?m[3]:0},k:{value:e?1:m[4]}},vertexShader:vsh,fragmentShader:fsh,side:e?T.BackSide:T.DoubleSide})}
let start=0;
const rig=d.objects.map(([ofs,n,count],i)=>{
 let geo=new T.BufferGeometry(),v=new T.InterleavedBuffer(pos.subarray(ofs*7,(ofs+n)*7),7);
 geo.setAttribute('position',new T.InterleavedBufferAttribute(v,3,0));geo.setAttribute('normal',new T.InterleavedBufferAttribute(v,3,3));
 geo.setIndex(new T.BufferAttribute(ix.slice(start,start+count).map(x=>x-ofs),1));start+=count;
 let mesh=new T.Mesh(geo,mat(d.materials[i],false));mesh.matrixAutoUpdate=false;
 if(d.materials[i][3])mesh.add(new T.Mesh(geo,mat(d.materials[i],true)));
 scene.add(mesh);return mesh;
});
let angle=0,actor=0,current=0,drag,play,world=false,rot=.23,loaded=false;
const station=new T.Scene(),persp=new T.PerspectiveCamera(41,1,.05,120);
const labels=['01  Valley','02  Arcade','03  Platform','04  Dispenser','05  Kit','06  Foliage'],notes=[
'The fence and rails sit in front of overlapping hills. Compare their motion through the arch when you drag.',
'The arch is open all the way through. Its wedge-shaped blocks, tunnel lining, roof and pillars frame the actor.',
'Paving, benches and flowers establish scale at ground level. Use the overhead view to find the space between the paving and the far fence.',
'The cabinet, display, shelf coils and packet have physical depth. Rotate the view to inspect their spacing.',
'Kit is a stack of thin meshes. The animation turns the group toward the camera. In this frozen frame, drag to the side to see how thin it is.',
'The close grass and leaves move fastest against the distance as you orbit. Enabling this group adds silhouette detail at the edges.'
],nodes=[];
async function loadSet(){
 if(loaded)return;loaded=true;
 $('description').textContent='Opening the station…';
 const list=await decoder(window.SET);
 list.forEach(([vs,cs,tri],i)=>{
  const geo=new T.BufferGeometry();
  geo.setAttribute('position',new T.BufferAttribute(new Float32Array(bytes(vs).buffer),3));
  geo.setAttribute('color',new T.BufferAttribute(bytes(cs),3,true));
  geo.setIndex(new T.BufferAttribute(new Uint32Array(bytes(tri).buffer),1));
  const material=new T.ShaderMaterial({vertexColors:true,side:T.DoubleSide,vertexShader:'varying vec3 col;void main(){col=mix(color,vec3(.78,.863,.96),.66*smoothstep(4.,27.,position.y)*(1.-step(32.,position.y)));gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 col;void main(){gl_FragColor=vec4(col,1.);}'});
  const m=new T.Mesh(geo,material);station.add(m);nodes.push(m);
  const btn=document.createElement('button');btn.textContent=labels[i];btn.setAttribute('aria-pressed',true);
  btn.onclick=()=>{m.visible=!m.visible;btn.setAttribute('aria-pressed',m.visible);$('description').textContent=notes[i];draw()};$('layers').append(btn);
 });
 $('description').textContent='Drag sideways to change the viewing angle. Toggle each layer to see how Kit fits into the landscape.';draw();
}
function choose(go){
 stop();world=go;
 $('place').setAttribute('aria-pressed',go);$('characters').setAttribute('aria-pressed',!go);
 $('actors').hidden=$('castcontrols').hidden=go;$('places').hidden=$('setcontrols').hidden=!go;
 $('stage').classList.toggle('world',go);
 if(go)loadSet();draw();
}
$('place').onclick=()=>choose(true);$('characters').onclick=()=>choose(false);
function layers(n){nodes.forEach((m,i)=>{m.visible=i<n;$('layers').children[i].setAttribute('aria-pressed',m.visible)});draw()}
$('base').onclick=()=>{layers(1);$('description').textContent='Begin with the valley. Add the numbered layers in order and drag to inspect the depth between them.'};
$('full').onclick=()=>{layers(6);$('description').textContent='All six layers are visible. Lighting is simplified for the browser.'};
function preset(a,h,d){rot=a;$('high').value=h;$('dist').value=d;draw()}
$('wide').onclick=()=>preset(.29,11,11);$('top').onclick=()=>preset(-.16,65,12);$('near').onclick=()=>preset(.16,1,5.1);
$('high').oninput=$('dist').oninput=()=>draw();
$('spread').oninput=()=>{if(Number($('spread').value)>0&&Math.abs(angle)<.15)angle=.86;draw()};
let matrices;

function draw(){
 if(world){
  const w=host.clientWidth,h=host.clientHeight,a=w/h;
  renderer.setSize(w,h);persp.aspect=a;persp.updateProjectionMatrix();
  const pitch=Number($('high').value)*Math.PI/180,r=Number($('dist').value)*Math.max(1,.81/a),t=r*Math.cos(pitch);
  persp.up.set(0,0,1);persp.position.set(t*Math.sin(rot),-t*Math.cos(rot),1.943+r*Math.sin(pitch));persp.lookAt(0,0,1.943);renderer.render(station,persp);return;
 }
 const gap=Number($('spread').value)/100;
 if(matrices)rig.forEach((o,i)=>{o.matrix.fromArray(matrices,16*i).transpose();let yy=o.matrix.elements[13],depth=o.geometry.attributes.position.getY(0);
 o.matrix.elements[13]+=gap*(yy+depth+.042)*15;o.matrixWorldNeedsUpdate=true;});

 rig.forEach((o,i)=>{o.visible=Math.abs(o.matrix.determinant())>1e-14&&(!actor||(actor===1)===(d.objects[i][3]==="Kit"))});const w=host.clientWidth,h=host.clientHeight,a=w/h;
 renderer.setSize(w,h);
 const H=actor?Math.max(1.45,1.45/a)+gap*2.02:Math.max(3.47,3.55/a)+gap*.52;
 camera.left=-H*a/2;camera.right=H*a/2;camera.top=H/2;camera.bottom=-H/2;
 const x=actor===1?-.76:actor===2?.684:0,z=(actor===1?2.316:actor===2?2.063:1.41)*(1-gap)+(actor===2?1.29:1.41)*gap;
 camera.up.set(0,0,1);camera.position.set(x+8*Math.sin(angle),-8*Math.cos(angle),z+.46);camera.lookAt(x,0,z);
 camera.updateProjectionMatrix();renderer.render(scene,camera);
}
function pose(i){
 current=i;
 const m=matrices=new Float32Array(bytes(d.poses[i][1]).buffer);
 rig.forEach((o,k)=>{o.matrix.fromArray(m,16*k).transpose();o.matrixWorldNeedsUpdate=true;o.visible=Math.abs(o.matrix.determinant())>1e-14;});
 $('name').textContent=d.poses[i][0];$('hint').textContent=hints[i];$('stat').textContent='CAST.BLEND    /    FRAME '+String(i*12+1).padStart(3,'0');
 [...$('poses').children].forEach((el,j)=>el.setAttribute('aria-pressed',j===i));
 draw();
}
function stop(){clearInterval(play);play=null;$('play').textContent='Play poses'}
d.poses.forEach(([q],i)=>{let el=document.createElement('button');el.textContent=q;el.onclick=()=>{stop();pose(i)};$('poses').append(el)});
[...$('actors').children].forEach((el,i)=>el.onclick=()=>{actor=i;angle=0;$('spread').value=0;[...$('actors').children].forEach((el,j)=>el.setAttribute('aria-pressed',i===j));draw()});
host.onpointerdown=e=>{drag=[e.clientX,world?rot:angle];host.setPointerCapture(e.pointerId)};
host.onpointermove=e=>{if(drag){const q=drag[1]-(e.clientX-drag[0])*.009;if(world)rot=Math.min(1.49,Math.max(-1.49,q));else angle=Math.min(1.55,Math.max(-1.55,q));draw()}};
host.onlostpointercapture=()=>drag=null;
$('reset').onclick=()=>{if(world)return preset(0,5,9);angle=0;$('spread').value=0;draw()};
$('play').onclick=()=>{if(play)stop();else{play=setInterval(()=>pose((current+1)%18),900);$('play').textContent='Pause'}};
$('save').onclick=()=>{const a=document.createElement('a');a.href=renderer.domElement.toDataURL();a.download=['Cast','Kit','Pip'][actor]+'-'+d.poses[current][0]+'.png';a.click()};
new ResizeObserver(draw).observe(host);pose(0);
}
init().catch(e=>{$('stat').textContent=e.message;console.error(e)});
