"""Process a completed frame folder or let the encoder follow the Blender render."""
from pathlib import Path
import time,sys,os,subprocess
folder=Path(os.environ.get('OUT','frames'))
p=subprocess.Popen(['bash','-c',Path('export.sh').read_text().replace('cd "$(dirname "$0")"','').replace('-start_number 1 -i "${OUT:-frames}/%04d.png"','-f image2pipe -vcodec png -i pipe:0').replace('-nostdin','')],stdin=subprocess.PIPE)
for i in range(1,1081):
 path=folder/('%04d.png'%i)
 for j in range(300):
  if path.exists() and path.read_bytes().endswith(b'IEND\xaeB\x60\x82'):break
  time.sleep(.1)
 else:raise RuntimeError(path)
 p.stdin.write(path.read_bytes())
 if i%120==0:print(i,flush=True)
p.stdin.close()
sys.exit(p.wait())
