import subprocess as sp,json
from pathlib import Path
for n in ['Lubang','Clean','Preview']:
 fn=n+'.mp4'
 tracks=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams',fn]))['streams']
 v,a=tracks
 assert v['nb_frames']=='1080' and v['codec_name']=='h264'
 assert a['codec_name']=='aac' and all(abs(float(t['duration'])-45)<.04 for t in tracks)
 assert v['height']*9==16*v['width']
 print(fn,v['width'],v['height'],v['nb_frames'],a['duration'])
def time(s):
 h,m,s=s.replace(',','.').split(':');return 3600*int(h)+60*int(m)+float(s)
cues=Path('Lubang.srt').read_text().strip().split('\n\n')
end=0
for cue in cues:
 i,ts,text=cue.splitlines();a,b=map(time,ts.split(' --> '))
 assert a>=end and b>a and b<=45
 end=b
print(len(cues),'English cues')
