import re,subprocess as sp,numpy as np,json
from PIL import Image
file='../Masters/Sungay-BeanFull.mp4'
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
print(v['width'],v['height'],v['r_frame_rate'],v['nb_frames'],v['duration'],a['duration'],flush=True)
assert (v['width'],v['height'],int(v['nb_frames']),v['r_frame_rate'])==(1080,1920,5130,'60/1') and abs(float(v['duration'])-float(a['duration']))<.05
def audio(f):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-ar','12000','-ac','1','-f','f32le','-']),np.float32)
src,mix,dup=map(audio,['voice.mp3','Take.wav',file])
print('correlation vs voice and mix',np.corrcoef(src,dup[:len(src)])[0,1],np.corrcoef(mix,dup[:len(mix)])[0,1],flush=True)
ts=[int(m)*60+float(s.replace(',','.')) for m,s in re.findall(r'00:(\d\d):(\d\d,\d+)',open('Full.srt').read())]
assert min(np.diff(ts))>=0
indices=[int((a+b)*30) for a,b in zip(ts[::2],ts[1::2])]
p=sp.Popen(['ffmpeg','-v','error','-threads','3','-i',file,'-vf','scale=180:320:flags=bilinear','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=-1)
bad=[];black=[];j=0;sheet=Image.new('RGB',(1080,1280));pick=[31,354,433,899,900,1176,1320,1650,1740,2130,2540,2849,2850,3010,3250,3400,3530,3810,4340,4580,4682,4750,4930,5100]
diff=[];caps=Image.new('RGB',(180*6,42*12))
while True:
 data=p.stdout.read(180*320*3)
 if not data:break
 img=np.frombuffer(data,np.uint8).reshape(320,180,3)
 if img.max()<60:black.append(j)
 if j in pick:
  k=pick.index(j);sheet.paste(Image.fromarray(img),(180*(k%6),320*(k//6)))
 if j in indices:
  k=indices.index(j);c=img[231:273];caps.paste(Image.fromarray(c),(180*(k%6),42*(k//6)))
  if (c.min(2)>165).sum()<6:bad.append(j)
 if j:diff.append(np.abs(img.astype('i')-last).mean())
 last=img;j+=1
print('frames',j,'captions',len(indices),'missing?',bad,'blank',black[:10],'seams',diff[899],diff[2849],'max diff',max(diff),np.argmax(diff))
sheet.save('/tmp/bfinal.jpg',quality=94);caps.save('/tmp/bcaptions.png');assert p.wait()==0 and j==5130 and not black
