import numpy as np,subprocess as sp
from scipy.io.wavfile import write
from scipy.ndimage import minimum_filter1d,uniform_filter1d
def read(f):return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',f+'.mp3','-f','f32le','-']),np.float32)
m=read('music').reshape(-1,2);v=read('egg');t=np.arange(len(v))/44100
v=v*(1.08+.7*np.clip((t-57)*3,0,1))
v=np.pad(v,(0,len(m)-len(v)))
limit=np.min((.96-np.sign(v[:,None])*m),axis=1)/np.maximum(abs(v),.00001)
g=uniform_filter1d(minimum_filter1d(np.clip(limit,0,1),1601),1001)
y=m+v[:,None]*g[:,None];print(len(m)/44100,abs(y).max(),g.mean())
write('Itlog.wav',44100,y.astype('float32'))
