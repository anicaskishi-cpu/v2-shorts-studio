import json
vals=json.load(open('speech.json'))
def expression(t,i,emo):
 m=vals[min(round(30*t),2710)]
 blink=(t+i*.32)%3.57<.09
 if i==3:
  if t<6.6:e='Startled';m='oh'
  elif t<9.33:e='Startled'
  elif t<10.99:e='Worried'
  elif t<15.8:e='Suspicious';m='rest'
  elif t<18.55:e='Startled' if t<16.58 else 'Suspicious'
  elif t<84.1:e=emo;m='rest'
  elif t<86.48:e='Ready'
  elif t<89.99:e='Smug' if t<88.1 else 'Smile'
  else:e='Laugh';m='ah'
 else:
  if 12.03<t<15.8:e='Smile' if t<13.43 else 'Ready'
  elif 66.18<t<72.36 or 79.42<t<84.08:e='Focus' if t<69 else 'Ready'
  elif t>89.05:e='Laugh';m='ah'
  else:e=emo;m='rest'
 if blink:e='Blink'
 return e+'_'+m
