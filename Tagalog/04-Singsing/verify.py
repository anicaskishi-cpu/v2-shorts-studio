import sys,subprocess as sp,json,hashlib
def probe(n):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',n]))['streams']
def audio(n):
 return hashlib.sha256(sp.check_output(['ffmpeg','-v','error','-i',n,'-map','0:a','-c','copy','-f','adts','-'])).digest()
for n in sys.argv[1:]:
 v,a=probe(n)
 assert int(v['nb_frames'])==7440 and v['r_frame_rate']=='24/1'
 assert abs(float(a['duration'])-309.89)<0.01
 assert audio(n)==audio('Singsing-Preview.mp4')
 print(n,v['width'],v['height'],v['nb_frames'],a['duration'],'matched audio')
