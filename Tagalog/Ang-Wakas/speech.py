from pathlib import Path
src=Path('../Singsing-Ep03/sync.py').read_text()
for ep,folder in enumerate(['04-Singsing','Singsing-Ep02'],1):
 exec(src[:src.index('L=[')].replace('from speakers import byline','').replace("'voice.mp3'","'../"+folder+"/voice.mp3'"))
 exec(src[src.index('def phones'):src.index("with open('final-shots")])
 if ep==1:
  lines=[x.strip().split(' ',1) for x in open('../04-Singsing/cues.txt')]
  ranges={'S':[(48,50),(84,87),(114,117),(161,163),(199,201),(230,231),(241,243),(246,247),(248,251)],'G':[(100,104),(180,188),(243,246),(247,248),(251,252),(295,303)],'M':[(26,30)],'J':[(212,222)],'F':[(267,273)]}
 else:
  lines=[[x.split()[0],x.strip().split('|')[1]] for x in open('../Singsing-Ep02/timeline.txt')][:-1]
  ranges={'G':[(24,27),(113,117.5),(121,123),(130,152),(176,180),(191,193),(267,271)],'S':[(13,18),(107,110),(117.5,121),(127,130)],'M':[(159,167)],'D':[(199,203)],'A':[(216,220),(254,261)],'B':[(240,243)]}
 n=int(len(audio)/16000*24)+25;frames=[None]*n
 for (a1,txt),(b1,_) in zip(lines,lines[1:]+[[n/24,'']]):
  start=float(a1);end=float(b1)
  who=next((k for k in ranges for a2,b2 in ranges[k] if a2<=start<b2),None)
  if not who:continue
  i=1;byline={1:who};cut=round(start*24);stop=round(end*24)
  l=round(start*100);r=min(len(power),round(end*100))
  valid=np.where(power[l:r]>-44)[0]
  if len(valid):r=min(r,l+valid[-1]+6)
  exec(src[src.index('  q,ct='):src.index(' print(n/24')].replace('\n  ','\n').lstrip())
 exec(src[src.index('for a,b in zip(frames'):src.index("P('visemes.json')")])
 P(f'lip{ep}.json').write_text(json.dumps(frames))
