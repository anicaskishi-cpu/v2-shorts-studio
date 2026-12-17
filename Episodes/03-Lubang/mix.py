from pathlib import Path
from shots import starts
exec(Path('../../Cutout/source/sound.py').read_text().split('# Soft bass')[0].replace('T=13','T=45'))
def glide(at,d,f,g,pan=0):
 t=times(d);v=2*np.pi*f*(t+.0013*np.sin(t*4))
 add(music,at,g*np.sin(t*np.pi/d)**1.7*(np.sin(v)+.33*np.sin(2.01*v)+.2*np.sin(3*v)),pan)
def low(at,g=.075):
 tone(at,92,g,.61,28,5,attack=.013);noise(at,.45,.032,152)
for i,(a,midi) in enumerate([(0,38),(2.82,38),(5.42,34),(9.8,36),(12.43,38),(16.7,34),(19.78,33),(21.25,38),(24.94,36),(26.9,34),(30.1,41),(32.57,36),(34.4,38),(36.22,33),(39.81,38),(42.12,38)]):
 hz=440*2**((midi-69)/12)
 low(a,.064)
 for k,r in enumerate([1,1.5,2,3.01]):glide(a,4.1 if i<14 else 2.74,hz*r,.013/(1+k*.38),(-1)**k*.36)
 for j,q in enumerate([1,1.5,2]):
  tone(a+.34*j,2*hz*q,.021-j*.003,1.7,b=4.7,pan=.15*(-1)**j,track=music,harm=.31,attack=.021)
for j in range(11):
 a=j*4.27
 noise(a,5.79,.004,774,-.18,True)
for a in [0,6.88,12.49,26.96,38.62,42.23]:
 for j in range(5):
  t=a+.27*j
  tone(t,rng.uniform(2600,3100),.005,.185,rng.uniform(1880,2150),3,pan=.56,attack=.034)
for t in np.arange(2.84,5.41,.42).tolist()+np.arange(15.41,16.7,.41).tolist()+np.arange(28.6,30.2,.13).tolist():
 noise(t,.074,.026,5623);tone(t,1330,.014,.067,942)
for a in starts[1:-2]:
 noise(a-.22,.37,.019,887,-.51,True);noise(a-.13,.35,.013,2250,.55,True)
for a in (5.47,12.57,18.35,22.76,23.66,25.12,36.29,38.24):
 for j in range(6):noise(a+j*.031,.113,.016,2860+j*620,.21*j-.5)
for a in [10,30.24,32.98,34.85]:
 noise(a,2.38,.012,1820,-.41,True);noise(a+.24,1.94,.009,4170,.53,True)
for a in [16.8,17.05,17.37,18.06]:noise(a,.29,.014,5569,.24)
t=times(2.42);v=t*104-10*t*t
motor=np.sin(np.pi*t/t[-1])**2*sum(np.sin(2*np.pi*v*i)/i for i in range(1,7))
add(fx,20.79,motor*.047,-.23);noise(20.85,2.22,.018,446,.4,True)
for a in [32.72,33.06,33.76,34.42]:noise(a,.49,.021,792)
for a in [38.66,42.2]:low(a,.099)
for f in [146.83,220,293.66,349.22]:tone(42.24,f,.014,2.76,b=2.93,attack=.068)
noise(27.04,1.62,.010,5775,.21,True);noise(27.09,1.5,.024,161,-.25,True)
bed=(music+fx);bed[-24000:]*=np.linspace(1,0,24000)[:,None]
wavfile.write('Atmosphere.wav',sr,(bed*31000).clip(-32766,32766).astype('int16'))
rate,vo=wavfile.read('Narration.wav')
mix=bed+vo[:,None]/32768
print(rate,np.max(abs(mix)),np.std(vo)/32768,np.std(bed))
wavfile.write('/tmp/dialogue.wav',sr,(mix*32000).clip(-32766,32766).astype('int16'))
