from kokoro_onnx import Kokoro
import soundfile as sf,sys
p=sys.argv[1]
k=Kokoro(p+'/voice/model.onnx',p+'/voices.npz')
for i,line in enumerate(['My last dollar.','Your last bag.','Seriously?','I don’t even have my chips yet.','And you want a tip?','Fine. Here’s a tip.','Do your job!','Oh. Thanks.']):
 a,r=k.create(line,voice='kit',speed=1.07,lang='en-us')
 print(i,len(a)/r)
 sf.write('/tmp/v%d.wav'%i,a,r)
