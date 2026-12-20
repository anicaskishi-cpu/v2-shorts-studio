"""Compare decoded burned-in yellow glyphs to the corresponding expected subtitle bitmap."""
import subprocess as sp, numpy as np,sys
def frames(cmd):
 p=sp.Popen(['ffmpeg','-v','error','-threads','2',*cmd,'-threads','1','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
 while True:
  data=p.stdout.read(540*160*3)
  if not data:break
  a=np.frombuffer(data,'uint8').reshape(160,540,3)
  yield (a[:,:,0]>183)&(a[:,:,1]>140)&(a[:,:,2]<92)
 assert p.wait()==0
crop='crop=1080:320:0:1260,scale=540:160'
masks=list(frames(['-f','lavfi','-i','color=black:s=1080x1920:r=30:d=92','-vf','select=not(mod(n\\,15)),ass=Niyog.ass,'+crop,'-fps_mode','passthrough']))
for file in sys.argv[1:]:
 offset=int(file.split('-')[-1].split('.')[0])//15 if 'segments/' in file else 0
 score=[]
 for i,a in enumerate(frames(['-i',file,'-vf','select=not(mod(n\\,15)),'+crop,'-fps_mode','passthrough'])):
  b=masks[i+offset]
  if b.sum()>100:score.append((float((a&b).sum()/b.sum()),(i+offset)/2))
 print(file,len(score),sorted(score)[:3],flush=True)
 assert min(score)[0]>.72
