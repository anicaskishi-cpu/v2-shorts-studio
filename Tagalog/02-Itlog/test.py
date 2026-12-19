import numpy as np,subprocess as sp,json
for f,w in [('Pekeng-Itlog',1080),('Itlog-Mobile',540)]:
 f='../'+f+'.mp4'
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 print(f,v['width'],v['height'],v['nb_frames'],v['duration'],a['duration'])
 assert v['width']==w and int(v['nb_frames'])==1932
 raw=sp.check_output(['ffmpeg','-v','error','-xerror','-i',f,'-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'])
 frames=np.frombuffer(raw,np.uint8).reshape(1932,96,54)
 print('luma range',np.min(frames.mean((1,2))),np.max(frames.mean((1,2))),'identical frames',np.sum((np.diff(frames,axis=0)==0).all((1,2))))
read=lambda file:np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',file,'-f','f32le','-']),np.float32)
m=read('music.mp3');y=read('Itlog.wav')
assert np.max(abs((m-y).reshape(-1,2).sum(axis=1)*0+(m-y)[::2]-(m-y)[1::2]))<1e-6
x=read('../Pekeng-Itlog.mp4')[:len(y)]
print('Stereo mix correlation',np.corrcoef(y,x)[0,1])
