"""Check original science, fresh reproduction and all browser projections without rewriting."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
for name,digest in json.loads((ROOT/'FREEZE.json').read_text())['files'].items():
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
proof=json.loads((ROOT/'results/reproduction-proof.json').read_text())
assert proof['files_equal']==65 and proof['first_fresh_byte_identical']
for name,digest in proof['files'].items():
    first=(ROOT/'results/first'/name).read_bytes()
    assert hashlib.sha256(first).hexdigest()==digest,name
    assert first==(ROOT/'results/fresh'/name).read_bytes(),name
    if name!='summary.json':
        assert json.loads(first)==json.loads((ROOT/'website/data'/name).read_text()),name
for folder in ['first','fresh']:
    subprocess.run([sys.executable,str(ROOT/'check.py'),str(ROOT/'results'/folder)],check=True)
manifest=json.loads((ROOT/'publication-manifest.json').read_text())
actual={str(p.relative_to(ROOT/'website')):hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'website').rglob('*') if p.is_file()}
assert actual==manifest['files'],'Runtime manifest mismatch'
print('Frozen files, 65 fresh reproduction files and 64 complete browser environments verified.')
