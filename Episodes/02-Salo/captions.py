from pathlib import Path
head=Path('../../Cutout/source/captions.ass').read_text().split('Dialogue:')[0]
lines=[
(0,65,'Pag nasalo',0),(65,123,'mo ’to,',0),(123,201,'LIBRE!',1),
(240,281,'Si Nico,',0),(281,333,'MVP.',1),(336,398,'Nag-warm-up',0),(398,444,'pa!',0),
(475,523,'Pasa',0),(523,595,'ni Maya…',1),
(639,699,'Talon',0),(699,764,'ni Nico…',1),
(855,902,'AGAW',0),(902,977,'NI LOLA!',1),
(1093,1148,'Wala bang',0),(1148,1204,'kape?',1)]
def ts(k):return f'0:00:{k//100:02d}.{k%100:02d}'
def st(k):return '0'+ts(k).replace('.',',')+'0'
srt=''
for x,(a,b,msg,bright) in enumerate(lines):
 size=min(132,int(1430/len(msg)))
 color=r'{\1c&H52E3FF&}' if bright else ''
 h=1375 if a<639 or a>780 else 1420
 tag=fr'{{\pos(512,{h})\fs{size}\fscx82\fscy82\t(0,75,\fscx105\fscy105)\t(75,133,\fscx100\fscy100)}}'
 head+=f'Dialogue: 0,{ts(a)},{ts(b)},Pop,,0,0,0,,{tag}{color}{msg}\n'
 srt+=f'{x+1}\n{st(a)} --> {st(b)}\n{msg}\n\n'
Path('Timing.ass').write_text(head)
Path('Timing.srt').write_text(srt)
