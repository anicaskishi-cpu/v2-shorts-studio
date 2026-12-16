# Convert the front of each mesh into reusable SVG paths, preserving layer order.
def localpaths(ob):
 children=list(ob.children_recursive)
 tmp=[]
 inv=ob.matrix_world.inverted()
 for part in children:
  if part.type!='MESH':continue
  mat=inv@part.matrix_world
  coords=[mat@v.co for v in part.data.vertices]
  dep=round(-coords[0].y*1000,2)
  if part.name.startswith('Ink'):coords=coords[::2]+coords[1::2][::-1]
  pts=' '.join('%d,%d'%(round(u.x*1000),round(-u.z*1000)) for u in coords)
  c=part.material_slots[0].material.name
  fill='url(#ivory)' if part.get('style')==3 else '#'+c
  tmp.append((dep,f'<path fill="{fill}" d="M{pts}Z"/>'))
 return ''.join(t for _,t in sorted(tmp,key=lambda p:p[0]))
s.frame_set(1)
head=actor.head
look=actor.look
look.parent=None
b.context.view_layer.update()
model=dict(info=roster[styleID],head=localpaths(head),outfit=localpaths(b.data.objects['Wardrobe']))
src=root/'source'
(src/(name+'.json')).write_text(json.dumps(model))
if styleID==0:
 expressions={}
 for i,nm in enumerate(faces):
  s.frame_set(i*12+1);expressions[nm]=localpaths(actor.faces[nm])
 (src/'expressions.json').write_text(json.dumps(expressions))
 (src/'roster.json').write_text(json.dumps(roster))
look.parent=head;s.frame_set(1)
