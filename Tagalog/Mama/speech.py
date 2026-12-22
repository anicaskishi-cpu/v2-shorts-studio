from scipy.io.wavfile import read
from scipy.ndimage import gaussian_filter1d
import numpy as np,json,re
x=read('voice.wav')[1].astype(float)/32768
q=np.sqrt((x.reshape(-1,441)**2).mean(1))
v=gaussian_filter1d(q,2)
vis=np.zeros(60000,'i')
for t,d,s,sc,em,txt,src in json.load(open('time.json')):
 if s=='n':continue
 a=round(t*100);b=round((t+d)*100)
 txt=txt.lower().replace('mga','manga')
 parts=list(re.finditer('[aeiou]',txt))
 if not parts:continue
 # Align each vowel in order to a nearby speech-energy peak.
 r=v[a:b];r=np.minimum(r/(.001+np.percentile(r,80)),1)
 pos=np.arange(len(r));dt=len(r)/len(parts)
 last=-4
 for i,m in enumerate(parts):
  goal=(.52*(m.start()+.5)/len(txt)+.48*(i+.5)/len(parts))*len(r)
  score=r-.68*((pos-goal)/max(dt,9))**2
  score[:last+4]=-10000
  k=int(np.argmax(score));last=k
  op=3 if m[0] in 'ou' else 4 if m[0] in 'ei' else 2
  l=max(0,k-6);u=min(len(r),k+8)
  vis[a+l:a+u]=op
  if m.start() and txt[m.start()-1] in 'mpb':vis[a+max(0,k-8):a+max(0,k-3)]=0
vis[v<.026]=0
vis[(v<.070)&(vis>0)]=1
np.save('mouth',vis)
