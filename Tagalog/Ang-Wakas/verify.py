import numpy as np, subprocess as sp,json,sys,re
from pathlib import Path
f=sys.argv[1]
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
print(v['width'],v['height'],v['nb_frames'],v['duration'],a['duration'],flush=True)
assert (v['width'],v['height'],int(v['nb_frames']))==(1920,1080,18856) and abs(float(v['duration'])-float(a['duration']))<.05
def audio(file):return sp.check_output(['ffmpeg','-v','error','-i',file,'-map','0:a','-c','copy','-f','adts','-'])
assert audio(f)==audio('/dev/shm/wide/Mix.m4a')
ts=[int(m)*60+float(s.replace(',','.')) for m,s in re.findall(r'00:(\d\d):(\d\d,\d+)',Path('Ang-Wakas.srt').read_text())]
assert np.all(np.diff(ts)>=0)
indices={round((a+b)*12) for a,b in zip(ts[::2],ts[1::2])}
p=sp.Popen(['ffmpeg','-v','error','-threads','3','-i',f,'-vf','scale=240:135:flags=fast_bilinear','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=-1)
bad=[];black=[];j=0
while True:
 d=p.stdout.read(240*135*3)
 if not d:break
 img=np.frombuffer(d,np.uint8).reshape(135,240,3)
 if img.max()<60:black.append(j)
 if j in indices:
  r,g,b=img[105:133].transpose(2,0,1)
  if ((r>135)&(g>108)&(b<110)).sum()<5:bad.append(j)
 j+=1
print('frames',j,'caption samples',len(indices),'low yellow',bad[:20],'black',black[:10],flush=True)
assert p.wait()==0 and j==18856 and not black
