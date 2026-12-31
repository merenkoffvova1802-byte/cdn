import hashlib, os, json

ROOT = os.path.dirname(os.path.abspath(__file__))
FW = os.path.join(ROOT, 'fw')
OUT = os.path.join(ROOT, 'manifest.json')
manifest = {}

for dev in ('pult', 'receiver'):
    if not os.path.isdir(FW):
        continue
    files = [f for f in os.listdir(FW) if f.startswith(dev + '_') and f.endswith('.bin')]
    if not files:
        continue
    latest = sorted(files, key=lambda x: int(x.split('_')[1].split('.')[0]))[-1]
    ver = int(latest.split('_')[1].split('.')[0])
    path = os.path.join(FW, latest)
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    manifest[dev] = {
        'ver': ver,
        'url': '/fw/' + latest,
        'sha256': h.hexdigest(),
        'size': os.path.getsize(path)
    }

with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(manifest, f, indent=2)
print(json.dumps(manifest, indent=2))
print('wrote', OUT)
