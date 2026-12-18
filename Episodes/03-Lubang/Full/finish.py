"""Encode a complete edit, or follow the renderer while it is still writing JPGs."""
import os,subprocess as sp,time
from pathlib import Path
from PIL import Image
import numpy as np
folder=Path(os.environ.get('OUT','frames'))
# Retain English VO timing and dates. Lower the dialogue over the pages to keep text legible.
def cueTime(q):
 h,m,s=q.split(':');return float(s)+60*int(m)+3600*int(h)
captions=[]
for row in Path('../Lubang.ass').read_text().splitlines():
 if row.startswith('Dialogue:'):
  t=cueTime(row.split(',')[1])
  if 5.46<=t<9.79 or 12.56<=t<15.37 or 36.32<=t<39.85:
   row=row.replace('508,1310','508,1428')
 captions.append(row)
Path('Island.ass').write_text('\n'.join(captions)+'\n')
Path('Island.srt').write_bytes(Path('../Lubang.srt').read_bytes())
command=['ffmpeg','-v','error','-y','-threads','1','-framerate','30','-f','image2pipe','-vcodec','mjpeg','-i','pipe:0','-i','Mix.wav','-filter_complex_threads','2','-filter_complex',
 '[0:v]scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,eq=saturation=0.915,split=2[clean][c];[c]ass=Island.ass,split[print][half];[half]scale=540:960:flags=lanczos[phone]']
for tag,title,crf,preset in [('print','Island',17,'veryfast'),('clean','Island-Clean',17,'veryfast'),('phone','Preview',21,'veryfast')]:
 command+=['-map','['+tag+']','-map','1:a:0','-fps_mode','cfr','-r','30','-c:v','libx264','-crf',str(crf),'-threads','2','-preset',preset,'-maxrate','14700k','-bufsize','20M','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',title+'.mp4']
p=sp.Popen(command,stdin=sp.PIPE)
last=None;deltas=[]
for i in range(1350):
 path=folder/('%04d.jpg'%i)
 for attempt in range(900):
  if path.is_file():
   data=path.read_bytes()
   if data.endswith(b'\xff\xd9'):break
  time.sleep(.2)
 else:raise RuntimeError(str(path))
 with Image.open(path) as pic:
  assert pic.size==(1080,1920)
  pic.draft('L',(75,130));a=np.array(pic.convert('L'),float)
  if last is not None:deltas.append((round(np.abs(a-last).mean(),3),i))
  last=a
 p.stdin.write(data)
 if i%60==59:print('encoded',i+1,flush=True)
p.stdin.close()
assert p.wait()==0
print('Largest visual changes',sorted(deltas,reverse=True)[:30])
print('Still frames',[i for d,i in deltas if d<.025])
