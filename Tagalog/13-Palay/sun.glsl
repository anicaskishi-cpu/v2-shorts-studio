#version 330
in vec3 N,P,Q,C;flat in int k;out vec4 frag;uniform float clock;uniform vec3 eye,daksPos,josePos;uniform sampler2D jose,daks;uniform sampler2D shad;uniform mat4 L;
float hash(vec2 v){return fract(sin(dot(v,vec2(43.77,73.11)))*7521.1);}
void main(){
if((k==10||k==11)){
 // Shift the drawn features slightly inside the stable head outline.
 vec3 v=normalize(eye-P);
 vec2 f=vec2((Q.x+.012)/.493,(Q.z-.492)/.27);
 float face= smoothstep(.192,.276,Q.z);
 float skin=exp(-2.8*dot(f,f));
 float yaw=clamp(v.x,-.8,.8);
 vec2 uv=vec2(Q.x-.046*yaw*skin,-Q.z+.016*v.z*skin)*.5+.5;
 vec4 a=k==11?texture(jose,uv):texture(daks,uv);
 if(a.a<.55 || !gl_FrontFacing)discard;
 // Optical dome and soft cylinder, both on the same one-sided mesh.
 float u=Q.x/.308;
 vec2 xy=mix(vec2(.93*u,.23*(Q.z+.08)),f*.935,face);
 vec3 n=normalize(vec3(xy.x,-sqrt(max(.025,1.-dot(xy,xy))),xy.y));
 vec3 key=normalize(vec3(-.81,-.69,.72));
 float light=smoothstep(-.44,.93,dot(n,key));
 float edge=smoothstep(.5,1.06,length(xy));
 float chin=exp(-pow(abs(Q.z-.202)*15.,2.))*(1.-face);
 float ink=smoothstep(.085,.34,max(a.r,max(a.g,a.b)));
 vec3 b=a.rgb*(vec3(.525,.534,.682)+light*vec3(.505,.446,.333)-edge*.073-chin*.21);
 float h=xy.x-.66-.148*yaw+.157*xy.y*xy.y-.09*xy.y;
 float strip=(.31*exp(-h*h*220.)+.115*exp(-h*h*22.))*exp(-2.8*xy.y*xy.y);
 float glint=exp(-pow(abs(f.x+.48-.19*yaw)*6.,2.)-pow(abs(f.y-.56-.12*v.z)*13.,2.));
 vec3 shine=vec3(.77,.903,1.)*strip*mix(.59,1.,face)+.232*glint*face;
 shine+=vec3(.205,.105,.042)*smoothstep(.69,.97,-xy.x);
 shine+=vec3(.068,.105,.181)*edge*max(0.,xy.x);
 b+=ink*shine;
 frag=vec4(b,1.);return;
}
if(k==7&&P.z<.671&&P.x< -1.2&&clock>37.)discard;
vec3 n=normalize(N),v=normalize(eye-P),l=normalize(vec3(-.53,-.55,.94));if(dot(v,n)<0.)n=-n;
vec3 S=(L*vec4(P,1)).xyz*.5+.5;
float sh=step(S.z-.0017,texture(shad,S.xy).r);
if(any(lessThan(S.xy,vec2(0)))||any(greaterThan(S.xy,vec2(1))))sh=1.;
float rim=pow(1.-max(dot(v,n),0.),2.5);vec3 c=C;
float sun=abs(dot(n,l))*.65+.35*abs(n.z);
float time=.77*sin(3.14159*smoothstep(37.6,40.8,clock));
float noise=hash(floor(P.xy*163.));
if(k==4){
 float brow=sin(Q.z*186.+Q.x*68.)*.06;
 c=mix(vec3(.37,.213,.03),vec3(1.,.636+brow,.046),smoothstep(0.,.4,C.r));
 c=mix(c,vec3(.915,.387,.029),smoothstep(.49,.75,C.r));
 c=mix(c,vec3(.378,.174,.017),smoothstep(.78,1.,C.r));c*=.88+.15*noise;}
if(k==7||k==20)c*=.91+.11*sin(118.*Q.y+Q.z*11.)+.124*Q.z;
if(k==8)c*=.92+.061*sin(P.y*123.+sin(P.x*10.)*4.)+.059*noise;
if(k==21){float g=hash(floor(P.xz*108.));c*=.86+.19*noise+.14*g+.062*sin(P.x*14.+sin(P.y*11.))+.05*cos(P.z*63.+P.x*3.);}
if(k==30){sh=max(sh,.82);c*=.96+.055*noise;c+=vec3(.14,.035,.025)*pow(1.-abs(dot(n,v)),2.);sun=.13+.87*max(0.,dot(n,normalize(vec3(-.55,-.55,.79))));}
if(k==3)c=vec3(.64,.77,.87)*(.61+.51*smoothstep(-.6,.56,reflect(-v,n).z)+.08*cos(Q.x*30.));
vec3 rgb=c*(vec3(.55,.65,.78)+vec3(.71,.57,.36)*sun*sh)+rim*.076;
if(k==21||k==8){
 vec2 a=P.xy-daksPos.xy,b=P.xy-josePos.xy;
 float r=min(dot(a,a),dot(b,b));
 if(P.z<.02)rgb*=1.-.39*exp(-r*11.);
 else if(P.z<.92)rgb*=1.-.34*exp(-r*9.);
}
if(k==31||k==32)rgb=C*(.39+.57*smoothstep(.1,1.,Q.z)+.12*n.z+.07*sin(P.x*19.+P.y*15.))+vec3(.045,.023,.0)*rim;
if(k==32)rgb*=.89+.11*sin(Q.z*370.+P.x*22.);
if(k==33||k==34){
 vec2 uv=P.xy;float w=sin(uv.x*8.+sin(uv.y*24.+clock*4.))+sin(uv.y*55.+clock*3.+sin(uv.x*11.));
 float g=sin(uv.y*121.+w*3.+clock*1.6);
 rgb=mix(vec3(.119,.325,.30),vec3(.38,.68,.83),pow(1.-abs(v.z),.6))*(.76+.24*sh)+.038*w+.024*g;
 rgb+=smoothstep(2.36,3.,g+w)*vec3(.64,.67,.59);
 if(k==34)rgb=mix(rgb,vec3(.39,.23,.125)+.044*w,max(1.-smoothstep(1.1,1.64,clock),smoothstep(74.,79.,clock))*.83);
}
if(k==22)rgb=mix(C*(.65+.37*sun+.068*sin(P.x*3.+P.y*5.)),vec3(.55,.846,.92),smoothstep(7.,58.,P.y));
if(k==23)rgb=vec3(.93,.975,1.)*(.87+.13*n.z);
if(k==5)rgb=C;
rgb=mix(rgb,vec3(.47,.77,.93),.32*smoothstep(3.,21.,P.y));
rgb*=mix(vec3(1.),vec3(.55,.49,.83),time);
frag=vec4(rgb,1);}
