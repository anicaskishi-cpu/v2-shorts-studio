import numpy as np,subprocess as sp
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
sr=48000
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i','voice.mp3','-ac','1','-ar','48000','-t','85.5','-f','f32le','-']),np.float32)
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
for t in [.17,.31]:
 fx(t,.15,2230,.079,.48,1);fx(t,.095,5800,.062,.46,3)
for t in [2.4,4.58,5.76,6.67]:
 fx(t,.32,412,.092);fx(t+.023,.31,1250,.048)
for t in [5.56,5.855,7.13,7.35]:fx(t,.31,75,.28 if t>7 else .21,.5,2)
fx(7.13,.68,1900,.095,.57,3);fx(7.19,.52,5900,.042,.63,3)
for t in rng.uniform(7.2,7.83,27):fx(t,.043,3900,.032,rng.random(),3)
fx(5.848,.128,1280,.23,.54,3);fx(5.85,.42,61,.48,.47,2);fx(5.86,.23,169,.26,.49,2)
fx(11.22,.55,474,.084);fx(11.29,.38,1030,.034)
for t in [6.34,6.71,7.04,7.48,7.91]:fx(t,.12,138,.051,.2+(t-6.34)*.29,2)
#BED
for a,b in [(19.92,20.4),(23.7,24.59),(37.31,37.94),(47.61,47.87),(51.54,51.73),(53.14,53.8),(60.03,60.68),(67.8,68.12),(74.22,74.49),(80.63,80.94),(83.26,83.61),(84.08,84.64)]:
 fx(a,b-a,419,.073);fx(a+.016,b-a,1370,.037)
for a in (25.12,26.25,27.43,28.48,29.06,30.16,32.5,35.59,37.19,39.5,69.77,77.59,78.04,79.24,79.49,83.55):
 fx(a,.23,79,.14,.52,2);fx(a,.14,1673,.037,.5,3)
for a in (28.95,29.012,78.01):
 fx(a,.304,68,.376,.55,2);fx(a,.16,855,.191,.48,3);fx(a,.11,262,.143,.55,1)
for a in [24.83,25.4,26.12,29.32,33.01]:fx(a,.41,2153,.041,.45,3)
fx(54.29,.88,747,.043);fx(54.3,.73,1410,.033,.52,1)
for a in (55.63,56.34,57.04,57.75,58.46,59.17):
 fx(a,.198,51,.129,.5,2);fx(a+.158,.148,71,.091,.5,2)
for a in (62.51,63.46,63.65):fx(a,.139,2231,.028,.51,1)
fx(78.18,.945,432,.095);fx(79.244,.44,114,.297,.51,2)
fx(79.25,.79,832,.147,.59,3)
for a in rng.uniform(79.26,80.19,22):fx(a,.089,1190,.087,rng.random(),2)
y[-4800:]*=np.linspace(1,0,4800)[:,None]
write('mix.wav',sr,y.astype('f'))
