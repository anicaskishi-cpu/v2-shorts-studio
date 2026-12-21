import subprocess as sp, numpy as np,json,re
from PIL import Image
f='Sungay.mp4'
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
print(v['width'],v['height'],v['nb_frames'],v['duration'],a['duration'])
assert (v['width'],v['height'],int(v['nb_frames']))==(1080,1920,2565) and abs(float(v['duration'])-float(a['duration']))<.05
def sound(f):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','8000','-f','f32le','-']),np.float32)
x,y=sound('voice.mp3'),sound(f)
print('voice correlation',np.corrcoef(x,y[:len(x)])[0,1])
ts=[int(m)*60+float(s.replace(',','.')) for m,s in re.findall(r'00:(\d\d):(\d\d,\d+)',open('Baka.srt').read())]
indices={round((a+b)*15) for a,b in zip(ts[::2],ts[1::2])}
p=sp.Popen(['ffmpeg','-v','error','-threads','4','-i',f,'-vf','scale=180:320','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=-1)
bad=[];black=[];j=0;sheet=Image.new('RGB',(900,1280));pick=[7,46,100,180,196,223,323,408,524,790,925,1070,1270,1395,1550,1720,1990,2130,2360,2540]
while True:
 d=p.stdout.read(180*320*3)
 if not d:break
 img=np.frombuffer(d,np.uint8).reshape(320,180,3)
 if img.max()<60:black.append(j)
 if j in pick:
  k=pick.index(j);sheet.paste(Image.fromarray(img),(180*(k%5),320*(k//5)))
 if j in indices:
  r,g,b=img[208:290].transpose(2,0,1)
  if ((r>185)&(g>151)&(b<91)).sum()<10:bad.append(j)
 j+=1
print('frames',j,'captions',len(indices),'low yellow',bad,'black',black[:10])
sheet.save('/tmp/bq.jpg',quality=93)
assert p.wait()==0 and j==2565 and not black
