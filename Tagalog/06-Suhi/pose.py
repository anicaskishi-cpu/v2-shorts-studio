import os
for p0 in ['base','speech','botany']:exec(open(p0+'.py').read())
exec(open('story.py').read().split(' image=Image')[0])
allposes=set()
class mock:
 def use(self,i):pass
def skin(f):allposes.add(f);return mock()
def camera(x,y,z,d,ang,rise,fov=51):
 global angle
 angle=ang
draw=ell=crown=plant=dot=line=shadowAt=under=chips=lambda *args,**kw:None
for i in range(3016):render(i)
print(len(allposes),[x for x in allposes if not os.path.exists(x+'.png')])
json.dump(sorted(f.split('/')[-1] for f in allposes),open('poses.json','w'))
