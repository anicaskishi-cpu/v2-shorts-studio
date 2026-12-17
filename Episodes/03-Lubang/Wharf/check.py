import json,subprocess as sp
from pathlib import Path
for file,w in [('Wharf.mp4',1080),('Review.mp4',720)]:
 v,a=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams',file]))['streams']
 print(file,v['width'],v['height'],v['nb_frames'],v['r_frame_rate'],v['duration'],a['duration'])
 assert int(v['nb_frames'])==240 and v['width']==w and v['r_frame_rate']=='30/1' and abs(float(a['duration'])-8)<.04
 sp.run(['ffmpeg','-loglevel','error','-xerror','-i',file,'-f','null','-'],check=True)
assert len(Path('Wharf.srt').read_text().strip().split('\n\n'))==6
