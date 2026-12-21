from pathlib import Path
for f in ['cars','office','sets']:
 src=Path('../Singsing-Ep03/'+f+'.py').read_text().replace("open('sets.py')","open('../Singsing-Ep03/sets.py')")
 src='\n'.join(l for l in src.splitlines() if 'save_as_mainfile' not in l)
 src=src.replace("shoot('convoy'", "s.render.resolution_x=1920;s.render.resolution_y=1080;s.cycles.samples=3\nshoot('convoy'").replace("shoot('office'","s.render.resolution_x=1920;s.render.resolution_y=1080;s.cycles.samples=3\nshoot('office'").replace("shoot('estate'","s.render.resolution_x=1920;s.render.resolution_y=1080;s.cycles.samples=3\nshoot('estate'")
 src=src.replace('(0,0,1.23),29','(0,0,1.12),29').replace('(0,1,3.6),36','(0,1,3.6),26').replace('(0,-2.6,.68),31','(0,-2.6,.68),24')
 exec(src,{})
