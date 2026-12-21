from pathlib import Path as P
import numpy as np,subprocess as sp,re,json,textwrap
from scipy.ndimage import gaussian_filter1d
from speakers import byline
audio=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i','voice.mp3','-ar','16000','-f','f32le','-']),np.float32)
a=np.lib.stride_tricks.sliding_window_view(np.pad(audio,(320,320)),640)[::160]
spec=np.abs(np.fft.rfft(a*np.hanning(640)))**2
db=10*np.log10(1e-12+spec[:,5:115].sum(1)/78000)
power=gaussian_filter1d(db,1.1)
L=[x.strip() for x in open('ElevenLabs-Ep03.txt') if x.strip() and not x.startswith('[')]
T=list(map(float,P('starts.txt').read_text().split()))
S=[x.split('|')[0].split(' ',1)[1] for x in open('story.txt')]
assert len(S)==len(L)==len(T)-1==115
n=5967;frames=[None]*n
def stamp(t):
 m,ms=divmod(round(t*1000),60000)
 return f'00:{m:02d}:{ms//1000:02d},{ms%1000:03d}'
def phones(line):
 for a,b in [('mga','manga'),('ko,','ko,'),('ng ','nang '),('gabriel','gabriyel'),('sofia','sofiya'),('meeting','miting'),('finance manager','faynans manadjer'),('sir','ser'),('chi','tsi'),('marco','marko'),('isabella','isabela')]:
  line=line.replace(a,b) if a!='ng ' else re.sub(r'\bng\b','nang',line)
 return re.sub('[^a-z ]','',line.replace('ng','ŋ').replace('ŋ','n')).strip()
def align(line,l,r):
 q=phones(line.lower());v='aeiou';w=np.array([1.65 if c in v else .45 if c==' ' else .94 for c in q])
 idx=np.arange(l,r);z=np.clip((power[l:r]+48)/26,0,1)
 # Match successive vowels to voiced peaks and closures to dips with monotonic duration constraints.
 u=np.cumsum(.17+.83*z);u/=u[-1];expected=(w.cumsum()-w*.5)/w.sum()
 prev=None;steps=[]
 for k,c in enumerate(q):
  cost=((u-expected[k])*len(q)*.52)**2+(1-z if c in v else z if c in 'pbm ' else z*.23)*2.8
  if k:
   gap=max(1,min(3,len(idx)//(2*len(q))))
   best=np.minimum.accumulate(prev)
   back=np.maximum.accumulate(np.where(prev==best,np.arange(len(idx)),0))
   cost+=np.r_[np.full(gap,np.inf),best[:-gap]]
   steps.append(np.r_[np.zeros(gap,int),back[:-gap]])
  prev=cost
 j=int(np.argmin(prev));centers=[j]
 for st in reversed(steps):j=int(st[j]);centers.append(j)
 return q,np.array(centers[::-1])+l
with open('final-shots.txt','w') as shots,open('Final.srt','w') as sub:
 for i,(txt,shot,start,end) in enumerate(zip(L,S,T,T[1:]),1):
  cut=max(0,round(start*24)-1);stop=round(end*24)-1
  print(cut/24,shot,file=shots)
  l=round(start*100);r=round(end*100)
  valid=np.where(power[l:r]>-44)[0]
  if len(valid):r=min(r,l+valid[-1]+6)
  if i not in (1,115):
   txt=txt.replace('chi.','Qi.').replace('Chi…','Qi…')
   parts=[txt]
   if i in (24,64,109):
    key={24:'Monteverde',64:'biglang',109:'uminit'}[i];j=txt.index(key);parts=[txt[:j].strip(),txt[j:]]
   ts=[start]+({24:[45.45],64:[131.78],109:[234.45]}.get(i,[]))+[min(end-.03,r/100+.16)]
   for k,part in enumerate(parts):
    print(stamp(ts[k])+' --> '+stamp(ts[k+1]),textwrap.fill(part,26,break_on_hyphens=False),'',sep='\n',file=sub)
  if i not in byline:continue
  q,ct=align(txt,l,r)
  for f in range(cut,stop):
   t=round((f+.5)*100/24);j=np.argmin(abs(ct-t));c=q[j];amp=np.clip((power[t]+45)/26,0,1)
   if t<l-2 or t>=r or power[t]<-47:shape='rest'
   elif c in 'aeiou':shape=c
   elif c in 'mbp':shape='mbp'
   elif c in 'fv':shape='fv'
   elif c==' ':shape='rest'
   else:shape='cons'
   frames[f]=[byline[i],shape,shape,0,float(amp)]
  for c,pos in zip(q,ct):
   if c in 'mbp':
    f=min(stop-1,max(cut,round(pos*.24)-1));frames[f]=[byline[i],'mbp','mbp',0,0]
 print(n/24,'end end',file=shots)
for a,b in zip(frames,frames[1:]):
 if a and b and a[0]==b[0] and a[2]!=b[1] and 'mbp' not in (a[2],b[1]):
  b[1:4]=[a[2],b[1],.77]
P('visemes.json').write_text(json.dumps(frames))
s=P('Final.srt').read_text().strip().split('\n\n')
P('Final.srt').write_text(''.join(str(j+1)+'\n'+v+'\n\n' for j,v in enumerate(s)))
