"""Build the mix, caption timing, and optional isolated tracks from the supplied dialogue."""
import numpy as np
from scipy import signal
from scipy.io import wavfile
from pathlib import Path
import math
root=Path(__file__).resolve().parents[1];audio=root/'audio'
sr=48000;T=13;n=T*sr
music,fx,speech=[np.zeros((n,2)) for i in range(3)]
rng=np.random.default_rng(324)
def add(track,at,a,pan=0):
 j=round(sr*at);a=a[:n-j]
 track[j:j+len(a)]+=a[:,None]*np.sqrt([1-pan,1+pan])
def times(d):return np.arange(round(d*sr))/sr
def tone(at,f,g=.12,d=.25,end=None,b=7,pan=0,harm=.1,track=fx,attack=.003):
 t=times(d)
 env=np.exp(-b*t/d)*np.minimum(1,t/attack)*np.minimum(1,(d-t)*90)
 phi=2*np.pi*(f*t+(.5*(end-f)*t*t/d if end else 0))
 add(track,at,g*env*(np.sin(phi)+harm*np.sin(2*phi)+harm*.36*np.sin(3.014*phi)),pan)
def noise(at,d,g,hz,pan=0,wash=False,track=fx):
 t=times(d)
 q=signal.sosfilt(signal.butter(3,[hz*.42,hz],fs=sr,btype='bandpass',output='sos'),rng.normal(size=len(t)))
 env=np.sin(t*np.pi/d)**2 if wash else np.minimum(1,t*1200)*np.exp(-7*t/d)
 add(track,at,q*g*env/np.std(q),pan)
def bell(t,f,g=.1):
 for h,a in [(1,1),(2,.45),(3.18,.18),(5.15,.12)]:tone(t,f*h,g*a,.43/h**.3,b=6,harm=0)
# Soft bass, plucked chords and brushed hats. A full stop leaves room for the answer.
for i in range(52):
 at=i*.25
 if 7.17<at<11.5 or 2.0<at<2.97:continue
 if i%2==0:
  f=[130.813,98,110,87.307,130.81,98,116.54,130.81][(i//4)%8]
  if i%4==2:f*=1.5
  tone(at,f,.06,.39,end=f*.989,b=4,harm=.34,track=music,attack=.011)
  tone(at,103,.036,.104,end=39,track=music)
 if i%4==1:
  chord=[[329.63,392,493.88],[293.66,392,440],[329.63,440,523.25],[261.63,349.23,440]][(i//4)%4]
  for k,f in enumerate(chord):tone(at+.019*k,f,.021,.258,b=4,harm=.28,pan=.24*k-.38,track=music)
 if i%4==2:noise(at,.176,.017,2400,track=music)
 noise(at+.019,.112,.009,9750,.32,track=music)
# Coin / scanner / winding motor
bell(.17,1174,.089);bell(.29,1568,.079)
noise(.761,.26,.065,1160,.18,True)
tone(.917,568,.113,.08,end=280);noise(.916,.11,.092,5800)
tone(.989,1174,.077,.15,b=2);tone(1.09,1568,.07,.182,b=2)
tone(1.174,126,.051,.85,end=265,b=.79,harm=.55)
for j in range(8):noise(1.211+j*.101,.067,.028,2450,.08)
for t,g in [(2.039,.14),(2.238,.07),(2.47,.043)]:
 noise(t,.12,g,4890);tone(t,152,g*1.52,.17,end=53);tone(t,700,g*.6,.16,end=397)
t=times(.63);add(fx,2.048,.115*np.exp(-6*t)*np.sin(2*np.pi*204*t+7*np.sin(2*np.pi*10*t)*np.exp(-4*t)))
noise(2.875,.24,.065,1150,-.27,True);tone(3.05,373,.087,.195,end=958)
for j in range(5):noise(3.78+j*.059,.041,.034,3690)
noise(4.128,.29,.042,845,.32,True)
bell(5.72,988);bell(5.853,1318)
tone(7.198,233,.109,.36,end=80);noise(7.21,.12,.074,940)
for j in range(2):tone(7.66+j*.104,784-j*158,.041,.068)
noise(9.054,.314,.044,1140,.2,True)
tone(10.21,108,.111,.229,end=59);noise(10.206,.115,.053,1030)
tone(10.798,378,.085,.292,end=90,harm=.43)
for j in range(5):noise(10.85+j*.038,.051,.05,5600)
tone(11.063,828,.074,.408,end=117,b=1.26);noise(11.086,.45,.051,1410,.12,True)
for t,g in [(11.54,.15),(11.711,.066),(11.806,.043)]:
 tone(t,144,g*1.41,.239,end=52);noise(t,.133,g,4300)
noise(11.94,.249,.046,4000,0,True)
for j,f in enumerate([659,784,1046,1318]):bell(12.19+j*.102,f,.085)
lines=["He spent his last dollar on chips.","They got stuck.","Then the machine asked for a tip.","So he gave it one.","Try doing your job."]
starts=[.014,2.941,4.511,7.736,9.463]
for i,start in enumerate(starts):
 rate,x=wavfile.read(audio/f'line{i}.wav')
 a=signal.resample_poly(x.astype(float)/32768,sr,rate)
 a=signal.sosfilt(signal.butter(2,92,fs=sr,btype='high',output='sos'),a)
 a=np.tanh(a*.152/np.sqrt(np.mean(a*a)))
 add(speech,start,a)
 for j in range(4):add(speech,start+.031+j*.036,a*.042/(1+j),.46*(-1)**j)
def write(name,a):
 a[-2400:]*=np.linspace(1,0,2400)[:,None]
 wavfile.write(audio/(name+'.wav'),sr,(np.clip(a,-.99,.99)*32767).astype('int16'))
for name,a in [('Dialogue',speech),('Foley',fx),('Score',music)]:write(name,a)
write('Stereo',np.tanh((speech+.76*fx+.81*music)*1.116)*.91)
caps=[(.02,.425,'He spent'),(.425,.917,'his last'),(.917,1.43,'dollar'),(1.43,2.14,'on chips.'),(2.986,3.485,'They got'),(3.485,4.167,'stuck.'),(4.557,4.947,'Then the'),(4.947,5.389,'machine'),(5.389,5.814,'asked for'),(5.814,6.653,'a tip.'),(7.751,8.112,'So he'),(8.112,8.518,'gave it'),(8.518,9.103,'one.'),(9.465,9.789,'Try'),(9.789,10.123,'doing your'),(10.123,10.765,'job.')]
def ts(t,sub=False):
 a=int(round(t*100));return (f"00:00:{a//100:02d},{a%100:02d}0" if sub else f"0:00:{a//100:02d}.{a%100:02d}")
(root/'LastSnack.srt').write_text(''.join(f"{i+1}\n{ts(x,1)} --> {ts(y,1)}\n{t}\n\n" for i,(x,y,t) in enumerate(caps)))
head="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Pop,Open Sans Extrabold,117,&H00FFFFFF,&H00FFFFFF,&H001A0D16,&H750B0510,-1,0,0,0,100,100,-1,0,1,9,7,5,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for i,(x,y,t) in enumerate(caps):
 tag=r'{\pos(524,1370)\fscx90\fscy90\t(0,68,\fscx105\fscy105)\t(68,140,\fscx100\fscy100)}'
 if i in [5,9,15]:tag+=r'{\1c&H54DEFF&}'
 head+=f'Dialogue: 0,{ts(x)},{ts(y)},Pop,,0,0,0,,{tag}{t}\n'
(root/'source'/'captions.ass').write_text(head)
