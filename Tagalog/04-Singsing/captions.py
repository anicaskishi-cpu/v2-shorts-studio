import textwrap
c=[l.strip().split(' ',1) for l in open('cues.txt')]
def ts(t):
 m,s=divmod(round(float(t)*1000),60000)
 return f'00:{m:02}:{s//1000:02},{s%1000:03}'
with open('Singsing.srt','w') as f:
 for i,((a,l),(b,_)) in enumerate(zip(c,c[1:]+[('309.89','')]),1):
  assert float(a)<float(b)
  print(i,ts(a)+' --> '+ts(b),textwrap.fill(l,28),'',sep='\n',file=f)
