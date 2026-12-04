# -*- coding: utf-8 -*-
"""핀데이터 그룹 지하 데이터센터 — 3D 첫 화면(건물 안내)

지상 1층 = 데이터 센터(목차: 데이터 내역서 · Colab으로 받기 · 아래층 안내),
지하 1~15층 = 회차(분석 부서). 회차 쪽은 그 층을 땅속에서 꺼내 층 평면(방 = 이 쪽의 열)과
둘러보는 순서, 이 층에서 쓰는 데이터를 안내한다.

- build.py / build_extra.py 가 nav 바로 뒤, 표지 그림 앞에 tower_html(key)를 넣는다.
- 이미 빌드된 HTML에는 add_tower.py 로 같은 블록을 넣거나 갈아 끼운다(표식 <!--tower:start--> … <!--tower:end-->).
- three.js 는 CDN(jsdelivr)에서 불러온다. 불러오지 못하면 오른쪽 안내판만으로 쓸 수 있다.
"""
import os, json, html

B = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(B, 'tower.css'), encoding='utf-8').read()
JS = open(os.path.join(B, 'tower.js'), encoding='utf-8').read()
THREE_VER = '0.170.0'

COMPANY = dict(ko='핀데이터 그룹', en='FinData Group', hq='여의도 지하 데이터센터',
               motto='고객 데이터로 금융 서비스를 설계하는 핀테크 회사',
               note='가상의 핀테크 기업입니다. 지상 1층은 데이터를 내주는 데이터 센터, 지하 1~15층은 서버실 옆 분석 부서이고, 층 하나가 한 회차입니다.')

CLOCKS = [('서울', 'Asia/Seoul'), ('런던', 'Europe/London'), ('뉴욕', 'America/New_York'), ('싱가포르', 'Asia/Singapore')]

PAL = ['#3f5fa8', '#138a52', '#d23f2c', '#2563c9', '#a8329f', '#b77800', '#14899a', '#7a45d6']

def LES(a, b, c, sa, sb, sc):
    return [('three', '안내 데스크', '3줄 요약'), ('cast', '팀 라운지', '연구실 식구'), ('lv1', a, '단계 ① ' + sa), ('lv2', b, '단계 ② ' + sb), ('lv3', c, '단계 ③ ' + sc),
            ('dash', '상황실', '한눈에 보는 대시보드'), ('duel', '대결 홀', '초파리 대 주판봇 대결'), ('sum', '정리 데스크', '정리'), ('kg', '자료실', '지식 색인 · 꾸러미')]

REV = [('three', '안내 데스크', '3줄 요약'), ('cast', '팀 라운지', '연구실 식구'), ('summary', '요약 갤러리', '1부 요약'), ('orig', '교안 문제 시험장', '2부 교안 문제'),
       ('calc', '업무 계산실', '3부 업무 계산'), ('score', '점수판', '회차별 점수'), ('kg', '자료실', '지식 색인 · 꾸러미')]

IDX = [('three', '안내 데스크', '3줄 요약'), ('map', '층별 안내판', '회차 지도'), ('keys', '한 줄 핵심 게시판', '한 줄 핵심 모음'), ('dash', '종합 상황실', '종합 대시보드'),
       ('path', '개념 계단', '개념 흐름'), ('data', '데이터 내역서 창구', '실습 데이터'), ('how', '식구 라운지', '식구 · 사용법'), ('about', '자료 보관실', '자료와 원칙')]

def F(key, label, file, dept, en, branch, title, ep, biz, rooms):
    return dict(key=key, label=label, file=file, dept=dept, en=en, branch=branch, title=title, ep=ep, biz=biz, rooms=rooms)

# 위에서 아래로: 지상 1층 데이터 센터(목차) → 지하 1~7층 → 지하 8층 중간 점검실 → 지하 9~14층 → 지하 15층 코어 볼트(기말 점검)
FLOORS = [
 F('00', '1F', 'index.html', '데이터 센터 · 안내 데스크', 'Data Center Desk', '지상 1층', '목차 — 핀테크 데이터 분석 기초', '목차',
   '지상 1층 데이터 센터입니다. 데이터 내역서를 보고, 필요한 데이터를 Colab으로 바로 받아 가세요. 분석 부서(회차)는 엘리베이터로 아래층에 있습니다.', IDX),
 F('01', 'B1', '01_fintech_industry.html', '핀테크 전략기획실', 'Fintech Strategy', '협업 지사 서울', '핀테크 산업의 이해와 핀테크 데이터', '01회차',
   '기존 금융과 핀테크가 무엇이 다른지, 인터넷은행·간편결제·로보어드바이저가 어떤 데이터로 돈을 버는지 정리하는 부서예요.',
   LES('은행 비교 회의실', '결제 흐름 상황판', '고객 데이터 열람실', '핀테크란', '비즈니스 모델', '핀테크 데이터')),
 F('02', 'B2', '02_data_collection.html', '데이터 수집팀', 'Data Acquisition', '협업 지사 싱가포르', '핀테크 데이터 수집 기술', '02회차',
   '설문·Open API·공공데이터·웹 스크래핑으로 데이터를 모으고, 개인정보 보호를 점검하는 부서예요.',
   LES('데이터 지도실', '수집 방법 실험실', '개인정보 점검실', '데이터 특징', '수집 기술', '수집 시 고려사항')),
 F('03', 'B3', '03_collection_plan.html', '데이터 기획실', 'Data Planning', '협업 지사 런던', '데이터 분석을 위한 준비 — 수집 계획', '03회차',
   '분석 목표를 먼저 정하고, 무엇을 얼마나 자주 어디서 모을지 계획서를 쓰는 부서예요.',
   LES('계획 수립실', '플랫폼 분석실', '데이터 사전 서고', '수집 계획', '서비스와 플랫폼', '세부 계획')),
 F('04', 'B4', '04_analysis_concepts.html', '분석 도구 지원실', 'Analytics Enablement', '협업 지사 뉴욕', '데이터 분석 개념의 이해', '04회차',
   '엑셀부터 파이썬까지 도구를 고르고, 인공지능 모델을 어떻게 만들고 검증하는지 표준을 정하는 부서예요.',
   LES('도구 상담실', '모델 분류 보드', '검증 실험실', '분석 도구', 'AI 모델의 종류', '개발·검증 과정')),
 F('05', 'B5', '05_preprocessing.html', '데이터 전처리 센터', 'Data Preparation', '협업 지사 서울', '분류모형(1) — Colab과 데이터 전처리', '05회차',
   '분석 환경을 만들고, 데이터를 입력하고, 결측값·이상치·라벨을 손보는 "부엌" 같은 부서예요.',
   LES('Colab 작업실', '이상치 점검실', '라벨링 작업대', '환경과 자료 구조', '결측값·이상치', '라벨과 데이터 세팅')),
 F('06', 'B6', '06_knn_svm.html', '고객 이탈 분석팀', 'Churn Analytics', '협업 지사 토론토', '데이터 분석 실습 — KNN·SVM·분할·표준화', '06회차',
   '어떤 고객이 떠날지 가까운 이웃(KNN)과 경계선(SVM)으로 가려내는 부서예요.',
   LES('이웃 투표실', '경계선 설계실', '저울 맞추는 방', 'KNN', 'SVM', '분할과 표준화')),
 F('07', 'B7', '07_model_evaluation.html', '모델 검증실', 'Model Validation', '협업 지사 프랑크푸르트', '데이터 분석 모델의 평가', '07회차',
   '모델이 정말 쓸 만한지 혼동행렬·ROC·교차검증으로 따지고, 출시 전에 통과 도장을 찍는 부서예요.',
   LES('혼동행렬 심사실', 'ROC 전망실', '교차검증 실험실', '혼동행렬과 지표', 'ROC와 AUC', '최적화')),
 F('08', 'B8', '08_midterm_review.html', '중간 점검실', 'Mid-level Checkpoint', '1부와 2부 사이 환승 층', '중간 요약정리 및 퀴즈 — 1~7회차', '1~7회차 점검',
   '지하 1~7층을 돌아본 직원들이 더 깊은 층으로 내려가기 전에 쉬어 가며 요약을 보고, 교안 문제와 업무 계산으로 점검하는 냉각 설비 옆 라운지예요.', REV),
 F('09', 'B9', '09_regression.html', '보험 가격 산정팀', 'Insurance Pricing', '협업 지사 취리히', '데이터 분석 모형: 회귀모형(1)', '09회차',
   '보험료·소비 금액처럼 "얼마"를 맞히는 회귀 모델을 만들고, 오차를 MSE·RMSE·R²로 재는 부서예요.',
   LES('KNN 회귀실', '곡선 맞춤 공방', '오차 계측실', '회귀와 KNN 회귀', '선형·비선형', '성능 지표')),
 F('10', 'B10', '10_logistic_tree.html', '신용 리스크 모델링실', 'Credit Risk Modeling', '협업 지사 런던', '데이터 분석 모형: 회귀모형(2) — 로지스틱·결정나무·특성공학', '10회차',
   '확률을 내놓는 로지스틱 회귀, 설명하기 쉬운 결정나무, 좋은 특성을 만드는 특성공학을 다루는 부서예요.',
   LES('확률 곡선실', '의사결정나무 정원', '특성 공방', '로지스틱 회귀', '결정나무', '특성공학')),
 F('11', 'B11', '11_deep_learning_timeseries.html', '시장 데이터 랩', 'Market Data Lab', '협업 지사 뉴욕', '딥러닝 모델과 시계열 데이터 분석', '11회차',
   '신경망의 원리를 익히고, 주가 같은 시계열을 정상성·AR·ARIMA로 다루는 랩이에요. (교육용 · 투자 자문 아님)',
   LES('뉴런 실험실', '시계열 관측소', '예측 시뮬레이터', '신경망', '시계열과 정상성', 'AR 모델')),
 F('12', 'B12', '12_visualization.html', '데이터 시각화 스튜디오', 'Visualization Studio', '협업 지사 파리', '핀테크 데이터 시각화', '12회차',
   '대표값·흩어짐·상관을 그림으로 보여 주고, 목적에 맞는 차트를 골라 보고서를 만드는 스튜디오예요.',
   LES('분포 갤러리', '상관 히트맵실', '차트 고르는 방', '대표값과 치우침', '상관과 인과', '차트 고르기')),
 F('13', 'B13', '13_robo_advisor.html', '로보어드바이저 사업부', 'Robo-Advisory', '협업 지사 싱가포르', '데이터 기반의 핀테크 서비스 기획 — 로보어드바이저', '13회차',
   '고객의 투자성향을 데이터로 받아 자산을 나누고, 규칙 기반 매매와 성과를 평가하는 서비스 부서예요. (교육용 · 투자 자문 아님)',
   LES('투자성향 상담실', '수수료 비교실', '매매 규칙 연구실', '데이터 기반 서비스', '서비스 기획', '알고리즘과 성과')),
 F('14', 'B14', '14_security_quality.html', '정보보호·데이터 거버넌스 센터', 'Security & Data Governance', '여의도 본사 직할', '데이터 보안 및 품질 관리', '14회차',
   '보안 3요소와 법규를 지키고, 비식별 조치와 품질 점검으로 데이터를 믿을 수 있게 관리하는 센터예요.',
   LES('보안 관제실', '비식별 처리실', '품질 진단실', '보안과 거버넌스', '비식별과 프라이버시', '품질과 표준화')),
 F('15', 'B15', '15_final_review.html', '코어 볼트 · 기말 점검', 'Core Vault & Final Review', '데이터센터 최하층', '기말 요약정리 및 퀴즈 — 9~14회차', '9~14회차 점검',
   '모든 데이터가 모이는 가장 깊은 층의 코어 서버 볼트예요. 지하 9~14층을 돌아본 뒤 여기서 요약하고 퀴즈로 마무리해요.', REV),
]
for i, f in enumerate(FLOORS):
    f['color'] = '#5d6278' if f['key'] in ('00',) else ('#138a52' if f['key'] in ('08', '15') else PAL[(i - 1) % len(PAL)])
KEYS = [f['key'] for f in FLOORS]
BYKEY = {f['key']: f for f in FLOORS}

e = lambda s: html.escape(str(s), quote=True)

def floor_name(f):
    return f'{f["label"]} {f["dept"]}'

# ── 지상 1층 데이터 센터: 데이터 내역서 · Colab 받기 ─────────────────
REPO = 'adminmrobo/fintech_data_analysis'
RAW = f'https://raw.githubusercontent.com/{REPO}/main/data/'
COLAB_NB = f'https://colab.research.google.com/github/{REPO}/blob/main/'
COLAB_NEW = 'https://colab.research.google.com/#create=true'
ROOT = os.path.dirname(os.path.dirname(B))
# (경로, 내용, 쓰는 회차, 실습편 #01 묶음, 변수 이름)
DATASETS = [
 ('Revolution/Bank_customers_data.csv', '신용카드 고객 20열과 이탈 여부', '01 04 05 06 07 10', 'A', 'bank'),
 ('Revolution/insurance.csv', '나이·성별·BMI·자녀·흡연·지역과 보험료', '02 09 10 12 14', 'A B', 'insurance'),
 ('Revolution/travel insurance.csv', '여행자 보험 가입 정보와 보험금 청구 여부', '07 14', 'A B D', 'travel'),
 ('Revolution/DirectMarketing.csv', '쇼핑몰 고객의 연봉·구매 이력과 연간 소비액', '09', 'A', 'marketing'),
 ('Revolution2/Website Phishing.csv', '웹사이트 특성 9개와 피싱 여부', '02', 'B', 'phishing'),
 ('Revolution2/insurance_claims.csv', '자동차 보험 청구와 사기 신고 여부', '', 'B', 'claims'),
 ('Revolution3/portfolio_data.csv', '아마존·도미노·비트코인·넷플릭스 일별 종가', '03 11 12 13', 'C', 'portfolio'),
 ('Revolution3/new_portfolio_data.csv', '아마존·도미노·구글·넷플릭스 일별 종가', '', 'C', 'portfolio_new'),
 ('Revolution3/international_portfolio_data.csv', '다우·VIX·코스피·금·달러 등 2020년 지표', '12 14', 'C', 'intl'),
 ('Revolution4/loan_data_description.csv', 'LendingClub 대출 데이터 사전(열 설명)', '03', 'D E', 'loan_dict'),
 ('Revolution4/bank_customers.csv', '은행 고객 데이터 — 열 이름 줄 없음(품질 진단용)', '14', 'D', 'bank_r4'),
 ('Revolution4/direct_marketimg.csv', '이름과 달리 은행 고객 데이터 — 위 파일과 바이트까지 같음', '14', 'D', 'bank_r4_copy'),
 ('Revolution5/company_bankruptcy.csv', '회사 재무 비율 95개와 부도 여부', '10', 'E', 'bankrupt'),
 ('Revolution6/Financial_Sentiment_Analysis.csv', '금융 뉴스 문장과 감성 라벨', '14', 'F', 'sentiment'),
 ('Revolution6/text_similarity_train.csv', '두 종목 설명문이 같은 증권인지(학습용)', '', 'F', 'sim_train'),
 ('Revolution6/text_similarity_test.csv', '두 종목 설명문 비교(시험용)', '', 'F', 'sim_test'),
 ('Revolution6/ratings_small.csv', '영화 평점 10만 건(추천 실습용)', '', 'F', 'ratings'),
]
DUPS = [('Revolution2/insurance.csv', 'Revolution/insurance.csv'), ('Revolution2/travel insurance.csv', 'Revolution/travel insurance.csv'),
        ('Revolution4/travel insurance.csv', 'Revolution/travel insurance.csv')]
NOHEAD = {'Revolution4/bank_customers.csv', 'Revolution4/direct_marketimg.csv'}

def _size(n):
    return f'{n / 1048576:.1f}MB' if n >= 1048576 else f'{max(1, round(n / 1024))}KB'

def _scan():
    """data/ 폴더의 실제 파일에서 행·열·크기를 센다(빌드할 때마다 다시 셈)."""
    import csv
    out = {}
    for path, *_ in DATASETS:
        fp = os.path.join(ROOT, 'data', path)
        if not os.path.exists(fp): continue
        with open(fp, newline='', encoding='utf-8', errors='replace') as fh:
            rd = csv.reader(fh); first = next(rd); n = sum(1 for _ in rd)
        out[path] = dict(rows=n + (1 if path in NOHEAD else 0), cols=len(first), size=_size(os.path.getsize(fp)))
    return out
SCAN = _scan()

def _url(path):
    return RAW + path.replace(' ', '%20')

def load_code(path, var):
    kw = ', header=None' if path in NOHEAD else ''
    return f"import pandas as pd\n{var} = pd.read_csv('{_url(path)}'{kw})\n{var}.head()"

def all_code():
    o = ['# 핀데이터 데이터센터 1F — 실습 데이터 한꺼번에 받기 (Colab 셀에 붙여 넣고 실행)', 'import pandas as pd',
         f"BASE = '{RAW}'", 'def load(path, **kw):', "    return pd.read_csv(BASE + path.replace(' ', '%20'), **kw)", '']
    for path, _, eps, _, var in DATASETS:
        kw = ', header=None' if path in NOHEAD else ''
        o.append(f"{var} = load('{path}'{kw})")
    o.append('')
    o.append('for name, df in [' + ', '.join(f"('{v}', {v})" for *_, v in DATASETS) + ']:')
    o.append("    print(f'{name:14s} {df.shape[0]:>7,}행 x {df.shape[1]:>3}열')")
    return '\n'.join(o)

def _eps_links(eps):
    o = []
    for k in eps.split():
        g = BYKEY.get(k)
        if g: o.append(f'<a href="{g["file"]}" style="--c:{g["color"]}" title="{e(g["ep"])} · {e(g["title"])}">{e(g["label"])}</a>')
    return ''.join(o)

def _ds_item(path, desc, eps, ho, var):
    sc = SCAN.get(path, {})
    folder, name = path.split('/', 1)
    meta = f'{folder} · {sc["rows"]:,}행 × {sc["cols"]}열 · {sc["size"]}' if sc else folder
    ho_t = f'<span class="tw-ho" title="실습편 #01 묶음">실습 {e(ho.replace(" ", "·"))}</span>' if ho else ''
    return (f'<li class="tw-ds"><div class="tw-dsi"><b>{e(name)}</b><span>{e(desc)}</span><small>{e(meta)}</small>'
            f'<p class="tw-fls">{_eps_links(eps)}{ho_t}</p></div><div class="tw-act">'
            f'<button type="button" data-copy="{e(load_code(path, var))}" title="pandas로 불러오는 코드를 복사해 Colab 셀에 붙여 넣으세요">Colab 코드 복사</button>'
            f'<a href="{_url(path)}" target="_blank" rel="noopener" download>CSV 받기</a></div></li>')

def _inventory():
    items = ''.join(_ds_item(*d) for d in DATASETS)
    dup = ''.join(f'<li><code>{e(a)}</code> = <code>{e(b)}</code></li>' for a, b in DUPS)
    tot = sum(v['rows'] for v in SCAN.values())
    return (f'<p class="tw-tip">파일 {len(DATASETS)}개 · 모두 {tot:,}행. <a href="https://github.com/fintech-data" target="_blank" rel="noopener">fintech-data</a>의 공개 데이터를 이 저장소 <code>data/</code>로 복사했어요. '
            '<b>B1·B2…</b>는 그 데이터를 쓰는 지하 층(회차), <b>실습 A~F</b>는 실습편 #01 묶음이에요. 행·열 수는 빌드할 때 파일에서 직접 셉니다.</p>'
            f'<ol class="tw-dsl">{items}</ol>'
            f'<details class="tw-dup"><summary>같은 내용이라 내역서에서 뺀 사본 {len(DUPS)}개</summary><ul>{dup}</ul></details>'
            '<p class="tw-note">Git LFS로 올라간 대용량 파일(loan.csv, 뉴스·영화 원본)은 이 저장소에 넣지 않았어요. 실습편 #01의 묶음 내려받기나 fintech-data 원 저장소에서 받으세요.</p>')

def _colab():
    nbs = []
    for f in FLOORS[1:]:
        stem = f['file'][:-5]
        if os.path.exists(os.path.join(ROOT, 'notebooks', stem + '.ipynb')):
            nbs.append(f'<li><a href="{COLAB_NB}notebooks/{stem}.ipynb" target="_blank" rel="noopener"><span class="tw-badge" style="--c:{f["color"]}">{e(f["label"])}</span><b>{e(f["ep"])} 노트북 ↗</b><span>{e(f["title"])}</span></a></li>')
    code = all_code()
    return (f'<ol class="tw-steps"><li><b>① 새 노트 열기</b> <a class="tw-btn" href="{COLAB_NEW}" target="_blank" rel="noopener">Colab 새 노트 열기 ↗</a></li>'
            '<li><b>② 코드 붙여 넣기</b> 아래 코드를 복사해 첫 셀에 붙여 넣으면 실습 데이터 전부가 표(DataFrame)로 들어옵니다. 하나만 필요하면 「데이터 내역서」에서 그 파일의 코드만 복사하세요.'
            f'<div class="tw-code"><button type="button" data-copy="{e(code)}">전체 코드 복사</button><pre>{e(code)}</pre></div></li>'
            '<li><b>③ 실행</b> 셀 왼쪽 ▶ 또는 Shift+Enter. 파일을 내려받아 올릴 필요 없이 이 저장소에서 바로 읽어 옵니다.</li></ol>'
            '<h3>회차 노트북을 Colab에서 바로 열기</h3>'
            f'<ol class="tw-dir tw-nb">{"".join(nbs)}</ol>'
            '<p class="tw-tip">실제 데이터로 처음부터 끝까지 해 보는 <a href="hands_on_01.html">실습편 #01</a>(A~F 여섯 묶음)의 노트북도 그 쪽에서 Colab으로 열 수 있어요.</p>')

def _floor_data(f):
    """회차 층: 이 층에서 쓰는 데이터(1층 데이터 센터에서 받아 옴)."""
    use = [d for d in DATASETS if f['key'] in d[2].split()]
    stem = f['file'][:-5]
    nb = os.path.exists(os.path.join(ROOT, 'notebooks', stem + '.ipynb'))
    if not use and not nb:
        return '<h3>이 층에서 쓰는 데이터</h3><p class="tw-tip">앞 층들에서 쓴 데이터는 <a href="index.html#tower">1F 데이터 센터</a>의 데이터 내역서에서 모두 받을 수 있어요.</p>'
    li = ''.join(f'<li><div><code>{e(d[0].split("/", 1)[1])}</code><span>{e(d[1])}</span></div><button type="button" data-copy="{e(load_code(d[0], d[4]))}">코드 복사</button></li>' for d in use)
    nbl = f'<a class="tw-btn" href="{COLAB_NB}notebooks/{stem}.ipynb" target="_blank" rel="noopener">이 회차 노트북 Colab에서 열기 ↗</a>' if nb else ''
    return ('<h3>이 층에서 쓰는 데이터</h3><p class="tw-tip">1F 데이터 센터에서 엘리베이터로 내려온 데이터예요. 코드를 복사해 Colab 셀에 붙여 넣으면 바로 읽힙니다.</p>'
            f'<ul class="tw-use">{li}</ul>{nbl}')

# ── 시아·모아의 데이터 실습 카드(ahnboat_lab_cover_status practice_cards.html) · 랩타운 지하 3층 데이터 실습실 ──
PC_PAGE = 'https://adminmrobo.github.io/ahnboat_lab_cover_status/practice_cards.html'
LT_B3 = 'https://adminmrobo.github.io/ahn_boat_lab_town/?floor=B3'
def _pcards():
    try:
        import practice_cards_data as PCD
    except Exception:
        return []
    cat = [k for k, _ in PCD.CATS]; lev = dict(PCD.LEVELS)
    cs = sorted(PCD.L, key=lambda c: (c['level'], cat.index(c['cat'])))
    return [dict(no=f'P-{i + 1:02d}', key=c['key'], short=c['short'], level=c['level'], lname=lev[c['level']], floors=c['floors']) for i, c in enumerate(cs)]
PCARDS = _pcards()

def _pc_links():
    return (f'<div class="tw-pcs"><a class="tw-pcl" href="{PC_PAGE}?all=1" target="_blank" rel="noopener"><i>🎫</i><b>시아·모아의 데이터 실습 카드</b><span>여기 데이터로 다른 연구실 콘텐츠의 모델을 직접 검증하는 카드 {len(PCARDS)}장</span></a>'
            f'<a class="tw-pcl b3" href="{LT_B3}" target="_blank" rel="noopener"><i>🛗</i><b>랩타운 지하 3층 데이터 실습실</b><span>하루·모아가 안내하고 X1~X3가 실습 조교로 도와요</span></a></div>')

def _floor_cards(f):
    cs = [c for c in PCARDS if f['key'] in c['floors']]
    if not cs: return ''
    li = ''.join(f'<li><div><code>{c["no"]}</code><span>{e(c["short"])} · Lv.{c["level"]} {e(c["lname"])}</span></div><a class="tw-open" href="{PC_PAGE}?all=1#{c["key"]}" target="_blank" rel="noopener">카드 열기 ↗</a></li>' for c in cs)
    return f'<h3>이 층과 이어진 실습 카드</h3><p class="tw-tip">시아·모아의 데이터 실습 카드에서 이 층의 데이터로 다른 연구실의 모델을 검증해 봐요.</p><ul class="tw-use">{li}</ul>'

def _data(cur):
    fl = [dict(key=f['key'], label=f['label'], dept=f['dept'], en=f['en'], branch=f['branch'], title=f['title'], ep=f['ep'], file=f['file'],
               biz=f['biz'], color=f['color'], rooms=[dict(id=a, name=b, sec=c) for a, b, c in f['rooms']]) for f in FLOORS]
    return dict(cur=cur, company=COMPANY, floors=fl)

def _route_items(f):
    o = []
    for i, (a, b, c) in enumerate(f['rooms']):
        tag = 'EV' if i == 0 else str(i)
        o.append(f'<li data-i="{i}"><a href="#{a}"><i>{tag}</i><b>{e(b)}</b><span>{e(c)}</span></a></li>')
    return ''.join(o)

def _panel_floor(f):
    i = KEYS.index(f['key'])
    up = FLOORS[i - 1] if i > 1 else None            # B1의 위는 1층 데이터 센터(가운데 버튼)
    dn = FLOORS[i + 1] if i + 1 < len(FLOORS) else None
    el = [f'<a class="up" href="{up["file"]}" title="{e(up["title"])}">▲ {e(floor_name(up))}</a>' if up else '<span class="up off">▲ 바로 위가 1F</span>',
          '<a class="lob" href="index.html">1F 데이터 센터</a>',
          f'<a class="dn" href="{dn["file"]}" title="{e(dn["title"])}">▼ {e(floor_name(dn))}</a>' if dn else '<span class="dn off">▼ 여기가 최하층</span>']
    first = '엘리베이터에서 내리면 안내 데스크(3줄 요약)부터 들러요. 걷는 사람 표시가 둘러보는 순서를 따라 움직입니다.'
    return (f'<aside class="tw-panel" aria-label="{e(f["label"])} 층 안내">\n'
            f'<p class="tw-co"><b>{e(COMPANY["ko"])}</b> {e(COMPANY["hq"])} · <span>{e(COMPANY["en"])}</span></p>\n'
            f'<div class="tw-fl"><span class="tw-badge" style="--c:{f["color"]}">{e(f["label"])}</span><div><h2>{e(f["dept"])}</h2><p class="tw-en">{e(f["en"])} · 지하 {e(f["label"][1:])}층 · {e(f["branch"])}</p></div></div>\n'
            f'<p class="tw-ep"><b>{e(f["ep"])}</b> {e(f["title"])}</p>\n'
            f'<p class="tw-biz">{e(f["biz"])}</p>\n'
            f'<nav class="tw-elev" aria-label="엘리베이터 — 층 이동">{"".join(el)}</nav>\n'
            f'<h3>이 층 둘러보는 순서</h3>\n<p class="tw-tip">{first}</p>\n<ol class="tw-route">{_route_items(f)}</ol>\n'
            f'{_floor_data(f)}\n{_floor_cards(f)}\n</aside>')

def _panel_index(f):
    rows = [f'<li data-k="00" class="here"><a href="#three"><span class="tw-badge" style="--c:{f["color"]}">1F</span><b>데이터 센터 · 안내 데스크</b><span>지금 계신 곳 · 이 목차 쪽</span></a></li>']
    for g in FLOORS[1:]:
        rows.append(f'<li data-k="{g["key"]}"><a href="{g["file"]}"><span class="tw-badge" style="--c:{g["color"]}">{e(g["label"])}</span><b>{e(g["dept"])}</b><span>{e(g["ep"])} · {e(g["title"])}</span></a></li>')
    return (f'<aside class="tw-panel tw-dc" aria-label="1F 데이터 센터 안내">\n'
            f'<p class="tw-co"><b>{e(COMPANY["ko"])}</b> {e(COMPANY["hq"])} · <span>{e(COMPANY["en"])}</span></p>\n'
            f'<div class="tw-fl"><span class="tw-badge" style="--c:{f["color"]}">1F</span><div><h2>데이터 센터</h2><p class="tw-en">Data Center Desk · 지상 1층 · 분석 부서는 아래층(B1~B15)</p></div></div>\n'
            f'{_pc_links()}\n'
            '<div class="tw-tabs" role="tablist" aria-label="1층 데이터 센터 창구">'
            '<button type="button" role="tab" id="twt-inv" aria-controls="twp-inv" aria-selected="true">데이터 내역서</button>'
            '<button type="button" role="tab" id="twt-colab" aria-controls="twp-colab" aria-selected="false" tabindex="-1">Colab으로 받기</button>'
            '<button type="button" role="tab" id="twt-dir" aria-controls="twp-dir" aria-selected="false" tabindex="-1">아래층 안내</button></div>\n'
            f'<div class="tw-pane" role="tabpanel" id="twp-inv" aria-labelledby="twt-inv">{_inventory()}</div>\n'
            f'<div class="tw-pane" role="tabpanel" id="twp-colab" aria-labelledby="twt-colab" hidden>{_colab()}</div>\n'
            '<div class="tw-pane" role="tabpanel" id="twp-dir" aria-labelledby="twt-dir" hidden>'
            f'<p class="tw-biz">{e(COMPANY["motto"])}. 지상 1층에서 데이터를 받아, 엘리베이터로 내려가며 분석합니다. 지하 1~7층이 1부, 지하 8층 중간 점검실을 지나 지하 9~14층이 2부, 가장 깊은 지하 15층 코어 볼트에서 기말 점검을 해요. 건물의 층을 누르거나 아래에서 골라 내려가세요.</p>'
            f'<ol class="tw-dir">{"".join(rows)}</ol><p class="tw-note">{e(COMPANY["note"])}</p></div>\n</aside>')

def tower_html(key):
    f = BYKEY[key]
    idx = key == '00'
    panel = _panel_index(f) if idx else _panel_floor(f)
    tools = ('<button type="button" data-v="b" class="on">건물 단면</button><button type="button" data-v="spin" aria-pressed="true">자동 회전</button>' if idx else
             '<button type="button" data-v="b">건물 단면</button><button type="button" data-v="p" class="on">이 층 평면</button>')
    hint = '드래그로 돌려 보고 지하 층을 누르면 안내 카드가 열려요' if idx else '방을 누르면 그 자리로 내려갑니다 · 드래그로 돌려 보기'
    cap = (f'{COMPANY["ko"]} 데이터센터 3D 단면: 지상 1층 데이터 센터 아래로 지하 1층부터 지하 15층 코어 볼트까지, 층마다 한 부서(회차)' if idx else
           f'{COMPANY["ko"]} 데이터센터 3D 단면에서 {f["label"]} {f["dept"]}을(를) 땅속에서 꺼내 보여 주는 층 평면')
    data = json.dumps(_data(key), ensure_ascii=False).replace('</', '<\\/')
    imap = json.dumps({'imports': {'three': f'https://cdn.jsdelivr.net/npm/three@{THREE_VER}/build/three.module.js',
                                   'three/addons/': f'https://cdn.jsdelivr.net/npm/three@{THREE_VER}/examples/jsm/'}})
    return f'''<!--tower:start-->
<style>
{CSS}
</style>
<section class="tower{' tw-idx' if idx else ''}" id="tower" data-floor="{key}" aria-label="{e(COMPANY['ko'])} 데이터센터 — 건물 안내">
<div class="tw-stage" role="img" aria-label="{e(cap)}">
<div class="tw-cv" aria-hidden="true"></div><div class="tw-labels" aria-hidden="true"></div>
<div class="tw-tools">{tools}</div>
<p class="tw-hint">{hint}</p>
<div class="tw-card" hidden></div>
<div class="tw-err" hidden>3D 데이터센터를 불러오지 못했습니다(인터넷 연결 · WebGL 확인). 옆 안내판으로 그대로 이동하고 데이터를 받을 수 있어요.</div>
<div class="tw-load">데이터센터를 여는 중…</div>
</div>
{panel}
</section>
<script type="application/json" id="towerData">{data}</script>
<script type="importmap">{imap}</script>
<script type="module">
{JS}
</script>
<!--tower:end-->
'''

NAV_LINK = '<a href="#tower">건물 안내</a>'
