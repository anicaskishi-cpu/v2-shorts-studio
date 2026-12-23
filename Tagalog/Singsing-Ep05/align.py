import re,json,numpy as np,subprocess,difflib
from scipy.ndimage import gaussian_filter1d
def norm(t):return re.sub('[^a-z]','',t.lower()).translate(str.maketrans('ceofvq','kiupbk'))
x=np.frombuffer(subprocess.check_output('ffmpeg -v error -i voice.mp3 -ar 16000 -ac 1 -f f32le -'.split()),'f')
x=np.pad(x,(0,551*16000-len(x)))
q=np.sqrt(np.mean(x.reshape(-1,160)**2,axis=1))
v=gaussian_filter1d(q,2)
def ts(t):return int(t[3:5])*60+float(t[6:].replace(',','.'))
ref='';tt=[]
for b in open('timing.srt').read().strip().split('\n\n'):
 _,tm,*txt=b.splitlines()
 a,z=map(ts,tm.split(' --> '));txt=norm(' '.join(txt));ref+=txt;tt+=list(np.linspace(a,z,len(txt),endpoint=False))
rows=[l.strip().split(' ',2) for l in open('script')]
full=''.join(norm(r[-1]) for r in rows)
pairs=[(i+k,tt[j+k]) for i,j,n in difflib.SequenceMatcher(None,full,ref,autojunk=False).get_matching_blocks() for k in range(n)]
print(len(full),len(pairs))
pos=np.interp(np.arange(len(full)+1),*zip(*pairs))
def snap(t,r):
 i=round(100*t);b=max(0,i-r);z=min(len(v),i+r)
 return (b+np.argmin(100*v[b:z]+((np.arange(b,z)-i)/r)**2))/100
loc=np.cumsum([0]+[len(norm(r[-1])) for r in rows])
cuts=[0]+[snap(pos[i],54) for i in loc[1:-1]]+[550.50]
cuts[27]=144.55
def stamp(t):
 t=round(t*1000);return f'00:{t//60000:02}:{t//1000%60:02},{t%1000:03}'
o=open('Final.srt','w');num=0;tl=[]
for i,(sc,s,txt) in enumerate(rows):
 a,b=cuts[i:i+2];print(i,sc,s,a,round(b-a,2),txt[:13])
 tl.append([a,b-a,s,sc,'',txt,0])
 words=txt.split();groups=[]
 for w in words:
  if not groups or len(groups[-1])>=4 or len(' '.join(groups[-1]))+len(w)>21 or groups[-1][-1][-1] in '.?!…' and len(groups[-1])>=2:groups.append([])
  groups[-1].append(w)
 if len(groups)>1 and len(groups[-1])==1 and len(groups[-2])>=3:groups[-1].insert(0,groups[-2].pop())
 total=loc[i];t=a
 for k,g in enumerate(groups):
  text=' '.join(g);total+=len(norm(text));est=pos[total]
  z=b if k==len(groups)-1 else min(b-.44*(len(groups)-1-k),max(t+.48,snap(est,23)))
  num+=1;print(num,stamp(t)+' --> '+stamp(z),text,'',sep='\n',file=o);t=z
json.dump(tl,open('time.json','w'))
exec(open('../Mama/speech.py').read().split("v=gaussian_filter1d(q,2)")[1].replace("60000","55100").replace("s=='n'","s=='-'"))
