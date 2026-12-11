# Baixa as capas dos mangás (AniList: capa da obra; MangaDex: capa de cada volume) para covers/.
# Roda no GitHub Actions. Lista de séries em covers/series.json.
import json, os, re, time, urllib.request, urllib.parse
UA = {'User-Agent': 'ShikaiCovers/1.0 (leitor pessoal)'}
def get(url, data=None, hdr=None):
    h = dict(UA); h.update(hdr or {})
    for k in range(4):
        try:
            req = urllib.request.Request(url, data=data, headers=h)
            with urllib.request.urlopen(req, timeout=60) as r: return r.read()
        except Exception as e:
            print('  erro', url[:90], e); time.sleep(3 * (k + 1))
    return None
def js(url, data=None, hdr=None):
    b = get(url, data, hdr); return json.loads(b) if b else {}
def slug(k): return re.sub(r'[^a-z0-9]+', '-', k).strip('-')
def save(path, url):
    if os.path.exists(path) and os.path.getsize(path) > 3000: return True
    b = get(url)
    if not b or len(b) < 3000: return False
    open(path, 'wb').write(b); time.sleep(0.3); return True
def wiki_chapters(txt):
    cv, nxt = [], 1
    for blk in re.split(r'\{\{\s*Graphic novel list(?!/)', txt, flags=re.I)[1:]:
        vm = re.search(r'\|\s*VolumeNumber\s*=\s*(\d+)', blk)
        if not vm: continue
        v = str(int(vm.group(1))); inl = False
        for line in blk.split('\n'):
            l = line.strip()
            m = re.match(r'\{\{\s*Numbered list\s*\|\s*start\s*=\s*(\d+)', l, re.I)
            if m: nxt = int(m.group(1)); inl = True; continue
            if inl and l == '}}': inl = False; continue
            if (inl and re.match(r'\|\s*\{\{', l)) or re.match(r'#(?![#:*])', l):
                cv.append([float(nxt), v]); nxt += 1
            if re.match(r'\|\s*Summary\s*=', l): break
    return sorted(cv)
def drive_cover(path, fid):
    # baixa o arquivo público do Drive e renderiza a 1ª página (pdftoppm); guarda só a capa
    if os.path.exists(path) and os.path.getsize(path) > 3000: return True
    import subprocess, tempfile
    tmp = tempfile.mkdtemp(); f = tmp + '/a.pdf'
    try:
        subprocess.run(['curl', '-sL', '--retry', '3', '-m', '900', '-o', f, f'https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t'], check=False)
        head = open(f, 'rb').read(5) if os.path.exists(f) else b''
        if head != b'%PDF-': print('  drive: nao e PDF', fid, head, os.path.getsize(f) if os.path.exists(f) else 0); return False
        subprocess.run(['pdftoppm', '-f', '1', '-l', '1', '-jpeg', '-jpegopt', 'quality=88', '-scale-to', '1000', f, tmp + '/c'], check=False)
        out = [x for x in os.listdir(tmp) if x.startswith('c') and x.endswith('.jpg')]
        if not out: return False
        os.replace(tmp + '/' + out[0], path); return True
    finally:
        subprocess.run(['rm', '-rf', tmp])
RANK = lambda l: {'ja': 0, 'en': 1, 'pt-br': 2}.get(l, 3)
def md_covers(mid):
    best = {}
    for off in range(0, 400, 100):
        c = js(f'https://api.mangadex.org/cover?manga[]={mid}&limit=100&offset={off}&order[volume]=asc')
        for x in c.get('data') or []:
            v = (x['attributes'].get('volume') or '').strip()
            if not v: continue
            try: v = str(int(float(v))) if float(v) == int(float(v)) else v
            except: pass
            if v not in best or RANK(x['attributes'].get('locale')) < RANK(best[v][1]): best[v] = (x['attributes']['fileName'], x['attributes'].get('locale'))
        if len(c.get('data') or []) < 100: break
        time.sleep(0.5)
    return best
def md_titles(x):
    a = x['attributes']; out = list((a.get('title') or {}).values())
    for t in a.get('altTitles') or []: out += list(t.values())
    return ' | '.join(out).lower()
out, log = {}, []
for s in json.load(open('covers/series.json')):
    k = s['key']; d = 'covers/' + slug(k); os.makedirs(d, exist_ok=True)
    e = {'mode': s.get('mode', 'none'), 'force': bool(s.get('force')), 'vols': {}, 'chVol': []}
    q = 'query($s:String){Media(search:$s,type:MANGA){id title{romaji english} coverImage{extraLarge}}}'
    a = js('https://graphql.anilist.co', json.dumps({'query': q, 'variables': {'s': s['anilist']}}).encode(), {'Content-Type': 'application/json', 'Accept': 'application/json'})
    m = (a.get('data') or {}).get('Media') or {}
    url = (m.get('coverImage') or {}).get('extraLarge')
    if url and save(d + '/obra.jpg', url): e['main'] = d + '/obra.jpg'
    log.append(f"{k}: AniList {m.get('id')} {(m.get('title') or {}).get('romaji')} -> {'ok' if e.get('main') else 'SEM CAPA'}")
    time.sleep(1.5)
    if s.get('mangadex') and e['mode'] != 'none':
        r = js('https://api.mangadex.org/manga?' + urllib.parse.urlencode({'title': s['mangadex'], 'limit': 5, 'order[relevance]': 'desc'}))
        data = r.get('data') or []
        if s.get('exact'):  # só obras cujo título principal é exatamente o buscado (evita "Tokyo Ghoul" pegar "Tokyo Ghoul:re")
            nt = lambda t: re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
            ex = [x for x in data if any(nt(t) == nt(s['mangadex']) for t in (x['attributes'].get('title') or {}).values())]
            data = ex or data
        if s.get('exclude'):  # tira continuações/spin-offs pelo título principal (ex.: ":re")
            data = [x for x in data if not re.search(s['exclude'], ' | '.join((x['attributes'].get('title') or {}).values()), re.I)] or data
        rank = lambda l: {'ja': 0, 'en': 1, 'pt-br': 2}.get(l, 3)
        def covers_of(mid):
            best = {}
            for off in range(0, 400, 100):
                c = js(f'https://api.mangadex.org/cover?manga[]={mid}&limit=100&offset={off}&order[volume]=asc')
                for x in c.get('data') or []:
                    v = (x['attributes'].get('volume') or '').strip()
                    if not v: continue
                    try: v = str(int(float(v))) if float(v) == int(float(v)) else v
                    except: pass
                    if v not in best or rank(x['attributes'].get('locale')) < rank(best[v][1]): best[v] = (x['attributes']['fileName'], x['attributes'].get('locale'))
                if len(c.get('data') or []) < 100: break
                time.sleep(0.5)
            return best
        # entre os 5 primeiros resultados, fica com o que tem mais capas de volume (evita versões coloridas por fãs)
        cand = []
        for x in data[:5]:
            cand.append((x, covers_of(x['id']))); time.sleep(0.5)
        if cand:
            x, best = max(cand, key=lambda c: len(c[1]))
            mid = x['id']; t = x['attributes']['title']
            for v, (f, _) in best.items():
                p = f'{d}/v{v}.jpg'
                if save(p, f'https://uploads.mangadex.org/covers/{mid}/{f}.512.jpg'): e['vols'][v] = p
            if e['mode'] == 'chapters' and not s.get('wiki'):
                ag = js(f'https://api.mangadex.org/manga/{mid}/aggregate')
                cv = []
                for v, o in (ag.get('volumes') or {}).items():
                    if v == 'none': continue
                    for ch in (o.get('chapters') or {}):
                        try: cv.append([float(ch), str(int(float(v)))])
                        except: pass
                e['chVol'] = sorted(cv)
            log.append(f"  MangaDex {mid} {t} -> {len(e['vols'])} volumes, {len(e['chVol'])} capitulos mapeados")
        time.sleep(1)
    # obra dividida em partes (ex.: Re Zero em arcos): arquivo N -> volume da parte certa
    for pt in s.get('parts') or []:
        r = js('https://api.mangadex.org/manga?' + urllib.parse.urlencode({'title': pt['mangadex'], 'limit': 30, 'order[relevance]': 'desc'}))
        musts = [m.strip() for m in pt.get('must', '').lower().split('|')]
        hit = [x for x in r.get('data') or [] if any(m in md_titles(x) for m in musts)]
        if not hit: log.append(f"  parte {pt['mangadex']} -> NAO ACHEI"); continue
        x = hit[0]; best = md_covers(x['id']); a, z = pt['files']; ok = 0
        for n in range(a, z + 1):
            v = str(n - a + pt.get('start', 1))
            if v in best and save(f'{d}/v{n}.jpg', f"https://uploads.mangadex.org/covers/{x['id']}/{best[v][0]}.512.jpg"): e['vols'][str(n)] = f'{d}/v{n}.jpg'; ok += 1
        log.append(f"  parte {list(x['attributes']['title'].values())[0]} arquivos {a}-{z} -> {ok} capas")
        time.sleep(1)
    # capa tirada da 1ª página do próprio arquivo no Drive (edições sem capa na internet, ex.: Bleach REMIX)
    for v, fid in (s.get('drive') or {}).items():
        p = f'{d}/v{v}.jpg'
        if drive_cover(p, fid): e['vols'][v] = p
    if s.get('drive'): log.append(f"  Drive -> {sum(1 for v in s['drive'] if v in e['vols'])} de {len(s['drive'])} capas da 1a pagina")
    if s.get('wiki'):
        # capítulo -> volume pela lista de capítulos da Wikipédia
        def wiki(page):
            w = js('https://en.wikipedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'parse', 'page': page, 'prop': 'wikitext', 'format': 'json', 'formatversion': 2, 'redirects': 1}))
            return (w.get('parse') or {}).get('wikitext') or ''
        txt = wiki(s['wiki'])
        for sub in re.findall(r'\{\{\s*:\s*([^}|]+)', txt):  # listas divididas em subpáginas
            txt += '\n' + wiki(sub.strip()); time.sleep(0.5)
        cv = wiki_chapters(txt)
        e['chVol'] = cv
        log.append(f"  Wikipedia {s['wiki']} -> {len(cv)} capitulos mapeados, volumes {len(set(v for _, v in cv))}")
    out[k] = e
json.dump(out, open('covers/index.json', 'w'), ensure_ascii=False, indent=1)
open('covers/log.txt', 'w').write('\n'.join(log) + '\n'); print('\n'.join(log))
