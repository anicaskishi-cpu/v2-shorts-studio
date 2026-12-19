import numpy as np
from scipy.io.wavfile import read,write
from scipy.signal import butter,sosfilt
sr,x=read('../01-Saging/Farm.wav')
N=lambda t:round(t*sr)
rng=np.random.default_rng(133)
bed=np.r_[x,x[N(12):N(28)]].astype(float)
def add(start,dur,level,f):
 t=np.arange(N(dur))/sr
 bed[N(start):N(start)+len(t)]+=level*f(t)*np.sin(np.pi*t/dur)**1.5
def noise(t,hz):return sosfilt(butter(2,hz,fs=sr,output='sos'),rng.normal(size=len(t)))
for a in [.55,1.24,2.4,3.46,5,18.62,22.2,30.78,42.17,55.19,58.19,70.73,88.55,98.2]:
 add(a,.37,.087,lambda t:noise(t,1130))
for hz in [1073,1660,2129]:
 add(.73,.59,.047,lambda t:np.sin(2*np.pi*hz*t)*np.exp(-7*t))
for a in [2.72,4.58,77.16,77.61,78.08,78.53,78.99,79.45]:
 add(a,.092,.18,lambda t:noise(t,6300))
 add(a,.29,.135,lambda t:np.sin(2*np.pi*(158*t-175*t*t))*np.exp(-5*t))
add(3.89,1.44,.128,lambda t:noise(t,520)*(.75+.22*np.sin(t*70)))
for a in [55.56,72,95.14,99.2]:
 for j,hz in enumerate([660,831,988]):add(a+j*.082,.38,.053,lambda t:np.sin(2*np.pi*hz*t)*np.exp(-7*t))
write('bed.wav',sr,bed.astype('f'))
