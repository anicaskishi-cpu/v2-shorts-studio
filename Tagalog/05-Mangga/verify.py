import subprocess as sp,numpy as np,json
def call(*a):return sp.check_output(['ffmpeg','-v','error','-xerror','-threads','3',*a])
for f,w in [('../Masters/Mangga-Full.mp4',1080),('Preview.mp4',540)]:
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 print(w,v['nb_frames'],a['duration'])
 assert int(v['nb_frames'])==3000 and v['width']==w and v['height']==w*16//9 and v['r_frame_rate']=='30/1'
 assert abs(float(a['duration'])-99.97)<.06
 x=np.frombuffer(call('-i',f,'-vf','scale=54:96:flags=area,format=gray','-threads','2','-f','rawvideo','-'),np.uint8).reshape(3000,-1)
 print('Brightness range',x.mean(1).min(),x.mean(1).max(),'duplicate frames',np.sum((np.diff(x,axis=0)==0).all(1)))
 assert x.mean(1).min()>10
def audio(f):return np.frombuffer(call('-i',f,'-ar','12000','-ac','1','-f','f32le','-'),np.float32)
v=audio('voice.mp3');a=audio('Preview.mp4')
print('VO duration',len(v)/12000,'correlation',np.corrcoef(v,a[:len(v)])[0,1])
assert len(a)>=len(v)-1 and np.corrcoef(v,a[:len(v)])[0,1]>.85
