import sys,subprocess as sp,numpy as np
from scipy.io.wavfile import write
R=48000
pauses=[(1.17,.26),(3.27,.25),(6.80,.80),(14.78,.47),(16.86,.59),(18.4,.35),(20.28,.51),(23.98,.54),(26.09,.64),(30.41,.37),(32.76,.50),(36.4,.30),(43.15,.32),(45.35,.25),(47.49,.64),(50.33,.43)]
cuts=[(t-d+.081,t-.079) for t,d in pauses]
speed=(52.91-sum(b-a for a,b in cuts))/44.60
def T(t):return (t-sum(max(0,min(t,b)-a) for a,b in cuts))/speed
if __name__=='__main__':
 y=np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar',str(R),'-f','f32le','-']),'<f4')
 audio=[]
 for a,b in zip([0]+[j for i,j in cuts],[i for i,j in cuts]+[52.91]):
  z=y[round(R*a):round(R*b)].copy()
  z[:240]*=np.linspace(0,1,240);z[-240:]*=np.linspace(1,0,240);audio.extend(z)
 write('/tmp/trim.wav',R,np.array(audio))
 sp.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/trim.wav','-af',f'atempo={speed},apad','-t','45','Narration.wav'],check=True)
 print(speed,[round(T(t),2) for t in [0,3.27,6.8,8.46,11.7,14.78,16.86,18.4,20.28,23.98,26.09,30.41,32.76,36.4,39,41.19,43.15,45.35,47.49,50.33]])
