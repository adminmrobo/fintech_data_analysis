# -*- coding: utf-8 -*-
"""이미 빌드된 한국어 HTML에 자매 사이트 「기계학습 프로젝트 AI 소프트웨어 연구소」(adminmrobo/ml_project_lab) 연결 블록을 넣거나 갈아 끼운다.
같은 데이터를 두 사이트가 함께 쓰므로, 회차마다 대응하는 층과 그 층의 「여기서 다룬 데이터」 코너로 잇는다.
python3 src/build/add_mlproj.py <html 폴더>   (기본: 저장소 루트)"""
import os, re, sys, html
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ML = 'https://adminmrobo.github.io/ml_project_lab/'
FL = {1: ('f01_ai_model_overview', 'AI 모델 개요 · 텐서와 최적화'), 2: ('f02_supervised_classification_regression', '지도학습 분류·회귀'), 3: ('f03_model_evaluation', '모델 평가 · ROC · 과적합'),
      4: ('f04_features_cross_validation', '특성공학 · 교차검증'), 5: ('f05_logistic_decision_tree', '로지스틱 · 결정나무'), 6: ('f06_hyperparameter_ensemble_epoch', '하이퍼파라미터 · 앙상블'),
      7: ('f07_midterm_insurance_claim', '중간 과제 · 여행자 보험 청구'), 8: ('f08_anomaly_case_assignment_help', '이상 탐지 · 배포와 PSI'), 9: ('f09_phishing_site_detection', '피싱 사이트 탐지'),
      10: ('f10_unsupervised_kmeans_pca', '비지도 · K-평균 · PCA'), 11: ('f11_reinforcement_learning', '강화학습 · Q-러닝'), 12: ('f12_review_phishing_unsupervised', '정리 · 이상 탐지 · 베이즈'),
      13: ('f13_supervised_unsupervised_perceptron', '퍼셉트론 · 신경망'), 14: ('f14_lstm_sequence', 'LSTM · 시계열'), 15: ('f15_final_app_checkpoint', '기말 앱 점검')}
# 회차 → 층 (기계학습 연구소의 FLOOR_FIN을 거꾸로 본 것)
CH = {'02_data_collection': [9], '04_analysis_concepts': [1], '05_preprocessing': [4], '06_knn_svm': [2, 4], '07_model_evaluation': [3],
      '08_midterm_review': [7], '09_regression': [2], '10_logistic_tree': [5, 6], '11_deep_learning_timeseries': [13, 14], '12_visualization': [10],
      '13_robo_advisor': [11, 15], '14_security_quality': [7, 8, 9, 12], '15_final_review': [15], 'hands_on_01': [12, 13]}
# 이 사이트 데이터 → 기계학습 연구소에서 실험하는 층
# (파일, 이름, 기계학습 연구소의 층, 이 사이트에서 쓰는 회차 — 목차의 데이터 표 기준)
DATA = [('Bank_customers_data.csv', '카드 고객 이탈', [3, 4, 5, 6, 10, 15], ['01', '04', '05', '06', '07', '10', 'h']), ('insurance.csv', '의료 보험료', [2, 3], ['02', '09', '10', '12', '14', 'h']),
        ('DirectMarketing.csv', '쇼핑몰 소비액', [2, 10], ['09', 'h']), ('travel insurance.csv', '여행자 보험 청구', [7], ['07', '14', 'h']), ('Website Phishing.csv', '피싱 사이트', [9, 12, 15], ['02', 'h']),
        ('insurance_claims.csv', '보험 사기', [7, 8, 12], ['h']), ('portfolio_data.csv', '주가 포트폴리오', [14], ['03', '11', '12', '13', 'h']), ('company_bankruptcy.csv', '기업 부도', [7, 9, 12], ['10', 'h']),
        ('Financial_Sentiment_Analysis.csv', '금융 뉴스 감성', [13], ['14', 'h'])]
e = html.escape
BOX = 'border:2px solid #a35c00;border-radius:14px;padding:14px 16px;background:#fdf3e1'


def fl(n, anchor=''):
    return '<a href="%sfloors/%s.html%s" target="_blank" rel="noopener">%dF %s</a>' % (ML, FL[n][0], anchor, n, e(FL[n][1]))


def chapter_block(name, floors):
    code = 'h' if name.startswith('hands_on') else name[:2]
    ds = [(f, k, ns) for f, k, ns, used in DATA if code in used]
    rows = ''.join('<li><b>%s</b> (%s) → %s</li>' % (e(k), e(f), ' · '.join(fl(n, '#data') for n in ns)) for f, k, ns in ds)
    return ('<!--mlproj:start--><section class="level" id="mlproj"><div class="wrap stack"><div class="lvhead"><h2>연결된 강의 — 기계학습 프로젝트 AI 소프트웨어 연구소</h2></div>'
            '<div style="%s"><p style="margin:0 0 8px">같은 연구소 식구들이 이 회차의 모델을 더 깊게 실험하는 자매 사이트입니다. 층마다 맨 위 「여기서 다룬 데이터」 코너에서 이 사이트의 데이터를 그대로 읽어 모범 코드·실행 결과·생성 AI 프롬프트를 보여 줍니다.</p>'
            '<p style="margin:0 0 6px"><b>이어서 볼 층</b> · %s</p>%s<p style="margin:6px 0 0"><a href="%s" target="_blank" rel="noopener">기계학습 프로젝트 연구소 건물 안내도 →</a></p></div></div></section><!--mlproj:end-->\n'
            % (BOX, ' · '.join(fl(n) for n in floors), ('<p style="margin:0 0 4px"><b>이 회차 데이터로 더 실험하기</b></p><ul style="margin:0;padding-left:20px">%s</ul>' % rows) if rows else '', ML))


def index_block():
    rows = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (e(f), ' · '.join(fl(n, '#data') for n in ns)) for f, k, ns, used in DATA)
    chs = ''.join('<tr><td><a href="%s.html">%s</a></td><td>%s</td></tr>' % (c, e(c.replace('_', ' ')), ' · '.join(fl(n) for n in ns)) for c, ns in CH.items())
    return ('<!--mlproj:start--><section class="level" id="mlproj"><div class="wrap stack"><div class="lvhead"><h2>자매 연구실 — 기계학습 프로젝트 AI 소프트웨어 연구소</h2></div>'
            '<div style="%s"><p style="margin:0 0 8px"><a href="%s" target="_blank" rel="noopener">기계학습 프로젝트 AI 소프트웨어 연구소</a>는 같은 식구들이 15층 건물에서 분류·회귀·앙상블·비지도·강화학습·LSTM을 실험하는 강의 해설입니다. 이 사이트의 실습 데이터 9종을 그쪽 데이터 코너에서 바로 읽어 모델 실험을 이어 갈 수 있습니다.</p>'
            '<details open><summary><b>이 사이트 데이터 → 실험하는 층</b></summary><div style="overflow-x:auto"><table><tr><th>데이터</th><th>기계학습 연구소의 층 (데이터 코너)</th></tr>%s</table></div></details>'
            '<details><summary><b>회차 ↔ 층 대응표</b></summary><div style="overflow-x:auto"><table><tr><th>이 사이트 회차</th><th>기계학습 연구소의 층</th></tr>%s</table></div></details></div></div></section><!--mlproj:end-->\n'
            % (BOX, ML, rows, chs))


NAV = '<a href="#mlproj">기계학습 연구소</a>'
for name in ['index'] + list(CH):
    p = os.path.join(ROOT, name + '.html')
    if not os.path.exists(p): print('없음', p); continue
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!--mlproj:start-->.*?<!--mlproj:end-->\n?', '', s, flags=re.S)
    blk = index_block() if name == 'index' else chapter_block(name, CH[name])
    i = s.find('<footer id="footer">')
    assert i > 0, p
    s = s[:i] + blk + s[i:]
    if NAV not in s:
        j = s.find('<div class="links">', s.find('<nav class="top"'))
        if j > 0:
            k = s.find('</div>', j)
            s = s[:k] + NAV + s[k:]
    open(p, 'w', encoding='utf-8').write(s)
    print(name, len(s.encode()) // 1024, 'KB')
