from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
bad=[]
rows=(root/'BASELINE.sha256').read_text().splitlines()
for row in rows:
    digest,name=row.split('  ',1)
    f=root/name
    if not f.is_file(): bad.append('Missing '+name)
    elif hashlib.sha256(f.read_bytes()).hexdigest()!=digest: bad.append('Changed '+name)
print(len(rows)-len(bad),'of',len(rows),'baseline files match')
print(*bad[:15],sep='\n')
raise SystemExit(bool(bad))
