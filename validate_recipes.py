import json, os, glob, zipfile, re, sys

TARGET = os.path.join(os.path.dirname(os.path.abspath(__file__)),
    'src/main/resources/data/culinary_compendium/recipe/cutting/regions_unexplored/')
# Наш реальный рантайм RU (0.7.0+beta4-fleet) и FD26 — источники registry IDs
RU_JAR = '/root/home/forks/RU-official/regions-unexplored-0.7.0+beta4-neoforge-26.1+fleet.1.jar'

def jar_ids(path, ns):
    ids = set()
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            for pat in (r'assets/%s/blockstates/(.+)\.json', r'assets/%s/items/(.+)\.json', r'assets/%s/models/item/(.+)\.json'):
                m = re.match(pat % re.escape(ns), n)
                if m: ids.add(ns + ':' + m.group(1))
    return ids

ru = jar_ids(RU_JAR, 'regions_unexplored')
seen, dups, bad, badjson = [], [], [], 0
for p in sorted(glob.glob(TARGET + '*.json')):
    try:
        d = json.load(open(p))
    except Exception as e:
        badjson += 1; print(f'BAD JSON {p}: {e}'); continue
    rid = os.path.basename(p)[:-5]
    if rid in seen: dups.append(rid)
    seen.append(rid)
    ids = []
    for ing in d.get('ingredients', []):
        if isinstance(ing, dict) and 'item' in ing: ids.append(ing['item'])
    for r in d.get('result', []):
        it = r.get('item')
        if isinstance(it, dict) and 'id' in it: ids.append(it['id'])
        elif isinstance(it, str): ids.append(it)
    if 'neoforge:mod_loaded' not in json.dumps(d.get('neoforge:conditions', [])):
        bad.append((rid, 'нет neoforge:conditions/mod_loaded'))
    for i in ids:
        if i.startswith('#'): continue
        if i.split(':')[0] == 'regions_unexplored' and i not in ru:
            bad.append((rid, 'нет в RU jar: ' + i))

print(f'Рецептов: {len(seen)} | дубликат id: {len(dups)} {dups} | битый json: {badjson}')
print(f'Registry/conditions ошибок: {len(bad)}')
for b in bad[:20]: print(' -', b)
print('OK' if not (dups or badjson or bad) else 'FAIL')
sys.exit(1 if (dups or badjson or bad) else 0)
