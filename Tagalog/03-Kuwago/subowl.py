a=[l.strip().split(' ',1) for l in open('owl.txt')]
def stamp(t):
 t=round(float(t)*1000);return f'00:{t//60000:02}:{t//1000%60:02},{t%1000:03}'
with open('Kuwago.srt','w') as f:
 for j,((x,m),(y,_)) in enumerate(zip(a,a[1:])):print(j+1,stamp(x)+' --> '+stamp(y),m,'',sep='\n',file=f)
import numpy as np
from scipy.io.wavfile import write,read
from scipy.signal import butter,sosfilt
from PIL import ImageFont
import re
font=ImageFont.truetype('/usr/share/fonts/truetype/open-sans/OpenSans-ExtraBold.ttf',71)
def subtime(t):return t[1:].replace(',','.')[:-1]
with open('Kuwago.ass','w') as f:
 print("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Gold,Open Sans Extrabold,94,&H0000DFFF,&H0000DFFF,&H00170F09,&H80060609,-1,0,0,0,100,100,0,0,1,7,4,2,65,84,369,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text""",file=f)
 for block in open('Kuwago.srt').read().strip().split('\n\n'):
  num,tm,msg=block.splitlines();a,b=map(subtime,tm.split(' --> '));msg=msg.upper().replace("'",'’')
  if font.getlength(msg)>817:
   words=msg.split();pairs=[(' '.join(words[:i]),' '.join(words[i:])) for i in range(1,len(words))]
   msg=r'\N'.join(min(pairs,key=lambda ab:max(map(font.getlength,ab))))
  print('Dialogue: 0,'+a+','+b+',Gold,,0,0,0,,{\\fscx94\\fscy94\\t(0,75,\\fscx100\\fscy100)}'+msg,file=f)
