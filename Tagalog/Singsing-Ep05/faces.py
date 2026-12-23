exec(open('../Mama/tex.py').read().split('for name in')[0])
for name in ['Jun','Rafi','Bea','Maya','Tala','Ben','Nico','Kiko','Sol']:
 d=json.loads((p/(name+'.json')).read_text())
 for key,expr in json.loads((p/'expressions.json').read_text()).items():
  if key not in ['Ready','Smile','Delighted','Worried','Cry','Blink','SideEye','Grit','Panic','Round','Focus','Startled','Laugh','Sigh']:continue
  parts=re.findall('<path[^>]*?/>',expr)
  cleaned=''
  for item in parts:
   x,y=map(float,re.search(' d="M([^ ,]+),([^ ]+)',item).groups())
   if y>=60 and abs(x)<190:continue
   cleaned+=item
  good=key in ['Smile','Ready','Laugh','Delighted']
  sad=key in ['Worried','Cry','Sigh','Panic']
  for j,(w,h) in enumerate([(58,0),(49,16),(73,45),(30,41),(78,24)]):
   if j==0:
    m='<path d="M-59 119 Q0 %d 59 119" fill="none" stroke="#23182a" stroke-width="17" stroke-linecap="round"/>'%(173 if good else 74 if sad else 119)
   else:
    m=f'<ellipse cx="0" cy="120" rx="{w}" ry="{h}" fill="#331923"/><ellipse cx="0" cy="{120+h*.48}" rx="{w*.58}" ry="{h*.27}" fill="#cc6861"/>'
    if j in (2,4):m+=f'<ellipse cx="0" cy="{120-h*.56}" rx="{w*.64}" ry="{h*.25}" fill="#fff2de"/>'
   save('/dev/shm/ep5/'+name+key+str(j),d['head']+cleaned+m,'-650 -700 1300 1300')
