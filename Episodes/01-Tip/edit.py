from pathlib import Path
from subprocess import run
import numpy as np,soundfile as sf
root=Path('../../Cutout')
a,sr=sf.read(root/'audio/Foley.wav')
b,_=sf.read(root/'audio/Score.wav')
bed=.73*a+.66*b
sf.write('Music-FX.wav',np.tanh(bed),sr)
v=np.zeros_like(bed)
if Path("English-guide.wav").exists():
 v,sr=sf.read("English-guide.wav")
else:
 for i,t in enumerate([.04,1.21,3.14,4.14,5.99,7.82,9.68,12.03]):
  d,r=sf.read('/tmp/v%d.wav'%i)
  d=np.interp(np.arange(0,len(d),r/sr),np.arange(len(d)),d)
  d=np.tanh(d*.167/np.mean(d*d)**.5)
  k=int(t*sr)
  v[k:k+len(d)]+=d[:,None]
sf.write('English-guide.wav',v,sr)
sf.write('/tmp/mix-ep.wav',.94*np.tanh(v+bed),sr)
cues=[
(4,112,'Huling barya ko.','My last dollar.'),
(121,240,'Huling pack mo.','Your last bag.'),
(306,397,'Seryoso?','Seriously?'),
(408,487,'Wala pa nga','I don’t even'),
(487,574,'’yung chips ko…','have my chips yet.'),
(595,652,'Hihingi ka','And you want'),
(652,724,'ng TIP?','a TIP?'),
(781,825,'Sige.','Fine.'),
(825,915,'Eto tip ko.','Here’s a tip.'),
(959,1077,'MAGTRABAHO KA!','DO YOUR JOB!'),
(1200,1296,'Ay. Salamat.','Oh. Thanks.')]
def at(x):return f'0:00:{x//100:02}.{x%100:02}'
def sub(x):return '0'+at(x).replace('.',',')+'0'
def ff(*args):run(['ffmpeg','-loglevel','error','-y',*args],check=True)
base=str(root/'CleanPicture.mp4')
ff('-i',base,'-i','Music-FX.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','faststart','Record.mp4')
for lang,field,track in [('Taglish',2,'Music-FX.wav'),('English',3,'/tmp/mix-ep.wav')]:
 h=(root/'source/captions.ass').read_text().split('Dialogue:')[0]
 out=''
 for i,c in enumerate(cues):
  x,y=c[:2];txt=c[field]
  fs=min(116,int(1310/len(txt)))
  tag=r'{\pos(511,1350)\fs'+str(fs)+r'\fscx93\fscy93\t(0,85,\fscx100\fscy100)}'
  if i in [2,6,9]:tag+=r'{\1c&H54DEFF&}'
  h+=f'Dialogue: 0,{at(x)},{at(y)},Pop,,0,0,0,,{tag}{txt}\n'
  out+=f'{i+1}\n{sub(x)} --> {sub(y)}\n{txt}\n\n'
 Path(lang+'.ass').write_text(h)
 Path(lang+'.srt').write_text(out)
 ff('-i',base,'-i',track,'-map','0:v','-map','1:a','-vf','ass='+lang+'.ass','-c:v','libx264','-threads','4','-preset','veryfast','-crf','19','-c:a','aac','-b:a','192k','-movflags','faststart',lang+'.mp4')
