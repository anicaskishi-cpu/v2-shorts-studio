from pathlib import Path
s=Path('studio.py').read_text().replace("Path('motion.py').read_text()","Path('v2motion.py').read_text()")
s=s[:s.index("src=src[:src.index(' im=Image.open")] +"""replace("folder='faces/' if j else 'stripped/'","folder='../11-Pinya/faces/' if j else '../11-Pinya/stripped/'")
replace("Image.open('Barong.png')","Image.open('../11-Pinya/Barong.png')")
replace("or 6.72<t<7.01","")
""" +s[s.index("replace('range(int"):]
s=s.replace('/dev/shm/baboy.mp4','/dev/shm/revised.mp4').replace('/dev/shm/bp','/dev/shm/rp')
exec(s)
