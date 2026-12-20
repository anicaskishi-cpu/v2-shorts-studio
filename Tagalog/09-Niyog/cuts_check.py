import glob,subprocess as sp,numpy as np,json
from PIL import Image
j=json.load(open('reference/camera-keys-v07.json'))
last=[int(k['frame'])-1 for k in j['objects'][0]['keys'] if k['interpolation']=='CONSTANT']
frames=[q for a,z in zip([0]+[i+1 for i in last],last) for q in (a,(a+z)//2,z)]
def scan():
 for f in sorted(glob.glob('segments/1080-*.mp4')):
  n=int(f[-8:-4]);loc=[i-n for i in frames if 0<=i-n<300]
  if not loc:continue
  sel='+'.join('eq(n\\,%d)'%i for i in loc)
  raw=sp.check_output(['ffmpeg','-v','error','-threads','2','-i',f,'-vf','select='+sel+',scale=108:192','-fps_mode','passthrough','-pix_fmt','rgb24','-threads','1','-f','rawvideo','-'])
  yield np.frombuffer(raw,np.uint8).reshape(len(loc),192,108,3)
a=np.concatenate(list(scan()))
for i in range(0,len(a),36):
 q=a[i:i+36];pad=(-len(q))%9
 sheet=np.pad(q,((0,pad),(0,0),(0,0),(0,0))).reshape(-1,9,192,108,3).transpose(0,2,1,3,4).reshape(-1,972,3)
 Image.fromarray(sheet).save('tests/cuts%d.jpg'%(i//36),quality=92)
