import re
f=open('film.ass','w')
print("""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Talk,Open Sans ExtraBold,43,&H004BE3FF,&H00000000,&H0017101E,&H80100A14,-1,0,0,0,100,100,0,0,1,3,1,2,32,32,48,1
Style: Note,Open Sans,26,&H00E5F6FF,&H00000000,&H0017101E,&H99100A14,-1,0,0,0,100,100,1,0,3,9,0,7,44,44,38,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text""",file=f)
for b in open('Mama.srt').read().strip().split('\n\n'):
 n,t,txt=b.splitlines()
 a,z=t.replace(',','.').split(' --> ')
 print(f'Dialogue: 0,{a[1:-1]},{z[1:-1]},Talk,,0,0,0,,{txt}',file=f)
for a,z,m in [('0:00:01','0:00:06','MAMA, MAY ORAS NA AKO…'),('0:00:09','0:00:13','20 TAON ANG NAKARAAN'),('0:02:19','0:02:21','12:00 NN'),('0:02:22','0:02:24','4:00 PM'),('0:06:09','0:06:13','27 MISSED CALLS'),('0:07:09','0:07:14','VOICE RECORDER   •   MAMA'),('0:07:58','0:08:04','PAMASAHE NATIN SA BAGUIO')]:
 print('Dialogue: 1,'+a+'.00,'+z+r'.00,Note,,0,0,0,,{\fad(300,300)}'+m,file=f)
