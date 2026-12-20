file=os.path.abspath("wardrobe/Ben-Wardrobe-v07.blend")
with b.data.libraries.load(file,link=False) as (avail,append):
 assert "Ben Wardrobe v07" in avail.collections
 append.collections=["Ben Wardrobe v07"]
ward=append.collections[0];s.collection.children.link(ward)
root=next(o for o in ward.objects if o.type=="EMPTY")
cloth=next(o for o in ward.objects if o.name.endswith('| Garment'))
assert len(root.children)==112 and [m.type for m in cloth.modifiers]==['DISPLACE','SMOOTH']
fit=T(.009,.013,-.42875)@D(.6125,.6125,.6125)
b.context.view_layer.update()
if not os.getenv("BUILD"):
 pieces=[]
 for o in root.children:
  ev=o.evaluated_get(b.context.evaluated_depsgraph_get());me=ev.data;me.calc_loop_triangles()
  co=arr(me.vertices,'co',3);nor=arr(me.vertices,'normal',3);ix=np.empty(3*len(me.loop_triangles),'i');me.loop_triangles.foreach_get('vertices',ix)
  mat=ev.active_material;col=mat.node_tree.nodes.get('Principled BSDF').inputs[0].default_value[:3]
  pieces.append(paint(np.column_stack([co,nor])[ix],col,35,ev.matrix_world))
 worn=vao(np.vstack(pieces))
def costume(m):draw(worn,m@fit)
