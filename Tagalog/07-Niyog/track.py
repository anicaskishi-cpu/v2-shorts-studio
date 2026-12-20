"""Track voiced energy and vowel colour on 10 ms hops. Use the unscored Pochology recording."""
import numpy as np,subprocess
from scipy.ndimage import gaussian_filter1d,median_filter
from scipy.signal import find_peaks
import re
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice.mp3','-ar','16000','-ac','1','-f','f32le','-']),'f')
x=np.pad(x,640)
windows=np.lib.stride_tricks.sliding_window_view(x,640)[::160]
f=np.fft.rfftfreq(1024,1/16000)
P=abs(np.fft.rfft(windows*np.hanning(640),n=1024))**2
r=10*np.log10(1e-8+P[:,(f>113)&(f<1300)].sum(1));r=gaussian_filter1d(r,1.24)
r-=np.percentile(r,95)
def band(a,b):return np.log(P[:,(f>a)&(f<b)].sum(1)+1e-6)
rounding=gaussian_filter1d(band(370,1010)-band(1310,3100),2)
spread=gaussian_filter1d(band(1800,3100)-band(500,920),2)
# Use local syllable peaks to keep bilabial closures visible on screen.
mx=median_filter(r,31)
loud=np.clip((r+24)/22,0,1)*np.clip((r-mx+14)/13,0,1)
loud=gaussian_filter1d(loud,.95)
vals=[]
for n in range(2711):
 j=int(n*100/30+4)
 v=loud[j]
 if v<.12:q='rest'
 elif v<.31:q='small'
 elif spread[j]>.07:q='wide'
 elif rounding[j]>4.18:q='o' if v<.72 else 'oh'
 elif v<.55:q='mid'
 elif v<.78:q='ah'
 else:q='open'
 vals.append(q)
for n in range(1,len(vals)-1):
 if vals[n-1]==vals[n+1] and vals[n]!='rest':vals[n]=vals[n-1]
import json
json.dump(vals,open('speech.json','w'))
from collections import Counter
print(Counter(vals))
