from pathlib import Path
ref=Path('../11-Pinya')
exec((ref/'acting.py').read_text().split("if os.getenv('NATIVE'):")[0].replace("Path('build.py')","(ref/'build.py')"))
src=src[:src.index('for j in range(-4,17)')]+Path('farm.py').read_text()+'\n'+src[src.index('static=len(parts)'):]
src=src[:src.index('def person(')]+Path('motion.py').read_text()+'\n'+src[src.index('scene(0)\ncam='):]
replace('4410*400','4940*400');replace('4408','4931');replace("74,''","84,''")
replace('Pinya.srt','Palay.srt')
replace("folder='faces/' if j else 'stripped/'","folder='../11-Pinya/faces/' if j else '../11-Pinya/stripped/'")
replace("Image.open('Barong.png')","Image.open('../11-Pinya/Barong.png')")
replace("or 6.72<t<7.01","")
replace("range(int(os.getenv('FRAMES','720')))","range(int(os.getenv('START',0)),int(os.getenv('END',4932)))")
replace("'/dev/shm/g7'","'/dev/shm/pa'")
replace("f'/tmp/v7Frame","f'/dev/shm/palframe")
replace("'/dev/shm/bean7.mp4'","os.getenv('TARGET','/dev/shm/palay.mp4')")
replace("'1080x1920'","str(w)+'x'+str(h)")
replace("'-crf','16'","'-crf','18'")
replace("if i%30==0","if i%180==0")
replace('(-.53,1,.54)','(-.53,-.55,.86)')
replace("def shape(typ):","def shape(typ):\n if typ.startswith('rice') or typ=='palm':return plant(typ)")
replace('if(int(kind)==20','if(int(kind)==31||int(kind)==32)q.x+=.055*sin(wind*2.4+m[3].x*1.4+m[3].y)*q.z*q.z;if(int(kind)==20')
replace("box((0,5,-.12),(70,43,.119),'98633a',21)","box((0,5,-.65),(70,43,.119),'98633a',21)")
if os.getenv("NATIVE"):src=src.split('import moderngl')[0]
else:replace("context(backend='egl')","context(backend='egl');ctx.gc_mode='auto'")
exec(src)
