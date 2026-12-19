import numpy as np,subprocess as sp
from scipy.io.wavfile import write
from scipy.ndimage import minimum_filter1d,uniform_filter1d
def read(f):return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',f+'.mp3','-f','f32le','-']),np.float32)
m=read('music').reshape(-1,2);v=read('owl');t=np.arange(len(v))/44100
v=v*(1.03+1.14*np.clip((t-35.3)*5,0,1)*np.clip((43.4-t)*5,0,1));m=np.pad(m,((0,len(v)-len(m)),(0,0)))
v=np.pad(v,(0,len(m)-len(v)))
limit=np.min((.96-np.sign(v[:,None])*m),axis=1)/np.maximum(abs(v),.00001)
g=uniform_filter1d(minimum_filter1d(np.clip(limit,0,1),1601),1001)
y=m+v[:,None]*g[:,None];print(len(m)/44100,abs(y).max(),g.mean())
write('Kuwago.wav',44100,y.astype('float32'))
