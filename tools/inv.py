# Inventário de pastas públicas do Drive (nome, caminho, tamanho) -> inv/<nome>.json
# Uso no Actions: IDS="id1 id2 ..." python3 tools/inv.py
import json, os, re, sys, time, html, urllib.request
from concurrent.futures import ThreadPoolExecutor
T0 = time.time(); LIMIT = float(os.environ.get('MINUTES', '40')) * 60
UA = {'User-Agent': 'Mozilla/5.0 ShikaiInv'}
def get(url, k=4):
    for i in range(k):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read()
        except Exception as e: print('  erro', url[:80], e); time.sleep(3 * (i + 1))
def ls(fid):
    b = get(f'https://drive.google.com/embeddedfolderview?id={fid}#list')
    if not b: return None
    t = b.decode('utf-8', 'replace'); out = []
    for m in re.finditer(r'<div class="flip-entry" id="entry-([\w-]+)".*?<a href="([^"]+)".*?<div class="flip-entry-title">(.*?)</div>', t, re.S):
        out.append({'id': m.group(1), 'folder': '/folders/' in m.group(2), 'name': html.unescape(m.group(3))})
    return out
def size(fid):
    try:
        req = urllib.request.Request(f'https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t', headers={**UA, 'Range': 'bytes=0-0'})
        with urllib.request.urlopen(req, timeout=60) as r:
            cr = r.headers.get('Content-Range', '')
            return int(cr.split('/')[-1]) if '/' in cr else None
    except Exception as e: return None
os.makedirs('inv', exist_ok=True)
for root in os.environ['IDS'].split():
    acc = []; folders = []
    def crawl(fid, path):
        items = ls(fid)
        if items is None: print('NAO LISTOU', path); folders.append({'id': fid, 'path': '/'.join(path), 'erro': True}); return
        folders.append({'id': fid, 'path': '/'.join(path), 'n': len(items)})
        for x in items:
            if x['folder']: crawl(x['id'], path + [x['name']]); time.sleep(0.2)
            else: acc.append({**x, 'path': '/'.join(path)})
    if time.time() - T0 > LIMIT: print('SEM TEMPO', root); continue
    crawl(root, [])
    json.dump({'root': root, 'folders': folders, 'files': acc}, open(f'inv/{root}.json', 'w'), ensure_ascii=False, indent=0)
    print(f'-- {root}: {len(folders)} pastas, {len(acc)} arquivos listados', flush=True)
with_size = []
for fn in sorted(os.listdir('inv')):
    d = json.load(open('inv/' + fn)); acc = d['files']; root = d['root']
    if root not in os.environ['IDS'].split(): continue
    todo = [f for f in acc if f.get('size') is None]
    with ThreadPoolExecutor(16) as ex:
        for f, z in zip(todo, ex.map(lambda f: size(f['id']) if time.time() - T0 < LIMIT else None, todo)): f['size'] = z
    tot = sum(f['size'] or 0 for f in acc); folders = d['folders']
    tot = sum(f['size'] or 0 for f in acc)
    print(f'== {root}: {len(folders)} pastas, {len(acc)} arquivos, {tot/1e9:.2f} GB')
    json.dump({'root': root, 'folders': folders, 'files': acc, 'bytes': tot}, open(f'inv/{root}.json', 'w'), ensure_ascii=False, indent=0)
