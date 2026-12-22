from pathlib import Path
ref=Path('../11-Pinya')
exec((ref/'acting.py').read_text().split("if os.getenv('NATIVE'):")[0].replace("Path('build.py')","(ref/'build.py')"))
exec(Path('turns.py').read_text())
src=src[:src.index('for j in range(-4,17)')]+Path('farm.py').read_text()+'\n'+src[src.index('static=len(parts)'):]
src=src[:src.index('def person(')]+Path('motion.py').read_text()+'\n'+src[src.index('scene(0)\ncam='):]
replace('4410*400','5560*400');replace('4408','5558');replace('74,\'\'','94,\'\'')
replace('Pinya.srt','Baboy.srt')
src=src[:src.index(' im=Image.open(f)')]+""" im=drawturn(*f)
"""+src[src.index(' arr=np.array(im)'):]
replace('922:','858:');replace("garment=Image.open('Barong.png').convert('RGBA')","garment=None")
replace('maxsize=72','maxsize=72') if 'maxsize=72' in src else None
replace('range(int(os.getenv(\'FRAMES\',\'720\')))','range(5541)')
replace("'/dev/shm/g7'","'/dev/shm/bp'")
replace("f'/tmp/v7Frame","f'/dev/shm/bf")
replace("'/dev/shm/bean7.mp4'","'/dev/shm/baboy.mp4'")
replace("'1080x1920'","str(w)+'x'+str(h)")
replace("'-crf','16'","'-crf','18'")
replace("if i%30==0","if i%120==0")
replace('(-.53,1,.54)','(-.53,-.55,.94)')
if not os.getenv("NATIVE"):replace("context(backend='egl')","context(backend='egl');ctx.gc_mode='auto'")
if os.getenv('NATIVE'):src=src.split('import moderngl')[0]
if not os.getenv("NATIVE"):replace("range(5541)","range(int(os.getenv('START',0)),5541)")
exec(src)
