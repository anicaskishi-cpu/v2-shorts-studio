from pathlib import Path
head=Path('../../Cutout/source/captions.ass').read_text().split('Dialogue:')[0].replace('1,9,7','1,9,5')
lines="""0 This soldier
97 kept fighting
190 *World War II
286 for almost
356 *30 years
456 after it ended.
546 In 1944,
704 a Japanese
778 soldier named
886 *Hiroo Onoda
979 was sent to
1048 a small island
1144 *in the Philippines.
1256 His orders
1322 were simple.
1409 *Never surrender.
1537 And stay alive.
1672 But when Japan
1770 surrendered
1849 *in 1945,
1976 he refused
2040 to believe it.
2128 Even when
2182 planes dropped
2271 *leaflets
2326 announcing
2394 the war
2440 was over,
2504 he thought
2567 it was
2601 *an enemy trick.
2704 So he stayed
2790 hidden
2828 in the jungle
2904 *for decades.
3023 Until 1974,
3182 when his former
3271 commanding
3357 officer
3424 finally came
3514 to the island
3632 and personally
3767 ordered him
3866 *to stop fighting.
3985 World War II
4128 had ended…
4222 *29 years
4344 *earlier.
4486 END"""
pairs=[s.split(' ',1) for s in lines.splitlines()]
def tm(k):return f'0:00:{k//100:02d}.{k%100:02d}'
def sm(k):return '0'+tm(k).replace('.',',')+'0'
sub=''
def add(a,b,tag,msg):
 global head
 head+=f'Dialogue: 0,{tm(a)},{tm(b)},Pop,,0,0,0,,{{{tag}}}{msg}\n'
for i,((a,msg),(b,_)) in enumerate(zip(pairs,pairs[1:])):
 a,b=int(a),int(b)
 hot=msg.startswith('*');msg=msg.strip('*')
 color=r'\1c&H6097FF&' if hot else ''
 size=min(110,int(1470/(len(msg)+1)))
 tag=fr'\pos(508,1310)\fs{size}\fscx87\fscy87\t(0,74,\fscx103\fscy103)\t(74,128,\fscx100\fscy100)'
 add(a,b,tag+color,msg)
 sub+=f'{i+1}\n{sm(a)} --> {sm(b)}\n{msg}\n\n'
for a,b,place in [(1007,1246,'L U B A N G   •   1 9 4 4'),(3040,3259,'L U B A N G   •   1 9 7 4')]:
 add(a,b,r'\move(540,222,540,261,0,220)\fad(129,159)\fs49\bord6\shad2',place)
for j,year in enumerate([1945,1947,1950,1953,1956,1959,1962,1965,1968,1971,1973]):
 add(2868+j*13,2881+j*13,r'\fs146\pos(534,384)\bord7\shad6',year)
add(4243,4486,r'\move(525,276,525,302,0,271)\fad(155,213)\fs81\bord6\shad3','1945   –   1974')
Path('Lubang.srt').write_text(sub)
Path('Lubang.ass').write_text(head)
