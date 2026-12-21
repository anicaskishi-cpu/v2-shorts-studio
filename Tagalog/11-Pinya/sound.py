import numpy as np,subprocess as sp
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
sr=48000
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i','voice.mp3','-ac','1','-ar','48000','-t','73.49','-f','f32le','-']),np.float32)
y=np.stack([x,x],1)*.69
rng=np.random.default_rng(532)
def fx(start,dur,f,gain,pan=.5,mode=0):
 a=int(start*sr);l=min(int(dur*sr),len(y)-a);t=np.arange(l)/sr;u=t/dur
 z=sosfilt(butter(2,[f*.4,f*1.9],btype='bandpass',fs=sr,output='sos'),rng.normal(size=l));z/=z.std()
 if mode==0:env=np.sin(u*np.pi)**3;pan=pan+(u-.5)*.68*(1 if start>4 else -1)
 elif mode==1:env=np.exp(-u*6);z=z*.17+np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.45*t)
 elif mode==2:env=np.exp(-u*6);z=z*.35+np.sin(2*np.pi*(f*t+2*(1-np.exp(-36*t))))
 else:env=np.exp(-u*3)
 z*=gain*env*np.minimum(t*850,1);y[a:a+l,0]+=z*(1-pan);y[a:a+l,1]+=z*pan
fx(.734,.16,4300,.13,.4,3)
fx(.76,.21,161,.183,.47,2)
fx(.77,.34,1630,.044,.49,1)
for t in [1.607,2.19,9.22,12.8,38.27,64.45,69.57]:
 fx(t,.185,172,.095,.52,2)
for t in [7.78,70.67]:
 fx(t,.372,83,.29,.57,2)
 fx(t+.01,.48,921,.14,.64,3)
 for u in rng.uniform(.012,.36,19):fx(t+u,.076,2750,.038,rng.random(),3)
for t in [10.49,10.57,32.81,33.96,34.06,36.15,36.51,37.12,37.64,38.11]:
 fx(t,.204,3187,.057,.44,3)
 fx(t,.127,812,.051,.41,3)
for t in [39.54,40.06,40.91,41.54,42.27,45.14,46.26,47.36,48.19,49.15,50.46]:
 fx(t,.23,353*2**((t-39.54)/8),.036,.5,2)
fx(70.09,.24,177,.19,.54,2)
fx(70.12,.48,844,.078,.59,1)
y[-4800:]*=np.linspace(1,0,4800)[:,None]
write('mix.wav',sr,y.astype('f'))
