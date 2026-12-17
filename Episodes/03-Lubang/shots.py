from math import *
starts=[0,1.76,2.84,5.46,7.08,9.88,12.54,14.05,15.34,16.74,18.36,19.8,21.29,22.78,23.7,25.13,26.99,28.63,30.21,32.6,34.52,36.28,38.21,39.78,42.16,45]
names='Dive Badge Time Orders Outpost Lubang Briefing Oath Clock Radio News Doubt Flyby Drop Leaflet Trick Jungle Years Return Boat Landing Recall Stop Silence Reveal'.split()
def direct(t):
 i=max(j for j,v in enumerate(starts[:-1]) if t>=v);a,b=starts[i:i+2];u=(t-a)/(b-a)
 m=names[i] if t-a<1/24 else ''
 q=u*u*(3-2*u);d=1-(1-u)**2;zero=(0,0,0)
 P=dict(Camp=zero,Desk=zero,Helmet=(0,0,.791))
 def cam(e,l,h,r=0):return e,l,h,r,P,m
 def watch():
  P.pop('Helmet');p=(0,-.1,.804);P.update(Watch=p,Hour=p+(0,0,-t*.61),Minute=p+(0,0,-t*4.45))
 if i==0:return cam((1.65-1.91*d,-5.3+3.12*d,3.64-2.42*d),(0,0,1.11),5.2-3.51*d,-9+13*d)
 if i==1:return cam((-.66+.68*d,-1.71+.62*d,1.15),(0,-.49,1.054),1.04-.55*u,-5+8*u)
 if i in [2,8,17]:
  watch();return cam((.74*cos(3*u),-1+.44*q,1.73+q),(0,-.1,.89),[1.92,1.47,2.52][[2,8,17].index(i)]-.5*d,-22+40*u)
 if i in [3,6,7,10,15,21,22]:
  n='Order' if i<9 else 'News' if i<=15 else 'End'
  P.update(Helmet=(.94,.52,.797));P[n]=(0,-.24,.798,0,0,.088)
  if i in [7,22]:return cam((.13-.24*u,-.55+.22*q,1.85),(0,.063,.81),1.78-.17*d,6-8*u)
  if i==15:return cam((-.42+.61*q,-.72,1.36),(.202,-.527,.82),.81-.42*d,-12+25*u)
  return cam((-.79+.88*d,-1.58+1.09*d,2.65),(0,-.13,.82),3.04-1.14*d,14-20*d)
 if i==4:return cam((2.31-4.42*u,-3.7+.83*q,1.08+.78*q),(0,.08,1.11),3.15-1.44*d,7-15*u)
 if i==9:
  del P['Helmet'];P['Radio']=(0,0,.786)
  return cam((-1.63+2.12*d,-2.74+1.13*d,1.46-.39*q),(.11,-.25,1.18),3.55-1.42*d,8-13*u)
 if i in (11,23):
  P['News']=(.27,-.39,.794,0,0,-.23);P['Helmet']=(-.25,.18,.804,0,0,.44)
  return cam((1.11-1.51*u,-1.67,2.18-.94*q),(-.06,.06,1.03),2.67-.98*u,9-16*u)
 if i==16 or i==24:
  P.pop('Desk');P['Helmet']=(0,0,.01)
  return cam((-.43+.78*u,-(4.48-2.69*d if i==16 else 1.31+4.09*q),.55+(.37 if i==16 else 2.76)*q),(0,0,.34+.79*q if i==24 else .34),2.94-1.52*d if i==16 else 1.25+4.78*q,-5+5*q)
 P.clear();P['Shore']=zero
 if i in (5,18):return cam((4.5-5.7*u,-9.34+5.18*d,10.51-7.64*d),(0,2.1,1.15),16.21-9.29*d,12-16*d)
 if i in (19,20):
  v=(t-32.6)/3.68;P['Launch']=(.48,-6.82+5.21*(1-(1-v)**2),.04*sin(17*t),.027*sin(t*7),.05*cos(t*5),-.08)
  y=P['Launch'][1]
  if i==19:return cam((2.32-1.43*u,y-3.9,1.06+.77*u),(.48,y,.66),4.46-1.82*u,-7+11*u)
  return cam((-2.31+.86*u,-5.02,3.74-2.42*u),(.29,y,.59),5.06-1.69*u,7-10*d)
 if i==12:
  x=-1.6+2.8*u;y=3.91-5.64*u;P['Plane']=(x,y,5.1)
  for j in [-1,1]:P['Rotor'+str(j)]=(x+j*.95,y-1.16,5.1,0,67*t,0)
  return cam((x+3.31-5.27*u,y-6.78+3.28*d,3.31+3.03*u),(x,y,5.1),10-3.7*d,17-29*u)
 v=(t-22.78)/2.35
 P['Rain']=(0,0,5-3*v,0,.45*v,.11*v)
 z=5.02-4.29*v;P['News']=(.36*sin(8*v),-.31,z,1.13+.36*sin(v*7),.41*cos(v*7),.36*cos(v*10))
 return cam((.85-1.08*v,-3.91+1.65*d,6.53-5.44*v),(.32*sin(8*v),-.31,z),5.33-3.52*(1-(1-v)**3),22-31*v)
