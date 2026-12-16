"""Flatten frame 125 to a handful of draw calls for the layer inspector."""
s.frame_set(125)
def encode(m):return base64.b64encode(m.tobytes()).decode()
groups={i:[] for i in range(6)}
for idx,o in enumerate(G.oo):
 m=np.array(o.matrix_world,dtype=float)
 if abs(np.linalg.det(m[:3,:3]))<1e-13:continue
 group=o.users_collection[0].name[:2]
 if group=='13':continue
 style=G.mats[idx][-1]
 if group=='04':layer=0
 elif group=='05':layer=1
 elif group=='06':layer=5 if o.name.startswith(('Grass','Tree','Gravel')) or style==12 else 2
 elif group=='01':layer=4
 else:layer=3
 v=G.raw[idx][:,:3]@m[:3,:3].T+m[:3,3]
 N=G.raw[idx][:,3:6]@np.linalg.inv(m[:3,:3])
 N=N/np.maximum(.0001,np.linalg.norm(N,axis=1)[:,None])
 N[np.sum(N*([0,-6,2]-v),axis=1)<0]*=-1
 lam=np.clip(N@np.array([-.54,-.412,.72]),0,1)
 if style in [1,2,3,9]:shade=1.0
 elif style==5:shade=1.0
 else:shade=(.633+.477*lam+.042*N[:,2])[:,None]
 colour=np.broadcast_to(np.array(G.mats[idx][:3])*shade,v.shape)
 groups[layer].append((v,colour,G.tri[idx]-G.info[idx][0]))
layers=[]
for i,items in groups.items():
 off=0;tri=[]
 for v,c,t in items:
  tri.append(t+off);off+=len(v)
 pos=np.vstack([r[0] for r in items]);rgb=np.vstack([r[1] for r in items])
 layers.append([encode(pos.astype('<f4')),encode((np.clip(rgb,0,1)*255).astype('uint8')),encode(np.vstack(tri).astype('<u4'))])
(root/'assets'/'stage.json').write_text(json.dumps(layers))
