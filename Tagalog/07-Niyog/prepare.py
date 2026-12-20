import json
from speech import expression
s=set()
for j in range(2760):
 for i in (3,5):
  e=expression(j/30,i,'Ready')
  for a in range(-3,4):s.add(f'{a}_{i}{e}')
for e in ['Focus','Smile','Ready','Blink','SideEye','Smug','Suspicious','Worried','Startled','Delighted']:
 for a in range(-3,4):
  for i in (3,5):s.add(f'{a}_{i}{e}_rest')
json.dump(sorted(s),open('poses.json','w'))
