import json
vals=json.load(open('speech.json'))
def cast(t,i):
 if i==3:
  if 6.73<t<9.36:return 'Startled'
  if 9.45<t<12.24:return 'Worried'
  if 18.79<t<20.38 or 50.52<t<55.29:return 'Suspicious' if t<52.9 else 'Worried'
  if 84.23<t<86.14:return 'Ready'
  if 86.14<=t<88.46:return 'Smug' if t<87.35 else 'Smile'
  if 91.39<t<93.21:return 'Ready'
  if 99.23<t<100.39:return 'Smile'
 if i==5:
  if 12.36<t<14.42:return 'Smile'
  if 14.44<t<16.74:return 'Smug'
  if 16.8<t<18.6:return 'Ready'
  if 75.16<t<76.67:return 'Smug'
  if 88.81<t<91.29:return 'Ready' if t<90.36 else 'Smug'
  if 93.23<t<97.69:return 'Ready' if t<96.3 else 'Smile'
  if 97.8<t<100.39:return 'Smile'
 return ''
def expression(t,i,emo):
 e=cast(t,i)
 blink=(t+i*.32)%3.57<.083
 if e:
  m=vals[round(t*30)]
  if 99.21<t<100.37 and m in ('open','ah'):m='cheer'
  return ('Blink' if blink else e)+'_'+m
 if blink:return 'Blink_rest'
 if i==3:
  if 3.65<t<6.7:return 'Startled_oh' if t<5.92 else 'Startled_small'
  if 12.34<t<18.7:return 'Worried_rest' if t<15.5 else 'Suspicious_rest'
  if 88.44<t<99.18:return 'Smile_rest' if t<93.3 else 'Ready_rest'
 if i==5:
  if 6<t<12.36:return 'Ready_rest' if t<9.6 else 'Smug_rest'
  if 84<t<87.35:return 'SideEye_rest'
  if 87.35<t<88.81:return 'Laugh_ah'
 if emo=='say':return 'Ready_rest'
 if emo in ('Laugh','Smile','Focus','Worried','Delighted','Panic'):return ('Startled' if emo=='Panic' else emo)+('_ah' if emo=='Laugh' else '_rest')
 return 'Ready_rest'
