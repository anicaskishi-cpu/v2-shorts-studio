# Evaluate the approved two shape keys and modified cloth directly from the production file.
with b.data.libraries.load(os.path.abspath('Niyog-Tailored.blend'),link=False) as (lib,dest):
 dest.collections=['Ben Wardrobe v07','Nature v07']
clothes,nature=dest.collections
for collection in (clothes,nature):s.collection.children.link(collection)
cloth=next(o for o in clothes.objects if o.name.endswith('| Garment'))
assert all(k.value==1 for k in cloth.data.shape_keys.key_blocks[1:])
assert len(nature.all_objects)==11
root=cloth.parent
root.parent=None;root.matrix_basis=I;root.matrix_parent_inverse=I
b.context.view_layer.update()
def geo(o,mat,kind):
 ev=o.evaluated_get(b.context.evaluated_depsgraph_get());me=ev.data;me.calc_loop_triangles()
 co=arr(me.vertices,'co',3);nor=arr(me.vertices,'normal',3)
 ix=np.empty(3*len(me.loop_triangles),'i');me.loop_triangles.foreach_get('vertices',ix)
 A=np.array(mat);c=co@A[:3,:3].T+A[:3,3];norm=nor@np.linalg.inv(A[:3,:3])
 if kind==35:col=np.tile(ev.active_material.node_tree.nodes.get('Principled BSDF').inputs[0].default_value[:3],(len(c),1))
 elif me.color_attributes.get('Color'):
  col=np.empty(len(c)*4,'f');me.color_attributes['Color'].data.foreach_get('color',col);col=col.reshape(-1,4)[:,:3]
 else:
  colors=np.array([m.diffuse_color[:3] for m in me.materials])
  col=np.tile(colors[0],(len(c),1))
  if len(colors)>1:
   mi=np.empty(len(me.loop_triangles),'i');me.loop_triangles.foreach_get('material_index',mi);col[ix]=colors[mi.repeat(3)]
 return np.column_stack((c,norm,col,np.full(len(c),kind))).astype('f'),ix
def indexed(pieces):
 offset=0;indices=[]
 for a,ix in pieces:indices.append(ix+offset);offset+=len(a)
 return ctx.vertex_array(p,[(ctx.buffer(np.vstack([a for a,ix in pieces]).tobytes()),'3f 3f 3f 1f','pos','nor','col','kind')],index_buffer=ctx.buffer(np.concatenate(indices).astype('i').tobytes()))
worn=indexed([geo(o,o.matrix_local,35) for o in root.children])
fit=T(.009,.013,-.42875)@D(.6125,.6125,.6125)
# Bin distant mesh triangles so off-camera vegetation and mountains are skipped.
chunks=[];boxes=[]
for obj in nature.all_objects:
 nm=obj.name
 if nm.startswith('Coconut palm'):
  palmV=indexed([geo(obj,I,36)]);continue
 k=36 if nm.startswith('Coconut') else 37 if nm.startswith('Sierra') else 2 if nm.startswith('Ground') else 38
 a,ix=geo(obj,obj.matrix_world,k)
 if k==2:ground=indexed([(a,ix)]);continue
 tri=ix.reshape(-1,3);pos=a[tri,:3];bins=np.floor(pos.mean(axis=1)/(8 if k==37 else 2.5)).astype('i')
 ids=bins[:,0]*10000+bins[:,1]*100+bins[:,2];order=ids.argsort()
 for grp in np.split(order,np.where(np.diff(ids[order]))[0]+1):
  pts=pos[grp].reshape(-1,3);lo1=pts.min(axis=0);hi1=pts.max(axis=0)
  boxes.append([(x,y,z,1) for x in (lo1[0],hi1[0]) for y in (lo1[1],hi1[1]) for z in (lo1[2],hi1[2])])
  chunks.append(vao(a[tri[grp].flatten()]))
boxes=np.array(boxes,'f')
sky=vao(static[-1]);vp=L
def stage():
 if underground:return
 draw(ground);draw(sky,T(0,63,0)@D(5,1,6))
 a=boxes@np.array(vp,'f').T;v=a[:,:,:3];w1=a[:,:,3:]
 active=~(((v>w1).all(1)|(v< -w1).all(1)).any(1))
 put('M',I)
 for j in np.nonzero(active)[0]:chunks[j].render()
shadow.use();tex.use(2);put('C',L);ctx.clear();p['depth']=True;stage();draw(palmV,T(0,.6,0));p['depth']=False;out.use();depthTex.use(2)
# Keep the foreground crisp while using the real focus and f-stop animation on the set.
cols=ctx.texture((w,h),3);depthbuffer=ctx.depth_texture((w,h));depthbuffer.compare_func=''
cols.repeat_x=cols.repeat_y=False
sceneBuffer=ctx.framebuffer([cols],depthbuffer)
opt=ctx.program(vertex_shader="""#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*uv-1.,0.,1.);}
""",fragment_shader="""#version 330
uniform sampler2D src,ztex;uniform vec2 optics;
in vec2 uv;out vec4 result;
void main(){
 vec2 px=1./vec2(textureSize(src,0));float inv=(1.00005-texture(ztex,uv).r)/.0050005;
 float a=clamp((1./optics.x-inv)*.023/(optics.y*px.y),0.,2.5);
 vec3 c=texture(src,uv).rgb;
 if(a>.38){vec2 r=px*a*.7;
 c=(c*2.+texture(src,uv+r).rgb+texture(src,uv-r).rgb+texture(src,uv+vec2(r.x,-r.y)).rgb+texture(src,uv-vec2(r.x,-r.y)).rgb)/6.;}
 result=vec4(c,1.);}
""")
opt['src']=4;opt['ztex']=5;quad=ctx.vertex_array(opt,[])
def picture(i):
 sceneBuffer.use();render(i);out.use();ctx.disable(gl.DEPTH_TEST)
 cols.use(4);depthbuffer.use(5);opt['optics']=(focusM,aperture);quad.render(vertices=3);ctx.enable(gl.DEPTH_TEST)
 return out.read()
clothCorners=np.array([(x,y,z,1.) for x in (-.32,.32) for y in (-.12,.02) for z in (-.03,1.2)],'f')
def costume(m):
 M=m@fit
 bounds=clothCorners@np.array(vp@M,'f').T
 if not (((bounds[:,:3]>bounds[:,3:]).all(0)|(bounds[:,:3]<-bounds[:,3:]).all(0)).any()):draw(worn,M)
