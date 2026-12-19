"""Arrange instrumental (raw float32 stereo 44100 Hz) to Episode 1."""
import sys, numpy as np
from scipy.io.wavfile import write
sr=44100
x=np.memmap(sys.argv[1],'f','r').reshape(-1,2)
v=np.fromfile('/tmp/gabriel.f32','f')
# Keep the original opening, let the first break land at the hotel.
# Reprise starts under the wall scene and brings the crescendo back for the CEO.
n=len(v)
bed=np.zeros((n,2),'f')
def cue(start,end,source,attack,release):
 a,b,s=[round(t*sr) for t in (start,end,source)]
 y=x[s:s+b-a].copy()
 for z,secs in [(y,attack),(y[::-1],release)]:
  k=round(secs*sr)
  z[:k]*=np.sin(np.linspace(0,np.pi/2,k))[:,None]**2
 bed[a:b]+=y
cue(0,155,0,.08,3)
cue(153,n/sr,44,3,3.2)
write('/tmp/Singsing-score.wav',sr,bed)
write('/tmp/episode.wav',sr,bed+v[:,None])
