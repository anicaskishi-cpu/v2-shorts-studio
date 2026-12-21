import subprocess as sp, numpy as np, json
v='../Masters/Gabriel-Ep02.mp4'
s=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',v]))['streams']
assert int(s[0]['nb_frames'])==6562 and abs(float(s[0]['duration'])-float(s[1]['duration']))<.04
def pcm(file):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',file,'-vn','-ac','1','-ar','8000','-f','f32le','-']),np.float32)
x,y,z=map(pcm,('voice.mp3','Gabriel-Mix.mp3',v))
n=min(map(len,[x,y,z]))
for a in (x,y):
 print(len(a)/8000, np.corrcoef(a[:n],z[:n])[0,1])
assert n>273*8000 and np.corrcoef(y[:n],z[:n])[0,1]>.97
