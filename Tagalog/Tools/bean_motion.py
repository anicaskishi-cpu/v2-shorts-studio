import cv2 as c,numpy as np
c.setNumThreads(1)
for name,path in [('Ref','ref.mp4'),('Egg','Itlog-Mobile.mp4'),('Banana','Saging-Mobile.mp4')]:
 cap=c.VideoCapture(path);prev=None;ar=[]
 while True:
  ret,x=cap.read()
  if not ret:break
  g=c.cvtColor(c.resize(x,(270,480),interpolation=c.INTER_AREA),c.COLOR_BGR2GRAY)
  g[316:405]=0
  if prev is not None:
   p=c.goodFeaturesToTrack(prev,180,.015,9)
   if p is not None:
    p=p[(p[:,0,1]<301)|(p[:,0,1]>420)]
   d=c.absdiff(g,prev).mean();speed=np.nan
   if p is not None and len(p)>10:
    q,st,err=c.calcOpticalFlowPyrLK(prev,g,p,None,winSize=(19,19),maxLevel=3)
    good=(st[:,0]>0)&(err[:,0]<20)
    if good.sum()>=max(12,len(p)*.4) and d<31:speed=np.median(np.linalg.norm(q[good]-p[good],axis=2))*4
   ar.append([speed,d])
  prev=g
 a=np.array(ar);np.savetxt(name+'.csv',a,delimiter=',')
 v=a[:,0];print(name,len(a),np.isfinite(v).mean(),np.nanpercentile(v,[25,50,75,90,95,99]),np.mean(v[np.isfinite(v)]>15),np.mean(v[np.isfinite(v)]<1),flush=True)
