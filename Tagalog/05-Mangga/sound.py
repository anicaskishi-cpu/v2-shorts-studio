from scipy.io.wavfile import read,write
from scipy.signal import butter,sosfilt
import numpy as np,subprocess
sr,farm=read('../01-Saging/Farm.wav')
def n(t):return round(t*sr)
rng=np.random.default_rng(6)
music=np.r_[farm,farm[n(11):n(26)]].astype(float)
def add(start,dur,func,level):
 a=n(start);length=min(n(dur),len(music)-a)
 t=np.arange(length)/sr
 music[a:a+length]+=level*func(t)*np.sin(np.pi*t/dur)**1.2
def paper(t):
 w=sosfilt(butter(2,[1500,9000],btype='bandpass',fs=sr,output='sos'),rng.normal(size=len(t)))
 return w*(.55+.3*np.sin(t*104)+.2*np.cos(156*t))
for i in [0,3.92,4.52,51.53,52.38,53.05,72.14,73.08,82.5]:add(i,.54,paper,.034)
for i in [23.74,26.75,56.51,58.55]:
 add(i,1.83,lambda t:np.sin(2*np.pi*(237*t+3*np.sin(12*t)))+.36*np.sin(4*np.pi*(237*t+3*np.sin(12*t))),.014)
for start in [1.1,17.24,20.72,35.23,45,62.4,75.78,89.55,97.8]:
 add(start,.56,lambda t:sosfilt(butter(1,820,fs=sr,output='sos'),rng.normal(size=len(t))),.067)
for i in [75.96,92.22,94.15,98.54]:
 for j,f in enumerate([784,988,1175]):add(i+j*.084,.39,lambda t:np.sin(2*np.pi*f*t)*np.exp(-7*t),.063)
write('bed.wav',sr,music.astype('f'))
