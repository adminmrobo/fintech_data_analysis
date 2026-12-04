# -*- coding: utf-8 -*-
"""시아·모아의 데이터 실습 카드 — ahnboat.xyz의 연구실 콘텐츠를 이 저장소의 실제 금융 데이터로 검증하는 카드 자료.

L 한 줄 = 카드 한 장(연결된 콘텐츠 하나). build_practice_cards.py가 코드를 실제로 돌려 결과를 붙이고
ahnboat_lab_cover_status/data/practice_cards.json으로 내보낸다(홈 막대·전체보기, 랩타운 지하 3층 실습실이 읽음).
- level: 1 입문 · 2 기초 · 3 중급 · 4 실전 / cat: 분야
- floors: 이 시리즈에서 이어 볼 지하 층(회차 키)
- data: 내려받을 실습 데이터(data/ 아래 경로)
- code: 그 페이지에서 배운 것을 실제 금융 데이터로 검증하는 Colab 코드(빌드 때 로컬 데이터로 실제로 돌려 확인)
"""
RAW = 'https://raw.githubusercontent.com/adminmrobo/fintech_data_analysis/main/data/'
SITE = 'https://adminmrobo.github.io/fintech_data_analysis/'

CATS = [('cls', '분류 · 사기 탐지'), ('ins', '보험'), ('reg', '회귀'), ('mkt', '시계열 · 시장'), ('biz', '시각화 · 업무')]
LEVELS = [(1, '입문'), (2, '기초'), (3, '중급'), (4, '실전')]

L = []
def add(**k): L.append(k)

add(key='phishing', level=3, short='피싱 사이트 탐지', cat='cls', repo='catch_phishing', title='가짜 사이트를 잡아라 — 피싱 사이트 탐지 연구실',
    url='https://adminmrobo.github.io/catch_phishing/', inject=['index.html', 'ch6_practice.html'],
    floors=['02', '07'], data=['Revolution2/Website Phishing.csv'],
    same='이 연구실과 똑같은 UCI 피싱 데이터 1,353개가 지하 데이터센터에도 있어요.',
    task='세 출전 모델을 층화 5겹 교차검증으로 다시 재 보기',
    sia='피싱 연구실에서는 시험지 20%를 한 번 봉인해서 쟀죠. 이번엔 시험지를 다섯 번 바꿔 가며 재 볼 거예요. 판정 기준은 macro-F1, 세 등급(정상·의심·피싱)을 똑같이 대접하는 점수예요.',
    moa='다섯 번 잰 점수가 고르게 나오면 그 모델은 운이 아니라 실력이에요. 점수가 크게 흔들리면 2층(B2) 「라벨 오류」 이야기도 같이 보세요!',
    look='모델마다 다섯 번의 macro-F1 평균과 흔들림(표준편차). 평균이 높고 흔들림이 작은 쪽이 믿을 만해요.',
    edu='대회 4장(예선)을 끝낸 뒤 과제로: "봉인 시험 1회 점수와 5겹 평균이 얼마나 다른가"를 조별로 비교하게 합니다.',
    work='탐지 모델을 운영에 올리기 전, 한 번 나눈 점수 대신 교차검증 평균과 편차를 보고서에 함께 적습니다.',
    code='''import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import GradientBoostingClassifier
df = pd.read_csv('{RAW}Revolution2/Website%20Phishing.csv')
X, y = df.drop(columns='Result'), df['Result']
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
for name, m in [('시아 · 로지스틱', LogisticRegression(max_iter=2000)),
                ('모아 · 결정나무', DecisionTreeClassifier(random_state=0)),
                ('하루 · 부스팅', GradientBoostingClassifier(random_state=0))]:
    s = cross_val_score(m, X, y, cv=cv, scoring='f1_macro')
    print(f'{name:10s} macro-F1 평균 {s.mean():.3f} · 흔들림 {s.std():.3f}')''')

add(key='ins_cls1', level=2, short='여행자보험 청구 예측', cat='ins', repo='insurtech__case_classification_model_01', title='인슈어테크 #1 — 여행자보험 청구 예측 분류 모델',
    url='https://adminmrobo.github.io/insurtech__case_classification_model_01/', inject=['index.html', '4_threshold_lab.html'],
    floors=['07', '14'], data=['Revolution/travel insurance.csv'],
    same='이 교재의 여행자보험 63,326건이 지하 데이터센터의 travel insurance.csv와 같은 데이터예요.',
    task='"모두 청구 안 함" 기준선과 임계값을 바꾼 모델을 숫자로 비교하기',
    sia='청구는 1.5%뿐이라 "아무도 청구 안 한다"고만 해도 정확도가 98%를 넘어요. 그래서 판정 기준은 정확도가 아니라 재현율(진짜 청구 중 잡은 비율)과 정밀도예요.',
    moa='임계값을 낮출수록 재현율은 오르고 정밀도는 내려가요. 우리 팀이 감당할 수 있는 확인 건수에 맞는 지점을 고르면 성공이에요!',
    look='기준선의 정확도와 재현율(0), 그리고 임계값 0.5 · 0.3 · 0.1에서 재현율·정밀도가 어떻게 맞바뀌는지.',
    edu='1편(정확도의 함정) 직후에 이 코드를 돌려 학생이 98%의 정체를 직접 확인하게 하고, 4편 임계값 실험실로 넘어갑니다.',
    work='청구·사기처럼 드문 사건 모델은 정확도 대신 "확인 가능한 건수당 잡은 건수"로 임계값을 정하고 기록합니다.',
    code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score, precision_score
df = pd.read_csv('{RAW}Revolution/travel%20insurance.csv')
y = (df['Claim'] == 'Yes').astype(int)
X = pd.get_dummies(df[['Agency', 'Product Name', 'Duration', 'Net Sales', 'Age']], drop_first=True)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
print(f'기준선(모두 청구 안 함) 정확도 {1 - yte.mean():.3f} · 재현율 0.000')
p = LogisticRegression(max_iter=3000, class_weight='balanced').fit(Xtr, ytr).predict_proba(Xte)[:, 1]
for t in (0.5, 0.3, 0.1):
    h = (p >= t).astype(int)
    print(f'임계값 {t}: 정확도 {accuracy_score(yte, h):.3f} · 재현율 {recall_score(yte, h):.3f} · 정밀도 {precision_score(yte, h, zero_division=0):.3f}')''')

add(key='ins_cls2', level=3, short='청구 예측 실전 · 5겹', cat='ins', repo='insurtech__case_classification_model_02', title='인슈어테크 #2 실전 — 5-Fold와 조건부 정확도',
    url='https://adminmrobo.github.io/insurtech__case_classification_model_02/', inject=['index.html', '2_conditional_accuracy.html'],
    floors=['07', '14'], data=['Revolution/travel insurance.csv'],
    same='실전편이 쓰는 여행자보험 데이터가 지하 데이터센터에 그대로 있어요. 14층(B14)에서 이 데이터의 품질 문제도 진단해요.',
    task='청구자만 · 미청구자만 맞힌 비율을 5겹으로 재고, 데이터 품질부터 점검하기',
    sia='먼저 데이터 건강검진부터 해요. 성별 결측, 118세, 음수 여행 기간을 세어 본 다음에 모델을 재요. 판정 기준은 청구자만 맞힌 비율(민감도)과 미청구자만 맞힌 비율(특이도)이에요.',
    moa='다섯 번 모두 두 비율이 함께 괜찮으면 통과예요. 한쪽만 높으면 "성능"이라고 부르면 안 돼요!',
    look='품질 문제 건수, 그리고 5겹마다 민감도·특이도. 두 숫자의 평균과 가장 나쁜 겹을 같이 봅니다.',
    edu='2편 수업 전에 품질 점검 줄만 먼저 돌리고, "이 데이터를 그대로 믿어도 될까?" 토론으로 시작합니다.',
    work='모델 보고서에 전체 정확도 대신 그룹별(청구/미청구) 성적과 데이터 품질 점검 결과를 함께 첨부합니다.',
    code='''import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.ensemble import RandomForestClassifier
df = pd.read_csv('{RAW}Revolution/travel%20insurance.csv')
print('성별 결측', df['Gender'].isna().sum(), '· 나이 118세', (df['Age'] == 118).sum(), '· 음수 기간', (df['Duration'] < 0).sum())
y = (df['Claim'] == 'Yes').astype(int).values
X = pd.get_dummies(df[['Agency', 'Product Name', 'Duration', 'Net Sales', 'Age']], drop_first=True).values
for k, (tr, te) in enumerate(StratifiedKFold(5, shuffle=True, random_state=0).split(X, y), 1):
    m = RandomForestClassifier(200, class_weight='balanced_subsample', min_samples_leaf=20, random_state=0, n_jobs=-1).fit(X[tr], y[tr])
    h = m.predict(X[te])
    sens = (h[y[te] == 1] == 1).mean(); spec = (h[y[te] == 0] == 0).mean()
    print(f'{k}겹: 청구자만 맞힘 {sens:.3f} · 미청구자만 맞힘 {spec:.3f}')''')

add(key='ins_reg1', level=2, short='의료비 회귀 모델', cat='ins', repo='insurtech__case_regreesion_model_01', title='인슈어테크 #3 — 건강보험 의료비 회귀 모델',
    url='https://adminmrobo.github.io/insurtech__case_regreesion_model_01/', inject=['index.html', '3_five_models.html'],
    floors=['09', '10', '12'], data=['Revolution/insurance.csv'],
    same='이 교재의 건강보험 1,337명은 지하 데이터센터 insurance.csv(1,338행)에서 중복 한 줄을 뺀 것과 같아요.',
    task='"모두에게 평균" 기준선 → 선형 회귀 → 흡연×BMI 특성 하나 더하기',
    sia='교재처럼 먼저 중복 한 줄을 지우고, 평균만 말하는 기준선부터 재요. 판정 기준은 시험 데이터의 MAE(평균 몇 달러 빗나갔나)와 R²예요.',
    moa='10층(B10)에서 본 것처럼 "흡연이면서 비만" 특성 하나가 모델 교체보다 크게 듣는지 확인해 봐요. 빗나감이 확 줄면 성공!',
    look='세 줄의 MAE와 R². 기준선보다 얼마나 나아졌는지, 특성 하나가 얼마나 보탰는지.',
    edu='3편(모델 다섯) 전에 돌려서, "복잡한 모델 vs 좋은 특성 하나" 가설을 세우고 3편에서 확인하게 합니다.',
    work='견적 모델을 고칠 때 모델부터 바꾸지 말고, 업무 지식으로 만든 특성(교호작용)을 먼저 시험합니다.',
    code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
df = pd.read_csv('{RAW}Revolution/insurance.csv').drop_duplicates()
X = pd.get_dummies(df.drop(columns='charges'), drop_first=True).astype(float)
X2 = X.assign(smoke_obese=X['smoker_yes'] * (X['bmi'] >= 30))
y = df['charges']
for name, XX in [('선형 회귀', X), ('+ 흡연×비만', X2)]:
    Xtr, Xte, ytr, yte = train_test_split(XX, y, test_size=0.25, random_state=0)
    if name == '선형 회귀':
        print(f'기준선(평균) MAE ${mean_absolute_error(yte, [ytr.mean()] * len(yte)):,.0f}')
    p = LinearRegression().fit(Xtr, ytr).predict(Xte)
    print(f'{name:10s} MAE ${mean_absolute_error(yte, p):,.0f} · R² {r2_score(yte, p):.3f}')''')

add(key='ins_reg2', level=3, short='그룹별 오차 · 5겹', cat='ins', repo='insurtech__case_regreesion_model_02', title='인슈어테크 #4 실전 — 그룹별 오차와 5-Fold',
    url='https://adminmrobo.github.io/insurtech__case_regreesion_model_02/', inject=['index.html', '2_group_errors.html'],
    floors=['09', '12'], data=['Revolution/insurance.csv'],
    same='실전편의 의료비 데이터도 지하 데이터센터의 insurance.csv예요.',
    task='흡연자 · 비흡연자 그룹별 MAE를 5겹으로 재기',
    sia='전체 MAE 하나로는 누가 손해를 보는지 안 보여요. 판정 기준은 흡연자 그룹과 비흡연자 그룹의 MAE를 따로 재는 거예요.',
    moa='그룹 사이 차이가 크면 "평균 성능"이 한쪽 고객을 가리고 있다는 뜻이에요. 12층(B12) 상자그림으로 꼬리도 같이 봐요!',
    look='겹마다 흡연자 MAE와 비흡연자 MAE. 두 숫자가 몇 배 차이 나는지.',
    edu='2편에서 "전체 점수가 같은데 그룹 점수가 다른 두 모델" 토론의 실제 숫자로 씁니다.',
    work='가격·심사 모델은 고객 그룹별 오차를 따로 보고 공정성·손실 위험을 함께 점검합니다.',
    code='''import pandas as pd
from sklearn.model_selection import KFold
from sklearn.ensemble import GradientBoostingRegressor
df = pd.read_csv('{RAW}Revolution/insurance.csv').drop_duplicates().reset_index(drop=True)
X = pd.get_dummies(df.drop(columns='charges'), drop_first=True).astype(float); y = df['charges']
for k, (tr, te) in enumerate(KFold(5, shuffle=True, random_state=0).split(X), 1):
    p = GradientBoostingRegressor(random_state=0).fit(X.iloc[tr], y.iloc[tr]).predict(X.iloc[te])
    err = (y.iloc[te] - p).abs(); sm = X.iloc[te]['smoker_yes'] == 1
    print(f'{k}겹: 흡연자 MAE ${err[sm].mean():,.0f} · 비흡연자 MAE ${err[~sm].mean():,.0f}')''')

add(key='anomaly', level=4, short='이상 탐지 다섯 도구', cat='cls', repo='anomaly_detection_tatics', title='평소와 다른 한 건 찾기 — 이상 탐지의 다섯 도구',
    url='https://adminmrobo.github.io/Anomaly_detection_tatics/', inject=['index.html'],
    floors=['10', '14'], data=['Revolution5/company_bankruptcy.csv'],
    same='이 연구실의 예시 데이터는 하루가 만든 가상 데이터예요. 이번엔 진짜 정답(부도 여부)이 붙은 회사 6,819개로 확인해요.',
    task='정답을 숨긴 채 Z 점수 · 고립 숲으로 "먼저 볼 회사"를 고르고, 정답과 맞춰 보기',
    sia='부도 회사는 3.2%예요. 정답표를 덮고 점수만으로 상위 100곳을 고른 다음, 그중 진짜 부도가 몇 곳인지 세요. 판정 기준은 "아무나 100곳"(약 3곳)보다 얼마나 많이 잡았나예요.',
    moa='상위 100곳 안에 부도 회사가 여러 배 많이 들어 있으면, 정답표 없이도 우선순위를 세울 수 있다는 증거예요!',
    look='도구마다 상위 100곳 중 실제 부도 수, 그리고 무작위로 골랐을 때의 기대값(약 3.2곳).',
    edu='가상 데이터 실험(③칸)을 본 뒤 실제 데이터로 같은 순서를 밟게 해, "가상에서 되던 도구가 실제에서도 되는가"를 묻습니다.',
    work='감사·여신 점검 인력이 정해져 있을 때, 점수 상위 N건의 적중률을 무작위 대비 몇 배인지로 보고합니다.',
    code='''import pandas as pd, numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import RobustScaler
df = pd.read_csv('{RAW}Revolution5/company_bankruptcy.csv'); df.columns = df.columns.str.strip()
y = df.pop('Bankrupt?'); X = RobustScaler().fit_transform(df)
X = np.clip(X, -20, 20)
z = np.abs(X).max(axis=1)                                   # 칸마다 Z 점수 중 가장 큰 값
iso = -IsolationForest(n_estimators=300, random_state=0).fit(X).score_samples(X)
print(f'무작위 100곳의 기대 부도 수 {y.mean() * 100:.1f}곳')
for name, s in [('Z 점수', z), ('고립 숲', iso)]:
    top = np.argsort(-s)[:100]
    print(f'{name:6s} 상위 100곳 중 실제 부도 {int(y.iloc[top].sum())}곳')''')

add(key='adversarial', level=4, short='적대적 데이터 방어', cat='cls', repo='my_article_04_adversarial_finance_attack', title='금융 이상탐지 모델 보안과 적대적 데이터 대응 (안상선, 2024)',
    url='https://adminmrobo.github.io/my_article_04_adversarial_finance_attack/', inject=['01_adversarial_finance.html'],
    floors=['07', '14'], data=['Revolution/Bank_customers_data.csv'],
    same='논문의 핵심 주장 — "통계 필터가 수상한 데이터 묶음을 걸러 낸다" — 를 실제 은행 고객 데이터로 작게 재현해 봐요.',
    task='시험 데이터 일부를 위장(값 흔들기)하고, 모델 재현율 변화와 KS 검정의 경보를 비교하기',
    sia='먼저 깨끗한 시험 데이터에서 이탈 고객 재현율을 재요. 다음엔 거래 금액·횟수를 슬쩍 바꾼 위장 묶음을 넣고 다시 재요. 판정 기준은 재현율이 얼마나 떨어지고, KS 검정이 위장을 알아채는지(p값 < 0.05)예요.',
    moa='재현율이 떨어졌는데 KS 경보가 울리면, 모델을 고치기 전에 들어오는 데이터부터 막을 수 있다는 뜻이에요!',
    look='깨끗한 데이터와 위장 데이터의 재현율, 그리고 두 열의 KS 검정 p값.',
    edu='논문 6절(통계 필터링 대결)을 읽기 전에 돌려 학생이 "모델이 아니라 입력을 검사한다"는 발상을 먼저 체험하게 합니다.',
    work='운영 중인 탐지 모델 앞단에 입력 분포 점검(KS 등)을 두고, 경보가 울리면 사람 검토로 넘기는 절차를 설계합니다.',
    code='''import pandas as pd, numpy as np
from scipy.stats import ks_2samp
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import recall_score
df = pd.read_csv('{RAW}Revolution/Bank_customers_data.csv')
y = (df['Attrition_Flag'] == 'Attrited Customer').astype(int)
X = df.select_dtypes('number').drop(columns=['CLIENTNUM'] + [c for c in df if c.startswith('Naive')], errors='ignore')
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
m = RandomForestClassifier(300, random_state=0, n_jobs=-1).fit(Xtr, ytr)
print(f'깨끗한 시험 데이터 재현율 {recall_score(yte, m.predict(Xte)):.3f}')
bad = Xte.copy(); r = np.random.default_rng(0)
bad['Total_Trans_Ct'] = bad['Total_Trans_Ct'] * 1.6 + r.normal(0, 5, len(bad))     # 위장: 거래 횟수 부풀리기
bad['Total_Trans_Amt'] = bad['Total_Trans_Amt'] * 1.8
print(f'위장 데이터 재현율 {recall_score(yte, m.predict(bad)):.3f}')
for c in ['Total_Trans_Ct', 'Total_Trans_Amt']:
    print(f'KS 검정 {c}: p값 {ks_2samp(Xtr[c], bad[c]).pvalue:.2e}')''')

add(key='knn_svm', level=2, short='거리로 가르는 분류', cat='cls', repo='knn_svc_svm_lab', title='거리로 가르는 분류 대회 — LDA · KNN · SVM · 커널',
    url='https://adminmrobo.github.io/knn_svc_svm_lab/', inject=['index.html', 'part2_knn.html'],
    floors=['06', '05'], data=['Revolution/Bank_customers_data.csv'],
    same='운동장 지도에서 배운 "가까우면 같은 편"을 실제 은행 고객 10,127명의 이탈 예측에 써 봐요.',
    task='표준화 없이 · 표준화하고 KNN을 비교하고, SVM을 더해 보기',
    sia='거래 횟수(수십 회)와 거래 금액(수천 달러)을 그대로 섞으면 금액이 거리를 독차지해요. 판정 기준은 처음 보는 고객의 이탈을 얼마나 잡았나(재현율)와 균형 정확도예요.',
    moa='표준화 전후 KNN 차이가 작다면, 이 데이터에선 단위보다 "이탈 고객이 적다"는 게 더 큰 문제라는 뜻이에요. 균형을 준 SVM의 재현율과 꼭 비교해 보세요!',
    look='세 모델의 재현율과 균형 정확도. 표준화 전후 KNN의 차이와, 균형 가중을 준 SVM이 바꾼 것.',
    edu='2부(이웃 투표)를 마친 뒤 과제로 내 주고, "거리를 쓰는 모델은 왜 저울부터 맞추나"를 숫자로 설명하게 합니다.',
    work='거리 기반 모델을 쓰기 전 열마다 단위를 확인하고, 표준화 여부를 파이프라인에 고정해 둡니다.',
    code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.metrics import recall_score, balanced_accuracy_score
df = pd.read_csv('{RAW}Revolution/Bank_customers_data.csv')
y = (df['Attrition_Flag'] == 'Attrited Customer').astype(int)
X = df.select_dtypes('number').drop(columns=['CLIENTNUM'] + [c for c in df if c.startswith('Naive')], errors='ignore')
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
for name, m in [('KNN (표준화 없이)', KNeighborsClassifier(15)),
                ('KNN (표준화)', make_pipeline(StandardScaler(), KNeighborsClassifier(15))),
                ('SVM (표준화·균형)', make_pipeline(StandardScaler(), SVC(class_weight='balanced')))]:
    h = m.fit(Xtr, ytr).predict(Xte)
    print(f'{name:14s} 재현율 {recall_score(yte, h):.3f} · 균형 정확도 {balanced_accuracy_score(yte, h):.3f}')''')

add(key='regression', level=2, short='잔차로 읽는 회귀', cat='reg', repo='regression_model_lab_01', title='회귀 예측·분석 대회 — 직선 하나에서 회귀의 가족까지',
    url='https://adminmrobo.github.io/Regression_model_lab_01/', inject=['index.html', 'part3_resid.html'],
    floors=['09', '10'], data=['Revolution/DirectMarketing.csv'],
    same='"빗나감(잔차)을 정직하게 재기"를 쇼핑몰 고객 1,000명의 연간 소비액으로 해 봐요.',
    task='연봉 · 카탈로그 수로 소비액을 맞히고, 잔차가 연봉에 따라 커지는지 보기',
    sia='먼저 결과표(계수와 R²)를 읽고, 그다음 잔차를 연봉 구간별로 나눠 봐요. 판정 기준은 구간마다 잔차의 흩어짐이 비슷한가예요.',
    moa='연봉이 높을수록 잔차가 커진다면 직선 하나로는 부족하다는 신호예요. 9층(B9)의 외삽 이야기와도 이어져요!',
    look='계수(연봉 1달러당 소비 증가), R², 연봉 4구간별 잔차 표준편차.',
    edu='3라운드(잔차가 하는 말) 실습 데이터로 바로 쓸 수 있습니다. 학생에게 구간별 잔차 표를 해석하게 합니다.',
    work='예측 모델의 오차가 고객 규모에 따라 커지면(이분산) 구간별 모델이나 로그 변환을 검토합니다.',
    code='''import pandas as pd
from sklearn.linear_model import LinearRegression
df = pd.read_csv('{RAW}Revolution/DirectMarketing.csv')
X = df[['Salary', 'Mailing']]; y = df['AmountSpent']
m = LinearRegression().fit(X, y)
print(f'연봉 계수 {m.coef_[0]:.4f} · 카탈로그 계수 {m.coef_[1]:.1f} · R² {m.score(X, y):.3f}')
res = y - m.predict(X)
grp = pd.qcut(df['Salary'], 4, labels=['연봉 하위', '중하', '중상', '연봉 상위'])
print(res.groupby(grp, observed=True).std().round(0).rename('잔차 표준편차'))''')

add(key='timeseries', level=3, short='시계열 기준선 대결', cat='mkt', repo='timeseries-trilogy', title='시계열 3부작 — ARIMA와 LSTM',
    url='https://adminmrobo.github.io/timeseries-trilogy/', inject=['00_index.html', '3_3_baseline_first.html'],
    floors=['11', '13'], data=['Revolution3/portfolio_data.csv'],
    same='3부작에서 배운 lookback · window와 "기준선 먼저"를 실제 주가 1,520거래일에 적용해 봐요.',
    task='14일을 돌아보는 회귀 모델과 "내일 = 오늘" 기준선을 마지막 20% 기간에서 겨루기',
    sia='시간 순서대로 앞 80%로 배우고 뒤 20%로 시험해요. 섞으면 미래를 훔쳐보는 반칙이에요. 판정 기준은 다음 날 종가의 MAE예요.',
    moa='기준선을 못 이기면 모델이 나쁜 게 아니라 주가가 원래 그렇게 생긴 거예요. 11층(B11)의 결론과 같은지 확인해 봐요!',
    look='종목마다 기준선 MAE와 lookback 14 모델 MAE. 어느 쪽이 작은지.',
    edu='3-3(기준선 먼저) 수업의 실제 데이터 과제로: "매출 기록에서 되던 것이 주가에서도 되는가"를 비교하게 합니다.',
    work='예측 모델을 도입하기 전 반드시 단순 기준선(직전 값·이동평균)과 같은 시험 기간에서 비교합니다.',
    code='''import pandas as pd, numpy as np
from sklearn.linear_model import LinearRegression
df = pd.read_csv('{RAW}Revolution3/portfolio_data.csv', parse_dates=['Date']).sort_values('Date')
L = 14
for col in ['AMZN', 'DPZ', 'BTC', 'NFLX']:
    s = df[col].values
    X = np.array([s[i - L:i] for i in range(L, len(s))]); y = s[L:]
    cut = int(len(y) * 0.8)
    p = LinearRegression().fit(X[:cut], y[:cut]).predict(X[cut:])
    naive = X[cut:, -1]                                     # 내일 = 오늘
    print(f'{col:4s} 기준선 MAE {np.abs(y[cut:] - naive).mean():9.2f} · lookback {L} 모델 MAE {np.abs(y[cut:] - p).mean():9.2f}')''')

add(key='volatility', level=3, short='주식시장 변동성', cat='mkt', repo='my_article_00_Korean_stockmarket_volatility_study', title='우리나라 주식시장의 변동성 분해 분석 (안상선, 2012)',
    url='https://adminmrobo.github.io/my_article_00_Korean_stockmarket_volatility_study/', inject=['index.html'],
    floors=['11', '12'], data=['Revolution3/international_portfolio_data.csv'],
    same='논문이 다룬 "변동성"을 2020년 코스피 · 다우 · VIX · 비트코인 지표로 직접 재 봐요.',
    task='20일 이동 변동성을 구하고, 코로나 구간 전후로 코스피 변동성이 얼마나 달라졌는지 비교하기',
    sia='가격이 아니라 하루 수익률로 재야 해요. 판정 기준은 20일 이동 표준편차를 연율로 바꾼 값이에요. 휴일 결측은 지우고 시작해요.',
    moa='코로나 구간에서 변동성이 몇 배로 뛰는지, 그리고 VIX와 얼마나 같이 움직이는지 보면 논문의 "기간별 분해"가 손에 잡혀요!',
    look='구간별 코스피 연율 변동성, 그리고 코스피 변동성과 VIX의 상관.',
    edu='논문 해설 페이지를 읽은 뒤 이 코드로 "기간별 변동성"을 직접 계산하게 하고, 논문 결과와 비교 토론합니다.',
    work='리스크 보고서에서 가격 대신 수익률 기반 이동 변동성을 쓰고, 위기 구간을 따로 표시합니다.',
    code='''import pandas as pd, numpy as np
df = pd.read_csv('{RAW}Revolution3/international_portfolio_data.csv', thousands=',', parse_dates=['real_date'])
df = df.sort_values('real_date').dropna(subset=['kospi', 'VIX'])
ret = np.log(df['kospi']).diff()
vol = ret.rolling(20).std() * np.sqrt(252)
df = df.assign(vol=vol).dropna(subset=['vol'])
print(df.groupby('corona')['vol'].mean().rename({0: '코로나 구간 밖', 1: '코로나 구간'}).round(3))
print(f'코스피 20일 변동성과 VIX의 상관 {df["vol"].corr(df["VIX"]):.2f}')''')

add(key='crypto', level=4, short='코인은 코스피를 앞설까', cat='mkt', repo='my_article_02_crypto_predict_model_analytics', title='가상자산 시계열 데이터의 분석과 예측 (안상선, 2024)',
    url='https://adminmrobo.github.io/my_article_02_crypto_predict_model_analytics/', inject=['index.html'],
    floors=['11', '13'], data=['Revolution3/international_portfolio_data.csv'],
    same='"코인이 며칠 앞서 움직이면 코스피를 미리 알려 줄까?"를 2020년 일별 지표로 확인해 봐요.',
    task='비트코인 수익률을 1~5일 늦춰 코스피 수익률과의 상관을 재기',
    sia='같은 날끼리만 맞춰 보면 안 돼요. 비트코인을 하루, 이틀… 닷새 늦춘 뒤 코스피와 상관을 재요. 판정 기준은 상관의 크기와, 그 값이 표본 수로 정해지는 우연의 폭(약 ±0.06)을 넘는지예요.',
    moa='폭을 살짝 넘는 날이 있어도 상관 0.1이면 코스피 움직임의 1%쯤만 설명해요. "미리 알려 준다"고 말하기 전에 크기부터 보는 게 이 실습의 핵심이에요!',
    look='늦춘 날짜(1~5일)마다 상관계수, 그리고 표본 수로 정한 우연의 폭.',
    edu='선행지표·인과 오해를 다루는 시간에, 12층(B12) 「상관과 인과」와 묶어 토론 자료로 씁니다.',
    work='"선행지표" 주장을 받으면 늦춘 상관과 표본 수를 먼저 확인하고, 투자 판단의 근거로 단정하지 않습니다(교육용).',
    code='''import pandas as pd, numpy as np
df = pd.read_csv('{RAW}Revolution3/international_portfolio_data.csv', thousands=',', parse_dates=['real_date'])
df = df.sort_values('real_date').set_index('real_date')
btc = np.log(df['BTC']).diff()
kospi = np.log(df['kospi'].dropna()).diff()
for lag in range(1, 6):
    pair = pd.concat([btc.shift(lag), kospi], axis=1, keys=['btc', 'kospi']).dropna()
    band = 2 / np.sqrt(len(pair))
    print(f'비트코인 {lag}일 앞섬: 상관 {pair.corr().iloc[0, 1]:+.3f} (우연의 폭 ±{band:.2f}, n={len(pair)})')''')

add(key='accident', level=2, short='불균형과 정확도의 함정', cat='cls', repo='industrial-accident-prediction', title='산업재해 패널 데이터를 활용한 머신러닝 모델',
    url='https://adminmrobo.github.io/industrial-accident-prediction/', inject=['index.html', 'ch5_imbalance.html'],
    floors=['07', '10'], data=['Revolution/Bank_customers_data.csv'],
    same='산재 패널에서 본 "정확도의 함정"과 불균형 보완을 은행 고객 이탈(16%)로 다시 확인해 봐요.',
    task='KNN · 로지스틱 · 결정나무를 균형 가중 없이 · 있이 비교하기',
    sia='세 모델을 그냥 한 번, 수가 적은 이탈 고객에 무게를 준 채로 한 번 재요. 판정 기준은 정확도가 아니라 이탈 고객 재현율이에요.',
    moa='정확도는 비슷한데 재현율이 크게 오른다면, 5장의 보완 방법이 금융 데이터에서도 통한다는 뜻이에요!',
    look='모델마다 정확도와 재현율, 균형 가중 전후의 차이.',
    edu='5장(불균형)을 마친 뒤 "다른 분야 데이터로 같은 결론이 나오는가"를 확인하는 전이 과제로 씁니다.',
    work='현장 보고에서 정확도만 적지 말고 소수 집단 재현율과 놓친 건수를 함께 보고합니다.',
    code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, recall_score
df = pd.read_csv('{RAW}Revolution/Bank_customers_data.csv')
y = (df['Attrition_Flag'] == 'Attrited Customer').astype(int)
X = df.select_dtypes('number').drop(columns=['CLIENTNUM'] + [c for c in df if c.startswith('Naive')], errors='ignore')
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
for name, m in [('KNN', make_pipeline(StandardScaler(), KNeighborsClassifier(15))),
                ('로지스틱', make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))),
                ('로지스틱·균형', make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, class_weight='balanced'))),
                ('결정나무(깊이 4)', DecisionTreeClassifier(max_depth=4, random_state=0)),
                ('결정나무·균형', DecisionTreeClassifier(max_depth=4, class_weight='balanced', random_state=0))]:
    h = m.fit(Xtr, ytr).predict(Xte)
    print(f'{name:12s} 정확도 {accuracy_score(yte, h):.3f} · 이탈 재현율 {recall_score(yte, h):.3f}')''')

add(key='dataviz', level=1, short='차트 도감 실습', cat='biz', repo='data_visualization_lab', title='시각화 차트 도감 — 차트 32장이 답하는 질문',
    url='https://adminmrobo.github.io/data_visualization_lab/', inject=['index.html'],
    floors=['12'], data=['Revolution/insurance.csv'],
    same='도감에서 고른 차트를 실제 보험료 데이터에 그려 보고, 그 차트가 질문에 답하는지 확인해요.',
    task='평균과 중앙값이 왜 다른지 히스토그램으로, 흡연 여부별 차이를 상자그림으로 그리기',
    sia='질문이 차트를 정해요. "보통 고객은 얼마 내나?"는 히스토그램과 중앙값, "흡연자는 얼마나 더 내나?"는 상자그림이에요. 판정 기준은 그림만 보고 두 질문에 답할 수 있는가예요.',
    moa='평균선이 중앙값보다 오른쪽에 있으면 꼬리가 긴 분포예요. 12층(B12)에서 본 "평균 1만 3천 달러"의 정체를 그림으로 확인!',
    look='평균과 중앙값의 위치, 흡연자·비흡연자 상자의 높이 차이.',
    edu='도감의 "분포" 교시에서 학생이 실제 데이터로 차트 두 장을 그리고 각 차트가 답한 질문을 한 줄로 쓰게 합니다.',
    work='보고서에 평균만 쓰지 말고 분포 그림과 중앙값을 함께 넣어 "보통"을 오해하지 않게 합니다.',
    code='''import pandas as pd, matplotlib.pyplot as plt
df = pd.read_csv('{RAW}Revolution/insurance.csv')
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].hist(df['charges'], bins=40, color='#3f5fa8')
ax[0].axvline(df['charges'].mean(), color='#d23f2c', label=f"mean {df['charges'].mean():,.0f}")
ax[0].axvline(df['charges'].median(), color='#138a52', label=f"median {df['charges'].median():,.0f}")
ax[0].legend(); ax[0].set_title('charges: what does a typical customer pay?')    # Colab 기본 글꼴은 한글이 깨져 영어로 씀
df.boxplot(column='charges', by='smoker', ax=ax[1]); ax[1].set_title('charges by smoker'); plt.suptitle('')
print(f"평균 {df['charges'].mean():,.0f} · 중앙값 {df['charges'].median():,.0f} · 흡연자 중앙값 {df[df.smoker == 'yes'].charges.median():,.0f} · 비흡연자 중앙값 {df[df.smoker == 'no'].charges.median():,.0f}")
plt.tight_layout(); plt.show()''')

add(key='accounting', level=3, short='재무비율과 부도', cat='biz', repo='python-accounting-analytics', title='AI 회계 컨설팅 연구실 — 파이썬과 회계데이터 분석',
    url='https://adminmrobo.github.io/python-accounting-analytics/', inject=['index.html', '10_cashflow_ratios.html'],
    floors=['10', '04'], data=['Revolution5/company_bankruptcy.csv'],
    same='회계 연구실에서 계산한 재무비율이 실제로 부도를 가르는지, 회사 6,819개의 비율 95개로 확인해 봐요.',
    task='부도 · 정상 회사의 핵심 비율 비교 → 깊이 3 결정나무로 규칙 세 줄 뽑기',
    sia='먼저 부채비율 · 순자산비율 · 총자산이익률을 두 그룹으로 나눠 중앙값을 비교해요. 그다음 결정나무에게 규칙을 물어요. 판정 기준은 부도 회사 재현율이에요.',
    moa='나무가 뽑은 첫 질문이 회계 수업에서 배운 비율과 같다면, 회계 지식과 AI가 같은 결론에 닿은 거예요!',
    look='세 비율의 그룹별 중앙값, 나무의 규칙 세 줄, 부도 재현율.',
    edu='10장(현금흐름표와 재무비율) 뒤에 "비율이 실제로 부도를 설명하는가"를 데이터로 확인하는 마무리 과제로 씁니다.',
    work='여신 심사 규칙을 만들 때 모델이 고른 비율과 실무 기준표를 나란히 놓고 차이를 검토합니다.',
    code='''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import recall_score
df = pd.read_csv('{RAW}Revolution5/company_bankruptcy.csv'); df.columns = df.columns.str.strip()
key = ['Debt ratio %', 'Net worth/Assets', 'ROA(C) before interest and depreciation before interest']
print(df.groupby('Bankrupt?')[key].median().T.round(3))
y = df.pop('Bankrupt?')
Xtr, Xte, ytr, yte = train_test_split(df, y, test_size=0.3, stratify=y, random_state=0)
t = DecisionTreeClassifier(max_depth=3, class_weight='balanced', random_state=0).fit(Xtr, ytr)
print(export_text(t, feature_names=list(df.columns), max_depth=2))
print(f'부도 회사 재현율 {recall_score(yte, t.predict(Xte)):.3f}')''')

add(key='biz', level=1, short='첫 데이터 점검표', cat='biz', repo='data_science_for_business', title='비즈니스를 위한 데이터 과학 연구실 (15주)',
    url='https://adminmrobo.github.io/data_science_for_business/', inject=['index.html'],
    floors=['01', '05', '07', '09', '12'], data=['Revolution/Bank_customers_data.csv', 'Revolution/insurance.csv'],
    same='15주 강의의 흐름(수집 → 전처리 → 분류 → 평가 → 회귀 → 시각화)이 지하 B1~B15와 같은 순서예요. 같은 주제를 실제 금융 데이터로 한 번 더 해 볼 수 있어요.',
    task='은행 고객 데이터로 첫 데이터 점검표 만들기(행·열·결측·이탈 비율)',
    sia='어느 주차든 첫 일은 같아요. 행과 열을 세고, 결측을 세고, 맞힐 것(이탈)의 비율부터 봐요. 판정 기준은 이 네 숫자를 한 장에 적을 수 있는가예요.',
    moa='점검표가 완성되면 주차별로 맞는 지하 층으로 내려가 보세요. 5주차는 B5, 7주차는 B7, 9주차는 B9예요!',
    look='행·열 수, 결측이 있는 열, 이탈 고객 비율(약 16%).',
    edu='도미·빙어 예제로 원리를 배운 뒤, 같은 주차의 지하 층에서 금융 데이터 판으로 복습시키면 전이 학습이 됩니다.',
    work='새 데이터를 받으면 분석 전에 행·열·결측·목표 비율 네 줄의 점검표부터 만들어 공유합니다.',
    code='''import pandas as pd
df = pd.read_csv('{RAW}Revolution/Bank_customers_data.csv')
print('행 × 열:', df.shape)
miss = df.isna().sum(); print('결측 있는 열:', dict(miss[miss > 0]) or '없음')
print('Unknown이 들어 있는 열:', {c: int((df[c] == 'Unknown').sum()) for c in df.select_dtypes('object') if (df[c] == 'Unknown').any()})
print(df['Attrition_Flag'].value_counts(normalize=True).round(3))''')

for x in L:
    x['code'] = x['code'].replace('{RAW}', RAW)
