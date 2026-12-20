import bpy as b,os,numpy as np
b.ops.wm.open_mainfile(filepath=os.path.abspath('Niyog-Ben-Nature.blend'),use_scripts=False)
s=b.context.scene;g=b.data.objects['Ben v07 | Garment']
basis=g.shape_key_add(name='Basis',from_mix=False)
v=np.array([q.co[:] for q in basis.data])
x,y,z=v.T
def ramp(u):
 u=np.clip(u,0,1);return u*u*(3-2*u)
# Fade only the loose diagonal crease left of the raised centre.
mask=ramp((.115-x+.62*(z-.33))/.14)*ramp((.205-abs(x))/.065)*ramp((z-.209)/.092)*ramp((.471-z)/.073)
mask*=ramp((.64*(z-.31)-x+.036)/.074)
flat=v.copy();flat[:,1]+=(-.00068-y)*mask
# Expand the cloth locally around its centre with a feathered boundary.
r=np.hypot(x/.19,(z-.29)/.24)
fall=ramp((1.12-r)/.46)
larger=v.copy();larger[:,0]+=x*.075*fall;larger[:,2]+=(z-.29)*.056*fall;larger[:,1]+=(y+.00068)*.08*fall
for name,coords in [('Smooth left fold',flat),('Subtle fullness',larger)]:
 key=g.shape_key_add(name=name,from_mix=False)
 key.data.foreach_set('co',np.ascontiguousarray(coords,'f').ravel());key.value=1.
s.frame_set(1);b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Niyog-Tailored.blend'),compress=True)
