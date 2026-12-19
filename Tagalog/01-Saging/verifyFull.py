import numpy as np,subprocess as sp,json
for f,w in [('Saging-Full',1080),('Saging-Preview',540)]:
 file='../'+f+'.mp4'
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
 print(f,v['width'],v['height'],v['nb_frames'],v['duration'],a['duration'])
 assert v['width']==w and v['height']==w*16//9 and int(v['nb_frames'])==2548 and v['r_frame_rate']=='30/1'
 assert abs(float(a['duration'])-84.9)<.05
 raw=sp.check_output(['ffmpeg','-v','error','-xerror','-i',file,'-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'])
 frames=np.frombuffer(raw,np.uint8).reshape(2548,96,54)
 print('luma range',np.min(frames.mean((1,2))),np.max(frames.mean((1,2))),'identical frames',np.sum((np.diff(frames,axis=0)==0).all((1,2))))
wav=lambda file:np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',file,'-ar','12000','-ac','1','-f','f32le','-']),np.float32)
x,y=wav('voice.mp3'),wav('../Saging-Full.mp4')
print('Voice duration',len(x)/12000,'Output duration',len(y)/12000,'correlation',np.corrcoef(x,y[:len(x)])[0,1])
assert len(y)>=len(x)-12
assert open('Gold.ass').read().count('Dialogue:')==58
