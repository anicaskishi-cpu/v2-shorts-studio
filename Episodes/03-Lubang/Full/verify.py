from pathlib import Path
import subprocess as sp, json
for name,w in [('Island',1080),('Island-Clean',1080),('Preview',540)]:
 f=name+'.mp4'
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
 assert (v['width'],v['height'])==(w,w*16//9)
 assert v['r_frame_rate']=='30/1' and int(v['nb_frames'])==1350
 assert all(abs(float(t['duration'])-45)<.034 for t in (v,a))
 assert v['codec_name']=='h264' and a['codec_name']=='aac'
 print(f,v['width'],v['height'],v['nb_frames'],v['duration'],a['duration'],flush=True)
 sp.run(['ffmpeg','-loglevel','error','-xerror','-i',f,'-f','null','-'],check=True)
text=Path('Island.srt').read_text()
assert len(text.strip().split('\n\n'))==48
assert text==Path('../Lubang.srt').read_text()
print('48 narration cues match the original voice edit')
import numpy as np
# Decode the actual display stream and measure frame-to-frame change at phone scale.
framebytes=sp.check_output(['ffmpeg','-v','error','-i','Island.mp4','-vf','scale=90:160:flags=area,format=gray','-f','rawvideo','-'])
thumbs=np.frombuffer(framebytes,np.uint8).reshape(1350,160,90).astype(np.int16)
motion=np.abs(np.diff(thumbs,axis=0)).mean(axis=(1,2))
still=np.where(motion==0)[0]
print('Identical consecutive frames at 90x160',len(still))
print('Largest changes in seconds',[(round((i+1)/30,3),round(float(motion[i]),1)) for i in np.argsort(motion)[::-1][:24]])
times=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0','Island.mp4']).decode().splitlines()
assert np.max(np.abs(np.sort(np.array(times,dtype=float))-np.arange(1350)/30))<.00001
print('All 1350 display timestamps conform to 30 fps.')
