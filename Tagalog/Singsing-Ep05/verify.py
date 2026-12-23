import sys,json,subprocess as sp,re
from pathlib import Path
m=sys.argv[1]
def info(f):return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
v,a=info(m)[:2]
assert (v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']))==(1080,1920,'30/1',16516)
assert abs(float(a['duration'])-float(v['duration']))<.04
def md5(f):return sp.check_output(['ffmpeg','-v','error','-i',f,'-vn','-c:a','copy','-f','md5','-'])
assert md5(m)==md5('Mix.m4a')
cc=[int(j)*60+float(k.replace(',','.')) for j,k in re.findall(r'00:(\d\d):(\d\d,\d+)',Path('Final.srt').read_text())]
assert len(cc)==898 and all(b>=a for a,b in zip(cc,cc[1:])) and cc[-1]<=float(v['duration'])
sp.run(['ffmpeg','-v','error','-xerror','-i',m,'-f','null','-'],check=True)
print(v['duration'],a['duration'],len(cc)//2,'cues, full decode, mix identical')
