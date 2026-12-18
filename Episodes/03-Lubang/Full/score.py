"""Adapt the desk cut's original score for the action and camera timing."""
from pathlib import Path
import subprocess
src=Path('../mix.py').read_text().replace('from shots import starts','').replace('../../Cutout','../../../Cutout')
src=src[:src.index('for a in starts')] + src[src.index('for a in (5.47'):]
src=src.replace('15.41,16.7','13.05,15.05').replace('5.47,12.57,18.35,22.76,23.66,25.12,36.29,38.24','5.47,12.57,22.75,23.71,26.19,35.07,36.29,38.24')
src=src.replace('20.79,motor','20.99,motor').replace('20.85,2.22','21.04,2.22').replace("read('Narration.wav')","read('../Narration.wav')").replace('/tmp/dialogue.wav','/tmp/island-dialogue.wav')
src=src.replace('bed=(music+fx)', '''
for a in [.55,.81,1.04,1.36,27.37,27.69,28.01,28.33]:
 noise(a,.158,.017,2156);noise(a,.192,.014,483)
for a in [18.2,18.94,23.33,24.26,31.8,32.04,32.31,32.6,32.87,33.11,33.36,33.62,33.86,34.13]:
 tone(a,142,.048,.151,82,6);noise(a,.17,.02,629)
for a in [9.75,10.3,11.36,21.14,22.67,24.23,31.31,40.27,41.68,42.95]:
 noise(a,2.21,.008,1683,.36,True);noise(a+.1,1.46,.011,423,-.34,True)
for a in [9.88,10.46,11.22,11.51]:
 tone(a,486,.013,.314,768,4,pan=.38,attack=.013)
for a in [15.46,17.35,23.71,24.39,35.06,39.82]:
 noise(a,.138,.018,1621,.36)
tone(17.54,1491,.008,.49,530,4)
bed=(music+fx)''')
exec(src)
subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/island-dialogue.wav','-af','loudnorm=I=-15:TP=-1.7:LRA=8','-ar','48000','Mix.wav'],check=True)
