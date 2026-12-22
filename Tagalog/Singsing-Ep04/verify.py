import json,re,numpy as np,subprocess as sp,sys
from pathlib import Path
f=sys.argv[1]
s=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
assert len(s)==2 and int(s[0]['nb_frames'])==7131 and abs(float(s[0]['duration'])-float(s[1]['duration']))<.055
def decode(x):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',x,'-vn','-ar','8000','-ac','1','-f','f32le','-']),np.float32)
x,y,z=map(decode,['voice.mp3','Mix.m4a',f])
print('Duration',len(z)/8000,'mix correlation',np.corrcoef(y[:len(x)],z[:len(x)])[0,1])
assert np.corrcoef(y[:len(x)],z[:len(x)])[0,1]>.99
print('VO correlation',np.corrcoef(x,z[:len(x)])[0,1])
t=[float(m)*60+int(a)+int(b)/1000 for m,a,b in re.findall(r'00:(\d\d):(\d\d),(\d+)',Path('Final.srt').read_text())]
assert len(t)==310 and np.all(np.diff(t)>=0)
ix=[round((a+b)*12) for a,b in zip(t[::2],t[1::2])]
sel='+'.join('eq(n\\,%d)'%j for j in ix)
sel="+".join("("+("+".join(sel.split("+")[i:i+20]))+")" for i in range(0,len(ix),20))
raw=sp.check_output(['ffmpeg','-v','error','-threads','3','-i',f,'-vf','select='+sel+',scale=216:384','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'])
a=np.frombuffer(raw,np.uint8).reshape(len(ix),384,216,3)
r,g,b=a[:,238:316].transpose(3,0,1,2)
count=((r>162)&(g>120)&(b<100)).sum((1,2))
print('Yellow captions',len(count),'minimum yellow pixels',count.min(),'low',np.where(count<12))
assert count.min()>0
