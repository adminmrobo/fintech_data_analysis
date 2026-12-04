# -*- coding: utf-8 -*-
"""외국어판(en·zh·ja·uz·ru·vi)의 3D 건물 안내 블록을 만든다.

층(회차) 이름·설명·방 이름은 이전에 번역해 둔 각 언어판 블록의 towerData에서 가져오고(FLOOR_SRC),
새로 생긴 문구(1층 데이터 센터·지하 8층·지하 15층·데이터 내역서·Colab 안내·화면 문구)는 tower_i18n.json의 언어팩으로 바꾼다.
python3 src/build/tower_i18n.py   → 외국어판 16쪽 × 6개 언어에 블록을 넣거나 갈아 끼운다.
"""
import os, re, sys, json, copy
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
import tower
ROOT = os.path.dirname(os.path.dirname(B))
LANGS = ['en', 'zh', 'ja', 'uz', 'ru', 'vi']
PACK = json.load(open(os.path.join(B, 'tower_i18n.json'), encoding='utf-8')) if os.path.exists(os.path.join(B, 'tower_i18n.json')) else {}
FLOOR_SRC = os.path.join(B, 'tower_i18n_floors.json')   # 언어별 층 번역(처음 한 번 옛 블록에서 뽑아 둠)

def extract_old():
    """옛 외국어판 블록의 towerData에서 층 번역을 뽑아 tower_i18n_floors.json으로 저장."""
    out = {}
    for lg in LANGS:
        s = open(os.path.join(ROOT, f'index.{lg}.html'), encoding='utf-8').read()
        a = s.find('id="towerData">') + len('id="towerData">'); b = s.find('</script>', a)
        d = json.loads(s[a:b].replace('<\\/', '</'))
        out[lg] = {f['key']: {k: f[k] for k in ('dept', 'en', 'branch', 'title', 'ep', 'biz')} | {'rooms': [r['name'] for r in f['rooms']], 'secs': [r['sec'] for r in f['rooms']]} for f in d['floors']}
        out[lg]['_company'] = d['company']
    json.dump(out, open(FLOOR_SRC, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def block(key, lg):
    P = PACK[lg]; FS = json.load(open(FLOOR_SRC, encoding='utf-8'))[lg]
    saved = (tower.FLOORS, tower.BYKEY, tower.COMPANY, tower.DATASETS)
    try:
        fl = copy.deepcopy(tower.FLOORS)
        for f in fl:
            t = FS[f['key']]
            for k in ('dept', 'en', 'branch', 'title', 'ep', 'biz'): f[k] = t[k]
            f['rooms'] = [(a, n, s) for (a, _, _), n, s in zip(f['rooms'], t['rooms'], t['secs'])]
            if f['key'] in ('00', '08', '15'): f['en'] = tower.BYKEY[f['key']]['en']   # 영문 부제는 새 이름 그대로
            for k, v in P.get('floor', {}).get(f['key'], {}).items():
                if k == 'rooms': f['rooms'] = [(a, v.get(a, n), s) for a, n, s in f['rooms']]
                else: f[k] = v
        tower.FLOORS = fl; tower.BYKEY = {f['key']: f for f in fl}
        tower.COMPANY = dict(FS['_company']) | P['company']
        tower.DATASETS = [(p, P['ds'][i], *r) for i, (p, _, *r) in enumerate(saved[3])]
        s = tower.tower_html(key)
    finally:
        tower.FLOORS, tower.BYKEY, tower.COMPANY, tower.DATASETS = saved
    for a, b in P['re']:
        s = re.sub(a, b, s)
    for a, b in sorted(P['ui'].items(), key=lambda x: -len(x[0])):
        s = s.replace(a, b)
    return s

HANGUL = re.compile(r'[가-힣]')
def leftovers(s):
    s = re.sub(r'<style>.*?</style>', '', s, flags=re.S)
    return sorted(set(m.strip() for m in re.findall(r"[^<>'\"`{}\n]*[가-힣][^<>'\"`{}\n]*", s)))

if __name__ == '__main__':
    if not os.path.exists(FLOOR_SRC): extract_old()
    if len(sys.argv) > 1 and sys.argv[1] == 'check':
        for lg in LANGS:
            left = set()
            for f in tower.FLOORS: left |= set(leftovers(block(f['key'], lg)))
            print(lg, len(left)); [print('  ', x) for x in sorted(left)[:400]]
        sys.exit()
    for lg in LANGS:
        for f in tower.FLOORS:
            p = os.path.join(ROOT, f['file'][:-5] + f'.{lg}.html')
            s = open(p, encoding='utf-8').read()
            a = s.find('<!--tower:start-->'); b = s.find('<!--tower:end-->')
            assert a > 0 and b > a, p
            s = s[:a] + block(f['key'], lg) + s[b + len('<!--tower:end-->\n'):]
            open(p, 'w', encoding='utf-8').write(s)
        print(lg, 'done')
