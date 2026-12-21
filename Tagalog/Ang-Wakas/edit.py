import re,json,textwrap,subprocess as sp
from pathlib import Path as P
D=['04-Singsing','Singsing-Ep02','Singsing-Ep03']
edits=[(1,0,257.25),(2,9.08,29.42),(1,257.25,273.29),(1,295.45,302.96),(2,29.42,271.26),(3,5.93,248.625)]
cuts=[];pos=0;sub=[]
def ts(t):
 m,u=divmod(round(t*1000),60000)
 return f'00:{m:02}:{u//1000:02},{u%1000:03}'
for ep,a,b in edits:
 lo,hi=round(a*24),round(b*24);a=lo/24;b=hi/24
 cuts.append([ep,lo,hi,pos]);print(ep,ts(pos/24),a,b)
 path=P('..')/D[ep-1]/['Singsing.srt','Gabriel.srt','Final.srt'][ep-1]
 for cue in re.split(r'\n\s*\n',path.read_text().strip()):
  lines=cue.splitlines()
  start,end=[int(m)*60+int(s)+int(ms)/1000 for m,s,ms in re.findall(r'00:(\d+):(\d+),(\d+)',lines[1])]
  v=' '.join(lines[2:])
  if min(b,end)-max(a,start)<.24 or v.lower().startswith('itutuloy'):continue
  sub.append((pos/24+max(start,a)-a,pos/24+min(end,b)-a,v))
 pos+=hi-lo
print(pos,ts(pos/24))
P('cuts.json').write_text(json.dumps(cuts))
with open('Ang-Wakas.srt','w') as out:
 for i,(a,b,v) in enumerate(sub,1):
  print(i,ts(a)+' --> '+ts(b),textwrap.fill(v,49,break_on_hyphens=False),'',sep='\n',file=out)
args=['ffmpeg','-y','-v','error'];filters=[]
for j,(e,l,r,_) in enumerate(cuts):
 args+=['-i','../'+D[e-1]+'/voice.mp3']
 dur=(r-l)/24
 filters.append(f'[{j}:a]aresample=48000,atrim=start_sample={l*2000}:end_sample={r*2000},asetpts=PTS-STARTPTS,apad=whole_len={(r-l)*2000},afade=t=in:d=0.012,afade=t=out:st={dur-.03}:d=0.03,volume={[5,10,9][e-1]}dB[v{j}]')
args+=['-i','../Singsing-Ep03/instrumental.m4a']
filters.append(''.join('[v%d]'%i for i in range(6))+'concat=n=6:v=0:a=1,pan=stereo|c0=c0|c1=c0[vo]')
filters.append(f'[6:a]aresample=48000,atrim=start=1.93:end=280.8,asetpts=PTS-STARTPTS,asplit=3[m1][m2][m3]')
filters.append(f'[m1][m2]acrossfade=d=3:c1=qsin:c2=qsin[x];[x][m3]acrossfade=d=3:c1=qsin:c2=qsin,atrim=end={pos/24},volume=-14.5dB,afade=t=in:d=0.45,afade=t=out:st={pos/24-4}:d=4[bg]')
filters.append('[vo][bg]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.81:level=0:latency=1')
sp.run(args+['-filter_complex',';'.join(filters),'-c:a','aac','-b:a','224k','/dev/shm/wide/Mix.m4a'],check=True)
