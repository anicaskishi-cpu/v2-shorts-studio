import numpy as np
from scipy.io.wavfile import read,write
from scipy.signal import butter,sosfilt
sr,x=read('../01-Saging/Farm.wav')
N=lambda t:round(t*sr)
rng=np.random.default_rng(133)
bed=np.r_[x,x[N(12):N(29)]].astype(float)[:N(90.36667)]
def add(start,dur,level,f):
 t=np.arange(N(dur))/sr
 bed[N(start):N(start)+len(t)]+=level*f(t)*np.sin(np.pi*t/dur)**1.5
def noise(t,hz):return sosfilt(butter(2,hz,fs=sr,output='sos'),rng.normal(size=len(t)))
for a in [1.13,2.59,3.9,4.84,5.72,6.58,15.74,23.51,27.25,30.84,34.59,42.25,51.48,55.09,57.69,61.39,64.17,66.14,72.36,79.35,89.79]:
 add(a,.33,.08,lambda t:noise(t,1240))
add(.07,.62,.125,lambda t:noise(t,7850)*(.64+.31*np.sin(t*117)))
for a in [3.4,56.14]:
 add(a,2.6 if a<10 else 1.45,.042,lambda t:noise(t,9030)*(.77+.21*np.cos(50*t)))
for a in [6.71,64.39,66.4]:
 add(a,.105,.158,lambda t:noise(t,4860))
 add(a,.32,.135,lambda t:np.sin(2*np.pi*(158*t-175*t*t))*np.exp(-5*t))
for a in [4.27,25.21,32.71,61.61,64.92,89.58]:
 for j,hz in enumerate([660,831,988]):add(a+j*.082,.4,.052,lambda t:np.sin(2*np.pi*hz*t)*np.exp(-7*t))
bed[-N(.67):]*=np.linspace(1,0,N(.67))
write('bed.wav',sr,bed.astype('f'))
