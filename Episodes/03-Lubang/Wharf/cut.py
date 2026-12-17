from pathlib import Path
import re
exec(Path('../../../Cutout/source/sound.py').read_text().split('# Soft bass')[0].replace('T=13','T=8'))
a=Path('../Lubang.ass').read_text()
sub=a.split('Dialogue:')[0]
plain=''
def stamp(t):return f'0:00:{t//100:02d}.{t%100:02d}'
def st(t):return '0'+stamp(t).replace('.',',')+'0'
for i,line in enumerate([l for l in a.splitlines() if l.startswith('Dialogue:') and 21.27<float(l.split(',')[1][-5:])<25]):
 x,y=[round(float(v[-5:])*100)-1816 for v in line.split(',')[1:3]]
 rec=line.split(',');rec[1]=stamp(x);rec[2]=stamp(y)
 sub+=','.join(rec)+'\n'
 plain+=f'{i+1}\n{st(x)} --> {st(y)}\n{line.split("}")[-1]}\n\n'
Path('Wharf.ass').write_text(sub)
Path('Wharf.srt').write_text(plain)
r,v=wavfile.read('../Narration.wav')
_,bed=wavfile.read('../Atmosphere.wav')
take=v[round(21.285*r):round(25.08*r)]/32768
add(speech,3.125,take)
fx[round(1.84*r):]=bed[20*r:20*r+len(fx[round(1.84*r):])]/32768
fx[round(1.84*r):round(1.84*r)+24000]*=np.linspace(0,1,24000)[:,None]
for j in range(6):
 noise(j*1.26,2.2,.012,1220,.4*(-1)**j,True)
 noise(j*1.26+.31,1.41,.007,4110,-.4*(-1)**j,True)
for t in (.12,.38,1.7,2.08):
 tone(t,620,.014,.39,869,3,attack=.029)
 noise(t,.47,.016,291)
for t in (2.18,3.42,4.35,5.01,6.01,6.91):noise(t,.39,.022,1570,.34,True)
for t in (2.93,5.17,6.12,7.57):
 tone(t,116,.059,.166,48);noise(t,.127,.046,541)
for t in (5.61,5.687,6.35,6.93):noise(t,.153,.028,4210)
for j in range(3):
 tone(.08+.18*j,[146,220,292][j],.026,2.8,b=2.1,attack=.21)
 tone(6.92+.09*j,[165,247,330][j],.021,1.25,b=2,attack=.09)
audio=(speech+fx)*1.41
audio[:4800]*=np.linspace(0,1,4800)[:,None]
audio[-12480:]*=np.linspace(1,0,12480)[:,None]
wavfile.write('Sound.wav',sr,(audio*32765).clip(-32200,32200).astype('int16'))
