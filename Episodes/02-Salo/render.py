from pathlib import Path
here=Path(__file__).resolve().parent
src=(here.parents[1]/'Cutout/source/render.py').read_text()
src=src.replace("root=pathlib.Path(__file__).resolve().parents[1]","root=here").replace('LastSnack.blend','Salo.blend')
src=src[:src.index('   old.to_mesh_clear()')]+"""   mids=np.empty(len(tri),np.int32);me.loop_triangles.foreach_get('material_index',mids)
   old.to_mesh_clear()
   if not len(tri):continue
   ids=np.zeros(len(vs),'f')
   for m in np.unique(mids):
    c=o.material_slots[m].material.name
    typ=o.get('style',0)
    if 'style' not in o:
     typ=5 if c.startswith('80b8fe') else 2 if 'lamp' in c else 8 if 'wood' in c or 'timber' in c else 6 if 'paving' in o.name else 4 if 'glass' in c or 'brass' in c else 7
    ids[tri[mids==m].flatten()]=len(self.oo)
    self.oo.append(o);self.mats.append([int(c[i:i+2],16)/255 for i in (0,2,4)]+[o.get('outline',0),typ])
   self.raw.append(np.column_stack((vs,ns,ids)));self.tri.append(tri+offset);offset+=len(vs)
"""+src[src.index('  self.vertices='):]
src=src.replace('ctx.enable(gl.CULL_FACE);ctx.cull_face=\'front\';pr[\'phase\']=1;va.render();ctx.disable(gl.CULL_FACE|gl.DEPTH_TEST)','ctx.disable(gl.DEPTH_TEST)')
src=src.replace('vec3 col=c*diffuse;', '''vec3 col=c*diffuse;
 if(P.y>2.9 && P.y<3.86 && P.z<2.7)col+=vec3(.28,.116,.023)*max(0.,1.-abs(P.z-1.7))*.65;
 if(type==0.)col+=vec3(.21,.07,.014)*max(n.z,0.);
''').replace('col*=1.-.51*exp','col*=1.-.0*exp').replace('-.56*exp','-.0*exp')
src=src.replace('uniform float focus;','uniform float focus;uniform float streak;').replace('vec3 glow=vec3(0.);','''if(streak!=0.){
  c=vec3(0.);
  for(int j=-9;j<=9;j++)c+=textureLod(img,uv+vec2(float(j)*streak/9.,0.),1.1).rgb/19.;
 }
 vec3 glow=vec3(0.);''').replace(' quad.render(vertices=3)',""" pp['streak']=max(0,1-abs(f-54)/4,1-abs(f-228)/4)*.124
 quad.render(vertices=3)""")
src=src.replace('*.74);','*.53);').replace('6.8,abs(dist-focus))*1.34','3.2,abs(dist-focus))*1.82')
src=src.replace('uniform float streak;', 'uniform float streak; uniform float frame;').replace(" pp['streak']=", " pp['frame']=float(f)\n pp['streak']=")
src=src.replace(' pix=vec4(c,1.);','''
 vec2 dp=uv-vec2(.5,.5);
 float rad=length(dp*vec2(.72,1.));
 float ang=atan(dp.y,dp.x);
 float k=fract(sin(floor(ang*19.)+floor(frame*.5))*317.6);
 float reach=smoothstep(.215+.205*k,.49,rad);
 float blade=smoothstep(.19,.005,abs(fract(ang*19.)-.51));
 float run=max(max(0.,1.-abs(frame-134.)/13.),max(0.,1.-abs(frame-191.)/9.));
 run=max(run,max(0.,1.-abs(frame-201.)/6.));
 c=mix(c,vec3(1.,.96,.76),run*reach*blade*.83);
 if(frame==201.)c=mix(c,vec3(1.,.876,.49),.31);
 pix=vec4(c,1.);
'''.replace('smoothstep(.19,.005,abs(fract(ang*19.)-.51))','(1.-smoothstep(.005,.19,abs(fract(ang*19.)-.51)))'))
exec(src)
