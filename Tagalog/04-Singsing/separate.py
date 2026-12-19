# UVR-MDX-NET-Inst_HQ_3, 44.1 kHz interleaved stereo float input/output
import numpy as np, onnxruntime as ort,sys
from scipy.signal import stft,istft
o=ort.SessionOptions();o.intra_op_num_threads=4
s=ort.InferenceSession(sys.argv[1],sess_options=o,providers=['CPUExecutionProvider'])
x=np.fromfile(sys.argv[2],np.float32).reshape(-1,2).T
N=x.shape[1]; L=255*1024; pad=32768; step=L-2*pad
x=np.pad(x,((0,0),(pad,L)),mode='reflect')
w=np.ones(L,np.float32);w[:2*pad]=np.linspace(0,1,2*pad);w[-2*pad:]=w[:2*pad][::-1]
out=np.zeros_like(x);weight=np.zeros(x.shape[1],np.float32)
for i in range(0,N,step):
 z=stft(x[:,i:i+L],nperseg=6144,noverlap=5120)[2][:,:3072]*3072
 a=np.stack([z.real,z.imag],axis=1).reshape(1,4,3072,256).copy()
 a[:,:,:3]=0
 y=s.run(None,{'input':a})[0][0]
 z=np.pad(y[::2]+1j*y[1::2],((0,0),(0,1),(0,0)))
 r=istft(z,nperseg=6144,noverlap=5120)[1]*(1.022/3072)
 out[:,i:i+L]+=r*w;weight[i:i+L]+=w
 if i//step%10==0: print(round(i/44100),flush=True)
 if i//step==6:out[:,pad:pad+25*44100].T.copy().tofile('/tmp/test.raw')
(out[:,pad:N+pad]/weight[pad:N+pad]).T.copy().tofile(sys.argv[3])
