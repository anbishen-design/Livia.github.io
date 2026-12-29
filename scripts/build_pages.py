"""Build the complete static study site using only Python's standard library."""
from pathlib import Path
import hashlib
import io
import json
import shutil
import tarfile

ROOT = Path(__file__).resolve().parents[1]
PARTS = ROOT / 'site' / 'asset-parts'
OUTPUT = ROOT / 'dist'
manifest = json.loads((PARTS / 'manifest.json').read_text())
archive = io.BytesIO()
for name, expected_hash in sorted(manifest.items()):
    content = (PARTS / name).read_bytes()
    if hashlib.sha256(content).hexdigest() != expected_hash:
        raise ValueError(f'Asset part checksum mismatch: {name}')
    archive.write(content)
archive.seek(0)
OUTPUT.mkdir(exist_ok=True)
shutil.copy2(ROOT / 'site' / 'index.html', OUTPUT / 'index.html')
with tarfile.open(fileobj=archive, mode='r:gz') as bundle:
    for member in bundle.getmembers():
        target = (OUTPUT / member.name).resolve()
        if not target.is_relative_to(OUTPUT.resolve()) or not (member.isdir() or member.isfile()):
            raise ValueError(f'Invalid asset member: {member.name}')
    bundle.extractall(OUTPUT, filter='data')
(OUTPUT / '.nojekyll').write_text('')
print(f'Built {sum(p.is_file() for p in OUTPUT.rglob("*"))} static files in {OUTPUT}')
