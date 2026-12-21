import numpy as np,subprocess as sp,json
from PIL import Image
f='Sungay-Bean15.mp4'
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
print(v['width'],v['height'],v['nb_frames'],v['duration'],a['duration'])
assert (v['width'],v['height'],int(v['nb_frames']))==(1080,1920,900) and abs(float(v['duration'])-float(a['duration']))<.025
p=sp.Popen(['ffmpeg','-v','error','-i',f,'-vf','scale=180:320','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=-1)
ts=[17,93,194,240,299,393,516,579,703,778,847]
ii=[342,347,350,351,352,353,354,355,356,357,358,359,361,365,377,420]
sheet=Image.new('RGB',(720,960));hits=Image.new('RGB',(720,1280))
for n in range(900):
 data=p.stdout.read(180*320*3);im=Image.frombytes('RGB',(180,320),data);assert np.array(im).max()>80
 if n in ts:
  j=ts.index(n);sheet.paste(im,(180*(j%4),320*(j//4)))
 if n in ii:
  j=ii.index(n);hits.paste(im,(180*(j%4),320*(j//4)))
sheet.paste(im,(540,640));sheet.save('/tmp/testsub.jpg',quality=95);hits.save('/tmp/testhits.jpg',quality=95);assert p.wait()==0
