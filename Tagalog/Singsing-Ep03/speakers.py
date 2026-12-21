# 1-based story lines. Empty means narration, not an on-screen character.
speakers={
'G':[2,3,9,10,11,15,16,17,18,19,30,44,45,46,48,49,55,67,68,69,70,71,72,85,86,91,92,93,94,96,102,103,112],
'A':[7,8],'S':[13,14,20,54,56,58,89,90],'M':[23,65,66,74],
'D':[26,27,31,33,47,73,83,84],'L':[37,38,39,40,41,79],
'J':[101,104,105,106,108],'I':[111,113,114]}
byline={i:k for k,l in speakers.items() for i in l}
assert len(byline)==sum(map(len,speakers.values()))
if __name__=='__main__':
 import json
 from pathlib import Path
 # Input: reviewed, time-aligned speech sounds in seconds, using dry recording.
 # Each segment is [line, start, end, phone, intensity].
 import sys
 n=int(sys.argv[1]);frames=[None]*n
 for line,a,b,c,amp in json.load(open(sys.argv[2])):
  if line not in byline:continue
  c=c.lower()
  pose='mbp' if c in ('m','b','p') else 'fv' if c in ('f','v') else c if c in ('a','e','i','o','u','rest') else 'cons'
  lo=max(0,round(a*24)-(pose=='mbp'));hi=min(n,round(b*24))
  for i in range(lo,hi):
   frames[i]=[byline[line],pose,pose,0,min(1,max(0,amp))]
 for j in range(1,n-1):
  x,y=frames[j-1:j+1]
  if x and y and x[0]==y[0] and x[1]!=y[1] and 'mbp' not in (x[1],y[1]):
   x[2:4]=[y[1],.23];y[1:4]=[x[1],y[2],.77]
 Path('visemes.json').write_text(json.dumps(frames))
