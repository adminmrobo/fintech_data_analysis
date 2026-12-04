# -*- coding: utf-8 -*-
"""시아·모아의 데이터 실습 카드 JSON 만들기.

카드마다 Colab 코드를 이 저장소 data/ 폴더의 실제 파일로 돌려 결과를 확인하고(실패하면 멈춤),
그 출력을 카드의 '연구실이 돌려 본 결과'로 붙여 JSON으로 내보낸다.
python3 src/build/build_practice_cards.py <출력 json>   (기본: ../ahnboat_lab_cover_status/data/practice_cards.json)
"""
import os, sys, io, json, time, contextlib, datetime, warnings
B = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(B))
sys.path.insert(0, B)
import practice_cards_data as P
import tower
warnings.filterwarnings('ignore')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt; plt.show = lambda *a, **k: None

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), 'ahnboat_lab_cover_status', 'data', 'practice_cards.json')
CAT = dict(P.CATS); LEV = dict(P.LEVELS)
CS = os.path.join(os.path.dirname(ROOT), 'ahnboat_lab_cover_status')
try:
    CATALOG = json.load(open(os.path.join(CS, 'data', 'catalog.json'), encoding='utf-8'))['items']
except Exception:
    CATALOG = []
def thumb(url, repo):
    for it in CATALOG:
        if (it.get('site_url') or '').lower().rstrip('/') == url.lower().rstrip('/') and it.get('thumb'):
            return it['thumb']
    return f'thumbs/repos/{repo}.jpg'
cards = []
for i, x in enumerate(sorted(P.L, key=lambda c: (c['level'], [k for k, _ in P.CATS].index(c['cat'])))):
    code = x['code'].replace(P.RAW, os.path.join(ROOT, 'data') + '/').replace('%20', ' ')
    buf = io.StringIO(); t = time.time()
    with contextlib.redirect_stdout(buf):
        exec(code, {})
    out = buf.getvalue().strip() or '(그림 두 장이 나옵니다 — 왼쪽 분포, 오른쪽 상자그림)'
    print(f"{x['key']:12s} {time.time() - t:5.1f}s ok", file=sys.stderr)
    fl = []
    for k in x['floors']:
        f = tower.BYKEY[k]
        fl.append(dict(key=k, label=f['label'], dept=f['dept'], title=f['title'], url=P.SITE + f['file']))
    ds = []
    for p in x['data']:
        sc = tower.SCAN.get(p, {})
        ds.append(dict(path=p, name=p.split('/', 1)[1], rows=sc.get('rows'), cols=sc.get('cols'), size=sc.get('size'), url=P.RAW + p.replace(' ', '%20')))
    cards.append(dict(no=f'P-{i + 1:02d}', key=x['key'], level=x['level'], level_name=LEV[x['level']], cat=x['cat'], cat_name=CAT[x['cat']],
                      short=x['short'], title=x['title'], url=x['url'], repo=x['repo'], thumb=thumb(x['url'], x['repo']),
                      floors=fl, data=ds, same=x['same'], task=x['task'], sia=x['sia'], moa=x['moa'], look=x['look'],
                      edu=x['edu'], work=x['work'], code=x['code'], result=out))
doc = dict(title='시아·모아의 데이터 실습 카드', kicker='DATA PRACTICE PASS',
           intro='연구실 콘텐츠에서 배운 모델을 실제 금융 데이터로 직접 검증해 보는 출입카드예요. 카드를 고르면 시아가 순서와 판정 기준을, 모아가 결과 읽는 법을 알려 드려요.',
           room='https://adminmrobo.github.io/ahn_boat_lab_town/?floor=B3', datacenter=P.SITE + 'index.html#tower',
           colab_new='https://colab.research.google.com/#create=true',
           levels=[dict(id=k, name=v) for k, v in P.LEVELS], cats=[dict(id=k, name=v) for k, v in P.CATS],
           checked=datetime.date.today().isoformat(), source='https://github.com/adminmrobo/fintech_data_analysis/blob/main/src/build/practice_cards_data.py',
           cards=cards)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(doc, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cards', len(cards), '→', OUT, file=sys.stderr)
