"""Original 13-second rhythm and physical cues, 48 kHz. No synthetic voice."""
from pathlib import Path
lib=(Path('../../Cutout/source/sound.py')).read_text()
exec(lib.split('# Soft bass')[0])
def air(t,d=.32,vol=.13,side=1):
 for j,hz in enumerate([690,1220,2870,5900]):
  noise(t+d*j*.048,d*.8,vol*(.92-.18*j),hz,(j-1.5)*.36*side,True)
 tone(t+.04,285,vol*.49,d,end=51,b=2,attack=d*.28)
def foot(at,amp=.1):
 tone(at,162,amp,.16,end=58,harm=.33)
 noise(at,.101,amp*.66,1100)
 noise(at+.009,.06,amp*.31,6400)
def squeak(t,hz):
 for j in range(3):
  tone(t+.032*j,hz+j*105,.054,.06,end=hz+140+j*81,harm=.33,b=2)
 noise(t,.17,.028,3600,wash=True)
def pick(at,f,d,g,pan):
 for p,z in enumerate([1,.34,.17,.085]):
  tone(at,f*(p+1),g*z,d,b=4,pan=pan,harm=.04,track=music,attack=.004)
def snare(t,g):
 noise(t,.11,g,8100,track=music);noise(t+.013,.12,g*.84,3700,track=music)
 tone(t,232,g*.7,.133,end=150,track=music)
for i in range(52):
 t=i*.25
 if 6.62<t<9.8 or 10.63<t<12.07:continue
 root=[146.832,174.614,195.998,220,146.832,130.813,110,110,146.832,146.832,174.614,220,146.832][i//4]
 if i%2==0:
  f=root*(.5 if i%4==0 else .75)
  tone(t,f,.074,.33,end=f*.975,harm=.42,b=4,track=music)
  tone(t,122,.067,.122,end=35,b=3,track=music)
 if i%4==2:snare(t,.033)
 noise(t,.061,.012,10500,pan=(-1)**i*.19,track=music)
 if i%4 in [1,3]:
  for j,r in enumerate([1,1.2 if i//4 in (0,4,12) else 1.26,1.5]):
   pick(t+j*.011,root*2*r,.178,.024,-.27)
 if i in (0,3,6,8,11,14,16,19,20,21,23,25,40,41,49,50):
  pick(t,root*([4,3,4,5,4,6,5,3][i%8]),.25,.039,.3)
# Bun flips, palm slap, flourish and pass to our athlete
bell(.032,1047,.074);bell(.126,1318,.061)
air(.35,.27,.066)
tone(.404,340,.07,.21,810,b=2)
foot(.872,.119);noise(.882,.081,.039,4900)
bell(1.605,1568,.06);bell(1.694,2093,.051)
air(1.986,.395,.149)
foot(2.411);squeak(2.67,1180)
for t,f in [(3.007,280),(3.419,344),(3.827,407)]:
 air(t-.045,.172,.053,-1)
 tone(t,f,.069,.197,end=f*1.82,harm=.35,b=3)
 noise(t+.112,.056,.077,3900)
bell(4.174,2093,.047)
air(4.454,.232,.086,-1)
foot(4.955)
air(5.034,.397,.141);tone(5.195,220,.14,.281,end=880,b=3)
for i in range(6):
 noise(5.375+i*.12,.13,.036,2500+i*260,wash=True)
squeak(6.48,998);foot(6.78,.154)
air(6.865,.44,.161,-1)
tone(6.993,156,.148,.368,end=736,b=2,harm=.29)
# Slow air and a heartbeat, then silence before the bite
for t in [7.368,7.52]:
 tone(t,107,.169,.194,end=41,b=3)
noise(7.16,.78,.038,860,wash=True)
air(7.67,.425,.125,-1)
for k in range(19):
 t=8.292+k*.012+rng.random()*.007
 g=.153*(1-k*.037)
 noise(t,.042,g,rng.uniform(2100,10200),rng.uniform(-.33,.33))
 tone(t,rng.uniform(258,560),g*.43,.036,end=112,harm=.34)
tone(8.31,157,.226,.24,44,harm=.46)
air(8.51,.246,.089,-1);foot(9.011,.187);squeak(9.086,900)
air(9.282,.36,.107,-1);foot(9.443,.123)
for t in [9.808,10.218]:
 for j in range(4):noise(t+j*.019,.044,.061,4700+j*740)
 tone(t,373,.068,.142,end=123,harm=.47)
tone(10.57,238,.078,.146,end=91)
bell(10.75,1480,.043)
# Dry double take
snare(12.129,.062);tone(12.141,205,.11,.437,end=103,harm=.48,b=4)
for i,f in enumerate([588,556,440,294]):pick(12.14+.093*i,f,.42,.068,.16)
for nm,m in [('Score',music),('Effects',fx),('Music-FX',fx+.83*music)]:
 m[-1200:]*=np.linspace(1,0,1200)[:,None]
 wavfile.write(nm+'.wav',sr,(np.tanh(m*1.29)*30466).astype('int16'))
