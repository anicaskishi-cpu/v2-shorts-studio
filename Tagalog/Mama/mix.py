import numpy as np,subprocess as sp,json
from scipy.io.wavfile import write,read
r=44100
def run(x):return sp.check_output('ffmpeg -v error '+x,shell=True)
W={f:np.frombuffer(run('-i '+f+'.mp3 -ar 44100 -ac 1 -f f32le -'),'<f4').copy() for f in 'em'}
for w in W.values():w*=.12/np.sqrt(np.mean(w*w))
out=[];tl=[];time=0
for i,l in enumerate(open('edit')):
 s,a,b,scene,em,line=l.strip().split(' ',5);f='em'[s!='e'];a,b=map(float,(a,b))
 w=W[f][round(a*r):round(b*r)].copy()
 w[:420]*=np.linspace(0,1,420);w[-420:]*=np.linspace(1,0,420)
 keep=np.ones(len(w),bool)
 for c,d in np.loadtxt(f+'.g'):
  if a<c<b and d>.32:
   h=(d-.29)*.5
   keep[max(0,round((c-a-h)*r)):round((c-a+h)*r)]=False
 w=w[keep]
 gap=.12 if s!='n' else .075
 if a in (0,107.02,213.48,349,363.26,383.82,425.64,459.97,504.74,525.81,346.84) and i:gap=.58
 out.extend([np.zeros(round(gap*r),'f'),w]);time+=gap
 tl.append([time,len(w)/r,s,scene,em,line,a]);time+=len(w)/r
rate=time/597.8
print(time,rate)
write('splice.wav',r,np.concatenate(out))
sp.run(f'ffmpeg -v error -y -i splice.wav -af atempo={rate},alimiter=limit=0.94:latency=1,apad,atrim=end=600 -ar 44100 voice.wav',shell=True,check=True)
def stamp(v):
 v=round(v*1000);return f'00:{v//60000:02}:{v//1000%60:02},{v%1000:03}'
k=0
with open('Mama.srt','w') as o:
 for row in tl:
  row[0]/=rate;row[1]/=rate
  t,d,s,scene,em,line,a=row
  words=line.split();groups=[]
  for w in words:
   if not groups or len(groups[-1])>=5 or len(' '.join(groups[-1]))+len(w)>32 or groups[-1][-1][-1] in '.?!…' and len(groups[-1])>2:groups.append([])
   groups[-1].append(w)
  lens=np.array([len(' '.join(g))**.78 for g in groups]);ends=t+d*np.cumsum(lens)/lens.sum()
  for g,z in zip(groups,ends):
   k+=1;print(k,stamp(t)+' --> '+stamp(z),' '.join(g),'',sep='\n',file=o);t=z
json.dump(tl,open('time.json','w'))
