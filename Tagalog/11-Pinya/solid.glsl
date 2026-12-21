#version 330
in vec3 N,P,Q,C;flat in int k;out vec4 frag;uniform float clock;uniform vec3 eye,daksPos,josePos;uniform sampler2D jose,daks;uniform sampler2D shad;uniform mat4 L;
float hash(vec2 v){return fract(sin(dot(v,vec2(43.77,73.11)))*7521.1);}
void main(){
if(k>=10 && k<=15){
 vec3 v=normalize(eye-P),n=normalize(N);
 vec3 key=normalize(vec3(-.89,-.48,.56));
 float lambert=smoothstep(-.42,.96,dot(n,key));
 float rim=pow(1.-clamp(dot(v,n),0.,1.),2.8);
 vec3 albedo=C;
 float facing=-Q.y;
 float ink=0.;
 if(k==10||k==11){
  albedo=vec3(1.,.933,.871);
  vec2 uv=vec2(360.+Q.x*166.,322.-Q.z*164.)/vec2(720.,1280.);
  vec4 tex=k==11?texture(jose,uv):texture(daks,uv);
  float weight=smoothstep(.45,.71,facing)*(1.-smoothstep(.664,.775,abs(Q.x)))*(1.-smoothstep(.59,.71,abs(Q.z)));
  weight*=1.-smoothstep(.63,.73,length(vec2(Q.x*.9,Q.z)));
  if(k==11)weight*=1.-smoothstep(.32,.40,Q.z);
  ink=weight*(1.-smoothstep(.75,.91,min(tex.b,tex.g)));
  albedo=mix(albedo,tex.rgb,ink);
  albedo*=1.-.18*smoothstep(.43,.83,Q.z)*float(k==11);
 }else if(k==12||k==13){
  vec2 uv=vec2(360.+Q.x*107.,687.-Q.z*212.)/vec2(720.,1280.);
  vec4 tex=k==13?texture(jose,uv):texture(daks,uv);
  albedo=k==13?(Q.z>.41?vec3(.86,.267,.078):vec3(.131,.332,.432)):vec3(.994,.87,.675);
  float mask=smoothstep(.28,.7,facing)*(1.-smoothstep(.84,.96,abs(Q.x)))*tex.a;
  albedo=mix(albedo,tex.rgb,mask);
  albedo*=1.-.36*smoothstep(.36,.95,Q.z);
 }
 vec3 lit=albedo*(vec3(.475,.477,.594)+lambert*vec3(.522,.47,.35));
 float spec=pow(max(0.,dot(n,normalize(key+v))),37.);
 lit+=vec3(1.,.89,.679)*(.104*spec+.28*rim*max(0.,-n.x))*(1.-ink);
 lit+=vec3(.38,.59,.95)*rim*.29;
 lit=mix(lit,vec3(.07,.047,.101),smoothstep(.67,.94,rim));
 frag=vec4(lit,1.);return;
}
if(k==7&&P.z<.671&&P.x< -1.2&&clock>37.)discard;
vec3 n=normalize(N),v=normalize(eye-P),l=normalize(vec3(-.53,1.,.54));if(dot(v,n)<0.)n=-n;
vec3 S=(L*vec4(P,1)).xyz*.5+.5;
float sh=step(S.z-.0017,texture(shad,S.xy).r);
if(any(lessThan(S.xy,vec2(0)))||any(greaterThan(S.xy,vec2(1))))sh=1.;
float rim=pow(1.-max(dot(v,n),0.),2.5);vec3 c=C;
float sun=abs(dot(n,l))*.65+.35*abs(n.z);
float time=sin(3.14159*smoothstep(44.,49.,clock));
float noise=hash(floor(P.xy*163.));
if(k==4){
 float brow=sin(Q.z*186.+Q.x*68.)*.06;
 c=mix(vec3(.37,.213,.03),vec3(1.,.636+brow,.046),smoothstep(0.,.4,C.r));
 c=mix(c,vec3(.915,.387,.029),smoothstep(.49,.75,C.r));
 c=mix(c,vec3(.378,.174,.017),smoothstep(.78,1.,C.r));c*=.88+.15*noise;}
if(k==7||k==20)c*=.91+.11*sin(118.*Q.y+Q.z*11.)+.124*Q.z;
if(k==8)c*=.92+.061*sin(P.y*123.+sin(P.x*10.)*4.)+.059*noise;
if(k==21){float g=hash(floor(P.xz*108.));c*=.86+.19*noise+.14*g+.062*sin(P.x*14.+sin(P.y*11.))+.05*cos(P.z*63.+P.x*3.);}
if(k==3)c=vec3(.64,.77,.87)*(.61+.51*smoothstep(-.6,.56,reflect(-v,n).z)+.08*cos(Q.x*30.));
vec3 rgb=c*(vec3(.55,.65,.78)+vec3(.71,.57,.36)*sun*sh)+rim*.076;
if(k==21||k==8){
 vec2 a=P.xy-daksPos.xy,b=P.xy-josePos.xy;
 float r=min(dot(a,a),dot(b,b));
 if(P.z<.02)rgb*=1.-.39*exp(-r*11.);
 else if(P.z<.92)rgb*=1.-.34*exp(-r*9.);
}
if(k==22)rgb=mix(C*(.65+.37*sun+.068*sin(P.x*3.+P.y*5.)),vec3(.55,.846,.92),smoothstep(7.,58.,P.y));
if(k==23)rgb=vec3(.93,.975,1.)*(.87+.13*n.z);
if(k==5)rgb=C;
rgb=mix(rgb,vec3(.47,.77,.93),.32*smoothstep(3.,21.,P.y));
rgb*=mix(vec3(1.),vec3(.55,.49,.83),time);
frag=vec4(rgb,1);}
