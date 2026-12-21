exec(open('../Singsing-Ep03/cars.py').read().split('pre=set')[0].replace("open('sets.py')","open('../Singsing-Ep03/sets.py')"))
s.render.resolution_x=1920;s.render.resolution_y=1080;s.cycles.samples=3
for x in [-1,1]:
 box(x*1.28,4.42,1.74,2.54,.21,3.48,wood)
 for i in range(12):box(x*(.11+i*.211),4.29,1.74,.03,.09,3.45,dark)
 box(x*2.9,4.48,2,.62,1.2,4,cream);box(x*2.9,3.81,2.68,.19,.13,.65,warm)
 box(x*.16,4.17,1.64,.066,.136,.89,gold)
shoot('gate',(0,-5,1.52),(0,4,1.54),32)
