import json,subprocess as sp,re,numpy as np
from pathlib import Path
f='/dev/shm/Palay-V2.mp4'
streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
for x in streams:print(x['codec_name'],x['duration'],x.get('nb_frames'))
assert int(streams[0]['nb_frames'])==4932 and abs(float(streams[0]['duration'])-float(streams[1]['duration']))<.04
def decode(f):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ar','8000','-ac','1','-f','f32le','-']),np.float32)
x,y=map(decode,['voice.mp3',f]);a=min(len(x),len(y))
corr=np.corrcoef(x[:a],y[:a])[0,1];print('VO correlation',corr);assert corr>.98
t=[float(m)*60+int(a)+int(b)/1000 for m,a,b in re.findall(r'00:(\d\d):(\d\d),(\d+)',Path('Palay.srt').read_text())]
assert np.all(np.diff(t)>=0)
ix=[round((a+b)*30) for a,b in zip(t[::2],t[1::2])]
sel='+'.join('eq(n\\,%d)'%j for j in ix)
raw=sp.check_output(['ffmpeg','-v','error','-threads','3','-i',f,'-vf','select='+sel+',scale=270:480','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'])
a=np.frombuffer(raw,np.uint8).reshape(len(ix),480,270,3)
print(len(ix),'caption checks',np.where((a[:,368:411].min(3)>192).sum((1,2))<12))
