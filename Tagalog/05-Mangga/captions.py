import textwrap
a=[(float(r.split()[0]),r.strip().split(' ',1)[1]) for r in open('lines.txt')]+[(99.97,'')]
def ts(t):
 m,s=divmod(round(t*100),6000);return f'0:{m:02}:{s//100:02}.{s%100:02}'
def st(t):return '0'+ts(t).replace('.',',')+'0'
f=open('Mangga.ass','w');s=open('Mangga.srt','w')
f.writelines(open('../01-Saging/Gold.ass').readlines()[:11])
def cue(t,u,text,style):
 print('Dialogue: 0,'+ts(t)+','+ts(u)+',Gold,,0,0,0,,{'+style+'}'+text,file=f)
for i,((t,r),(u,_)) in enumerate(zip(a,a[1:]),1):
 words=r.upper().split();w=[r.upper()]
 if len(r)>15 and len(words)>1:w=min([[' '.join(words[:j]),' '.join(words[j:])] for j in range(1,len(words))],key=lambda pair:max(map(len,pair)))
 size=min(93,int(1540/max(map(len,w))))
 cue(t,u,r'\N'.join(w),r'\fs'+str(size)+r'\fscx95\fscy95\t(0,90,\fscx100\fscy100)')
 print(i,st(t)+' --> '+st(u),r,'',sep='\n',file=s)
def banner(t,u,title,color,y=263,size=69):
 cue(t,u,title,rf'\an5\move(540,{y-65},540,{y},0,175)\bord16\shad0\3c&H{color}&\1c&HFFFFFF&\fs{size}\fad(95,110)\fscx88\fscy88\t(0,163,\fscx100\fscy100)')
banner(23.9,27.93,'FRUIT FLY','213E16')
banner(30.66,34.86,'OVIPOSITOR','223472')
banner(92.23,94.14,'ANO ANG TANONG MO?','17352C',248,64)
banner(94.14,98.49,'+ FOLLOW   TAIZN CLIPS','BD5816',251,66)
banner(98.49,99.97,'TAIZN CLIPS','1D5718',435,88)
