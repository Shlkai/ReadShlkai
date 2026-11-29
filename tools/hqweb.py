# Capa oficial da edição buscada nas wikis (MediaWiki/Fandom) para HQs cujo arquivo não traz capa.
# Lê covers/hq/web.json [{id, name, wiki, titles, q}] e grava covers/hq/web/<id>.jpg + covers/hq/web_res.json
import json, os, re, subprocess, urllib.parse, urllib.request, time
OUT = 'covers/hq'
HOST = {'dc': 'dc.fandom.com', 'marvel': 'marvel.fandom.com', 'image': 'imagecomics.fandom.com', 'avp': 'avp.fandom.com',
        'avatar': 'avatar.fandom.com', 'hellboy': 'hellboy.fandom.com', 'tmnt': 'tmnt.fandom.com', 'darksouls': 'darksouls.fandom.com',
        'darkhorse': 'darkhorse.fandom.com', 'tfwiki': 'tfwiki.net'}
UA = {'User-Agent': 'shikai-capas/1.0 (leitor pessoal)'}
def get(url, raw=False):
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                b = r.read(); return b if raw else json.loads(b)
        except Exception as e:
            err = e; time.sleep(2 + 3 * k)
    print('   erro', url[:120], err); return None
def api(w, **p):
    h = HOST[w]; base = f'https://{h}/mediawiki/api.php' if w == 'tfwiki' else f'https://{h}/api.php'
    p.update(format='json', redirects=1)
    return get(base + '?' + urllib.parse.urlencode(p)) or {}
def image_of(w, title):
    j = api(w, action='query', titles=title, prop='pageimages', piprop='original')
    for pg in (j.get('query', {}).get('pages', {}) or {}).values():
        if 'missing' in pg: continue
        src = pg.get('original', {}).get('source')
        if src: return pg.get('title'), src
    return None, None
def image_from_text(w, title):
    # páginas sem imagem principal: pega o Image1 = ... do modelo da edição
    j = api(w, action='query', titles=title, prop='revisions', rvprop='content', rvslots='main')
    for pg in (j.get('query', {}).get('pages', {}) or {}).values():
        if 'missing' in pg: continue
        txt = ((pg.get('revisions') or [{}])[0].get('slots', {}).get('main', {}) or {}).get('*', '')
        m = re.search(r'\|\s*Image1?\s*=\s*([^|\n}]+)', txt)
        if not m: continue
        f = m.group(1).strip()
        if not f: continue
        k = api(w, action='query', titles='File:' + f, prop='imageinfo', iiprop='url')
        for q in (k.get('query', {}).get('pages', {}) or {}).values():
            u = (q.get('imageinfo') or [{}])[0].get('url')
            if u: return pg.get('title'), u
    return None, None
def search(w, q):
    j = api(w, action='query', list='search', srsearch=q, srlimit=3)
    return [x['title'] for x in j.get('query', {}).get('search', [])]
if os.environ.get('PROBE'):
    for t in os.environ['PROBE'].split('|'):
        w, title = t.split(':', 1)
        j = api(w, action='query', titles=title, prop='pageimages|revisions', piprop='original', rvprop='content', rvslots='main')
        for pg in (j.get('query', {}).get('pages', {}) or {}).values():
            txt = ((pg.get('revisions') or [{}])[0].get('slots', {}).get('main', {}) or {}).get('*', '')
            print('PROBE', title, '| missing' if 'missing' in pg else '', pg.get('original', {}).get('source'), re.findall(r'Image1?[^=\n]*=[^\n]*', txt)[:3], txt[:150].replace('\n', ' '))
    raise SystemExit
want = json.load(open(OUT + '/web.json'))
res = json.load(open(OUT + '/web_res.json')) if os.path.exists(OUT + '/web_res.json') else {}
os.makedirs(OUT + '/web', exist_ok=True)
for e in want:
    i = e['id']
    if res.get(i, {}).get('img') and os.path.exists(res[i]['img']): continue
    t = s = None
    for title in e['titles']:
        t, s = image_of(e['wiki'], title)
        if not s: t, s = image_from_text(e['wiki'], title)
        if s: break
    if not s and e.get('q'):
        for title in search(e['wiki'], e['q']):
            t, s = image_of(e['wiki'], title)
            if not s: t, s = image_from_text(e['wiki'], title)
            if s: break
    r = {'name': e['name'], 'page': t, 'src': s}
    if s:
        b = get(s, raw=True)
        if b:
            open('/tmp/c', 'wb').write(b); d = f'{OUT}/web/{i}.jpg'
            if subprocess.run(['convert', '/tmp/c[0]', '-resize', '300x450', '-quality', '78', d]).returncode == 0: r['img'] = d
    res[i] = r; print(('ok ' if r.get('img') else 'NAO ') + e['name'].split('/')[-1][:60], '<-', t)
    time.sleep(0.5)
json.dump(res, open(OUT + '/web_res.json', 'w'), ensure_ascii=False, indent=0)
print('com capa', sum(1 for r in res.values() if r.get('img')), 'de', len(want))
