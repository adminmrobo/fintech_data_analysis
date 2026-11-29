**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 핀테크 데이터 분석 기초 — 연구실 해설

![핀테크 데이터 분석 기초 목차 화면](assets/og_series.jpg)

> 핀테크 회사의 데이터는 어디서 와서, 어떻게 다듬어지고, 무엇을 맞히며, 어떻게 지켜질까?

강의 원고 「핀테크 데이터 분석 기초」 1~13회차를 **비전공 독자용 연구실 해설 페이지**로 다시 만든 시리즈입니다. 8회차(중간)와 15회차(기말)에 요약정리·퀴즈를 끼워 **모두 15회차**입니다. 박사 · 조수(하루) · 초파리 연구원 · 주판봇이 진행하고, 대결에서는 인턴 시아·모아가 심판을, 아직 공개되지 않은 식구 X1·X2·X3가 방청석을 맡습니다.

모든 실험·대결·대시보드는 **[fintech-data](https://github.com/fintech-data)의 실제 공개 금융 데이터**를 이 저장소 `data/`로 복사해 계산했습니다.

- **바로 보기:** https://adminmrobo.github.io/fintech_data_analysis/

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 첫 화면 — 핀데이터 그룹 여의도 본사 타워 (3D)

가상의 핀테크 기업 **핀데이터 그룹(FinData Group)** 여의도 본사는 **쌍둥이 타워**입니다. 서관에 1~7층(1부), 동관 고층부에 9~14층(2부)과 15층 전망대가 있고, 두 동을 잇는 **8층 스카이브리지 라운지**에서 중간 점검을 합니다. 회차 하나가 부서 하나, 부서 하나가 한 층입니다.

| 층 | 부서 | 쪽 |
|---|---|---|
| 15F (동관) | 전망대 · 기말 점검 | 15 기말 요약정리 및 퀴즈 (9~14회차) |
| 14F | 정보보호·데이터 거버넌스 센터 | 14 데이터 보안 및 품질 관리 |
| 13F | 로보어드바이저 사업부 | 13 데이터 기반 핀테크 서비스 기획 |
| 12F | 데이터 시각화 스튜디오 | 12 핀테크 데이터 시각화 |
| 11F | 시장 데이터 랩 | 11 딥러닝 모델과 시계열 데이터 분석 |
| 10F | 신용 리스크 모델링실 | 10 회귀모형(2) — 로지스틱·결정나무·특성공학 |
| 9F | 보험 가격 산정팀 | 09 회귀모형(1) |
| 8F (스카이브리지) | 중간 점검 라운지 | 08 중간 요약정리 및 퀴즈 (1~7회차) |
| 7F | 모델 검증실 | 07 데이터 분석 모델의 평가 |
| 6F | 고객 이탈 분석팀 | 06 데이터 분석 실습 — KNN·SVM·분할·표준화 |
| 5F | 데이터 전처리 센터 | 05 분류모형(1) — Colab과 전처리 |
| 4F | 분석 도구 지원실 | 04 데이터 분석 개념의 이해 |
| 3F | 데이터 기획실 | 03 데이터 분석을 위한 준비 — 수집 계획 |
| 2F | 데이터 수집팀 | 02 핀테크 데이터 수집 기술 |
| 1F | 핀테크 전략기획실 | 01 핀테크 산업의 이해와 핀테크 데이터 |
| L | 로비 · 안내 데스크 | 목차 |

표지 16장은 모두 16비트 픽셀아트입니다. 3D는 three.js(jsdelivr CDN)로 그립니다. 불러오지 못하면 오른쪽 안내판만으로 이동할 수 있어요. 회사·지사 설정은 설명용 가상 설정입니다.

## 구성과 대결

| 쪽 | 실습 데이터 | 대결 | 결과 |
|---|---|---|---|
| [01](01_fintech_industry.html) | 은행 고객 10,127명 | 행동 1열 vs 인구통계 16열 (AUC) | 초파리 |
| [02](02_data_collection.html) | 보험 1,338명 · 피싱 1,353개 | 점검한 600건 vs 라벨 오류 947건 (재현율) | 초파리 |
| [03](03_collection_plan.html) | 대출 데이터 사전 78열 · 주가 | 월 1회 수집 vs 매일 수집 (오차) | 주판봇 |
| [04](04_analysis_concepts.html) | 은행 고객 | 시험 점수로 고른 k=15 vs 학습 점수 99.8% k=1 | 초파리 |
| [05](05_preprocessing.html) | 은행 고객 | Unknown 범주 유지 vs 행 삭제 | 무승부 |
| [06](06_knn_svm.html) | 은행 고객 | 표준화 SVM vs 그대로 SVM (재현율) | 초파리 |
| [07](07_model_evaluation.html) | 여행자 보험 63,326건 | 로지스틱 vs "모두 청구 없음" | 조건부 |
| [08](08_midterm_review.html) | — | 중간 점검: 교안 35문항 · 계산 7문제 | — |
| [09](09_regression.html) | 쇼핑몰 1,000명 · 보험 | 선형 vs KNN 회귀 (외삽 MAE) | 초파리 |
| [10](10_logistic_tree.html) | 은행 고객 · 보험 · 부도 6,819개사 | 기본 특성 3개 vs 만든 특성 6개 (R²) | 주판봇 |
| [11](11_deep_learning_timeseries.html) | 주가 2013~2019 | "내일 = 오늘" vs AR(10) (MAE) | 초파리 |
| [12](12_visualization.html) | 보험 · 주가 · 국제 지표 | 중앙값 vs 평균 (MAE / RMSE) | 조건부 |
| [13](13_robo_advisor.html) | 주가 2013~2019 | 사서 보유 vs 이동평균 교차 (아마존 / 비트코인) | 조건부 |
| [14](14_security_quality.html) | 보험 · 원자료 전체 | 덜 묶은 비식별 vs 크게 묶은 비식별 (위험 인원) | 주판봇 |
| [15](15_final_review.html) | — | 기말 점검: 교안 30문항 · 계산 6문제 | — |

대결 결과는 초파리 6 · 주판봇 3 · 조건부 3 · 무승부 1로, "의심만 하면 이긴다"는 오해가 생기지 않게 나눴습니다.

## 각 회차 페이지의 구조

3D 본사 타워 → 표지 → 히어로 → **처음 오신 분께 — 이 페이지를 3줄로** → 연구실 식구 → 왜 이 주제인가 → 단계 ①②③ → **한눈에 보는 대시보드** → 대결 → 정리 → 아웃트로 → 지식 색인 → 온톨로지·서지 꾸러미 → 바닥글.

단계마다: 이 단계에서 가져갈 한 가지 · 왜 이 방법을 쓰나 · **수학 수식을 어려워하는 조수가 대신 물어봅니다**(학교 수학 단원 → 식 조각 표 → 숫자로 한 번 해 보기) · 일상으로 치면 | 데이터 분석으로는 · 단계 대화 · 실험 · 풀이와 한계 · 업무에 쓸 때 · 접어 둔 파이썬 코드 · 확인 퀴즈(단계 ③에는 **AI 판단** 문항 1개).

화면은 모두 흰 배경이며, 각 페이지는 외부 파일 없이 열립니다(글꼴·3D만 CDN).

## 실습 노트북과 강사용 가이드

- **회차별 Colab 노트북** `notebooks/` — 13개(01~07, 09~14). 페이지의 실험·대결 숫자를 같은 데이터·같은 시드(42)로 다시 계산하며, 실행 결과까지 저장돼 있습니다. 각 페이지의 3줄 요약 상자와 코드 상자에 「Colab에서 열기」 링크가 있어요.
  예: [01 노트북 Colab에서 열기](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **강사용 진행 가이드** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100분 기준 진행 순서, 회차별 3줄 요약·단계별 핵심·대결 설정·칠판 문장·원자료와 다른 곳.

## 실제로 해보는 데이터 분석편 (독립 콘텐츠)

강의 회차와 별도로, fintech-data 실습 코드를 **직접 돌려 보고 결과를 읽는** 시리즈입니다.

| 편 | 페이지 | 코드·데이터 | 이미지 지시문 |
|---|---|---|---|
| #01 · 공개 금융 데이터 코드 6개 불러오기 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.html) | [`hands_on/01/`](hands_on/01/) — Revolution~Revolution6을 코드 A~F 이름으로 복사, 원본·실행판 노트북·데이터 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01은 연구실 식구가 두 팀(초파리 팀: 초파리 연구원·시아·하루·X2 / 주판봇 팀: 주판봇·모아·X1·X3)으로 나뉘어 조별 발표·개인 발표·시각화 대결·상담으로 진행하고, 박사가 심판을 봅니다. 라운드마다 코드가 하는 일 · 데이터 요약 · 실행 결과 · AI 판단 코너 · 확인 퀴즈가 있습니다.

## 검토 반영

- **교수법 스킬(원리 먼저 교수법) 검토:** AI 판단 문항 13개, 기호 읽는 법(Σ·e·φ·σ·R² 등), 손계산 예시 보강 — `src/pages/_teaching.py`
- **페르소나 감사(persona-review):** 코드 예시 오류 수정, 대시보드 라벨 겹침 수정, 실행 가능한 Colab 노트북·강사용 가이드 추가, 휴대폰(폭 700px 이하)·데이터 절약 모드에서는 3D 타워를 버튼을 눌렀을 때만 불러오도록 변경

## 원자료와 다르게 쓴 곳 (주요 항목)

| 회차 | 원자료 | 이 시리즈 |
|---|---|---|
| 5·6·9·10 | 생선·와인·농어 실습 데이터 | fintech-data 은행 고객·보험·마케팅 데이터로 같은 과정 |
| 11 | yfinance 페이팔 주가(실행 시점마다 달라짐) | 저장소 내 주가 2013~2019 + "내일 = 오늘" 기준 비교 추가 |
| 7 | 보험 청구 사례 "정확도 77% → 97%" | 같은 데이터에서 "모두 청구 없음"이 98.5%라 재현율·AUC로 설명 |
| 7 | 은행 이탈 비율 99:1 | 실제 84:16 (8,500 : 1,627) |
| 3·4·5 | 문제풀기 정답 표시가 해설과 다른 문항 | 8회차 중간 점검에서 바로잡음 |
| 회차 번호 | 원고 8~13회차 | 이 시리즈 9~14회차 (8회차에 중간 점검) |

자세한 내용은 각 페이지 바닥글의 "원자료와 다르게 쓴 곳"에 있습니다. 금융 회차(11·13)와 주가 실험은 **교육용이며 투자 자문이 아닙니다.**

## 파일

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 다시 빌드하기

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 표지 그림 넣기

Genspark에서 받은 그림을 저장소 루트 `incoming/` 폴더에 `cover_00.png` ~ `cover_15.png` 이름으로 넣고:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 출처

- 안상선 (2024). 핀테크 데이터 분석 기초 1~13회차 강의 원고 v1.0~1.1 (NCS 핀테크 데이터 분석 2001010802_19v2).
- 실습 데이터: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

글 · 안상선 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · (주)M-Robo 대표

캐릭터(박사 · 조수(하루) · 초파리 연구원 · 주판봇 · 시아 · 모아 · X1~X3)의 이름·설정·그림의 저작권은 안상선(개인)에게 있으며 허락 없이 쓸 수 없습니다. 그림: 캐릭터 팩 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 캐릭터 팩).

---

<a id="en"></a>

# Fundamentals of Fintech Data Analysis — Lab Explainer

![Table of contents screen for Fundamentals of Fintech Data Analysis](assets/og_series.jpg)

> Where does fintech company data come from, how is it refined, what does it predict, and how is it protected?

This series rebuilds the lecture manuscript 「Fundamentals of Fintech Data Analysis」 sessions 1–13 as **research-lab explainer pages for non-specialist readers**. Midterm (session 8) and final (session 15) review summaries and quizzes are inserted, for **15 sessions in total**. The Doctor, the Assistant (Haru), the Fruit Fly Researcher, and AbaBot host. In the Showdowns, Intern Sia and Moa serve as judges, and family members X1, X2, and X3, not yet revealed, sit in the audience.

All experiments, showdowns, and dashboards were computed by copying **real public financial data from [fintech-data](https://github.com/fintech-data)** into this repository's `data/` folder.

- **View now:** https://adminmrobo.github.io/fintech_data_analysis/index.en.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick one from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visiting a Korean page, if your browser language is supported, you're moved to that language edition. If you come in via a translated URL, it opens as is.
- Append `?lang=en` (and so on) to the URL to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Opening screen — 3D view of the FinData Group Yeouido headquarters tower

The Yeouido headquarters of the fictional fintech company **FinData Group** is a twin tower. The west wing holds floors 1–7 (Part 1), the high floors of the east wing hold floors 9–14 (Part 2) and a 15th-floor observation deck, and the **8th-floor skybridge lounge** connecting the two wings hosts the midterm check. Each session is one department, and each department is one floor.

| Floor | Department | Page |
|---|---|---|
| 15F (east wing) | Observation deck · final check | 15 Final summary and quiz (Sessions 9–14) |
| 14F | Information Security and Data Governance Center | 14 Data security and quality management |
| 13F | Robo-advisor business unit | 13 Designing data-driven fintech services |
| 12F | Data Visualization Studio | 12 Fintech data visualization |
| 11F | Market Data Lab | 11 Deep learning models and time series data analysis |
| 10F | Credit Risk Modeling Lab | 10 Regression (2) — logistic, decision trees, feature engineering |
| 9F | Insurance Pricing Team | 09 Regression (1) |
| 8F (Skybridge) | Midterm Check Lounge | 08 Midterm summary and quiz (Sessions 1–7) |
| 7F | Model Validation Lab | 07 Evaluating data analysis models |
| 6F | Customer Churn Analysis Team | 06 Data analysis practice — KNN, SVM, splitting, standardization |
| 5F | Data Preparation Center | 05 Classification (1) — Colab and preprocessing |
| 4F | Analysis Tools Support Desk | 04 Understanding data analysis concepts |
| 3F | Data Planning Office | 03 Preparing for data analysis — collection planning |
| 2F | Data Collection Team | 02 Fintech data collection techniques |
| 1F | Fintech Strategy Planning Office | 01 Understanding the fintech industry and fintech data |
| L | Lobby · information desk | Contents |

All 16 cover images are 16-bit pixel art. The 3D view is drawn with three.js (jsDelivr CDN). If it fails to load, you can still navigate with the signboard on the right. Company and branch settings are fictional, for illustration only.

## Structure and showdowns

| Page | Practice data | Showdowns | Results |
|---|---|---|---|
| [01](01_fintech_industry.en.html) | 10,127 bank customers | Behavior, 1 column vs demographics, 16 columns (AUC) | Fruit Fly |
| [02](02_data_collection.en.html) | 1,338 insurance · 1,353 phishing sites | Checked 600 cases vs 947 label errors (recall) | Fruit Fly |
| [03](03_collection_plan.en.html) | Loan data dictionary, 78 columns · stock prices | Monthly collection vs daily collection (error) | AbaBot |
| [04](04_analysis_concepts.en.html) | Bank customers | k=15 chosen by test score vs k=1 with 99.8% training score | Fruit Fly |
| [05](05_preprocessing.en.html) | Bank customers | Keep the Unknown category vs delete rows | Draw |
| [06](06_knn_svm.en.html) | Bank customers | Standardized SVM vs raw SVM (recall) | Fruit Fly |
| [07](07_model_evaluation.en.html) | 63,326 travel insurance records | Logistic regression vs "no claims for everyone" | Conditional |
| [08](08_midterm_review.en.html) | — | Midterm check: 35 textbook questions · 7 calculation problems | — |
| [09](09_regression.en.html) | 1,000 shopping mall customers · insurance | Linear vs KNN regression (extrapolation MAE) | Fruit Fly |
| [10](10_logistic_tree.en.html) | Bank customers · insurance · 6,819 bankrupt firms | 3 base features vs 6 engineered features (R²) | AbaBot |
| [11](11_deep_learning_timeseries.en.html) | Stock prices 2013–2019 | "Tomorrow = today" vs AR(10) (MAE) | Fruit Fly |
| [12](12_visualization.en.html) | Insurance · stock prices · international indicators | Median vs mean (MAE / RMSE) | Conditional |
| [13](13_robo_advisor.en.html) | Stock prices 2013–2019 | Buy and hold vs moving-average crossover (Amazon / Bitcoin) | Conditional |
| [14](14_security_quality.en.html) | Insurance · full raw data | Lightly grouped de-identification vs heavily grouped (number at risk) | AbaBot |
| [15](15_final_review.en.html) | — | Final check: 30 textbook questions · 6 calculation problems | — |

Showdown results: Fruit Fly 6 · AbaBot 3 · Conditional 3 · Draw 1. Split out so no one comes away thinking "just doubting always wins."

## Structure of each session page

3D headquarters tower → cover → hero → **For first-time readers — this page in 3 lines** → lab members → why this topic → steps ①②③ → **Dashboard at a glance** → showdown → summary → outro → knowledge index → ontology and bibliography package → footer.

In each step: one takeaway · why we use this method · **when the Assistant, who struggles with math notation, asks for you** (school math unit → table of formula pieces → try it with numbers) · in everyday terms | in data analysis · step dialogue · experiment · worked solution and limitations · using it at work · collapsed Python code · checkup quiz (step ③ includes one **AI judgment** question).

All screens have white backgrounds, and each page opens without external files (only fonts and 3D are loaded from a CDN).

## Practice notebooks and instructor guide

- **Per-session Colab notebooks** `notebooks/` — 13 total (01–07, 09–14). They recompute the experiment and showdown numbers on each page with the same data and the same seed (42), and the saved outputs are included. Each page's three-line summary box and code box has an "Open in Colab" link.
  Example: [Open notebook 01 in Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Instructor teaching guide** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — the run order for a 100-minute class, the 3-line summary of each session, the key points for each step, showdown setup, board lines, and where we differ from the raw data.

## Hands-on data analysis (standalone content)

Separate from the lecture sessions, this series lets you **run the fintech-data practice code yourself and read the results**.

| Part | Page | Code and data | Image prompt |
|---|---|---|---|
| #01 · Loading six public financial data code sets | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.en.html) | [`hands_on/01/`](hands_on/01/) — copies Revolution through Revolution6 under code names A–F; original, executed notebooks, data | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 is run by lab members split into two teams (Fruit Fly team: Fruit Fly Researcher, Sia, Haru, X2 / AbaBot team: AbaBot, Moa, X1, X3) through team presentations, individual presentations, visualization showdowns, and consultations, with the Doctor as referee. Each round has what the code does · data summary · run results · an AI judgment corner · a checkup quiz.

## Review feedback

- **Teaching-method skill review (principle-first teaching):** 13 AI judgment questions, how to read notation (Σ, e, φ, σ, R², etc.), added hand-calculation examples — `src/pages/_teaching.py`
- **Persona audit (persona-review):** fixed code example errors, fixed dashboard label overlaps, added runnable Colab notebooks and an instructor guide, and changed mobile (width 700px or less) and data-saver mode so the 3D tower loads only when the button is pressed

## Where we wrote differently from the raw data (main items)

| Session | Raw data | This series |
|---|---|---|
| 5·6·9·10 | Fish, wine, and sea bass practice data | The same process on fintech-data bank customer, insurance, and marketing data |
| 11 | yfinance PayPal stock prices (vary by run time) | Added Korean stock prices 2013–2019 from the repository + "tomorrow = today" baseline comparison |
| 7 | Insurance claim case "accuracy 77% → 97%" | On the same data, "no claims for everyone" scores 98.5%, so it is explained using recall and AUC |
| 7 | Bank churn ratio 99:1 | Actual 84:16 (8,500 : 1,627) |
| 3·4·5 | A question whose answer key differed from the explanation | Fixed in the Session 8 midterm check |
| Session number | Manuscript Sessions 8–13 | Sessions 9–14 of this series (midterm check inserted at Session 8) |

Details are in the "Where this differs from the source data" section of each page's footer. The finance sessions (11 and 13) and stock experiments are **for educational purposes only and are not investment advice.**

## Files

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Rebuild

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Adding cover images

Save the images from Genspark in the `incoming/` folder at the repository root with the names `cover_00.png` through `cover_15.png`, then:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Sources

- Ahn Sangsun (2024). Fundamentals of Fintech Data Analysis, lecture manuscripts for Sessions 1–13, v1.0–1.1 (NCS Fintech Data Analysis 2001010802_19v2).
- Practice data: fintech-data, Revolution through Revolution6, https://github.com/fintech-data

---

Written by Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · CEO, M-Robo Inc.

The names, settings, and artwork of the characters (the Doctor · the Assistant (Haru) · the Fruit Fly Researcher · AbaBot · Sia · Moa · X1–X3) are copyright Ahn Sangsun (individual) and may not be used without permission. Images: character pack (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer character pack).

---

<a id="zh"></a>

# 金融科技数据分析基础 — 研究室解读

![金融科技数据分析基础目录画面](assets/og_series.jpg)

> 金融科技公司的数据从哪里来，如何被整理，预测什么，又如何被保护？

本系列是将讲义「金融科技数据分析基础」第1~13课重新制作为**面向非专业读者的实验室解说页面**。在第8课(期中)和第15课(期末)插入总结与测验，**共15课**。博士 · 助手(Haru) · 果蝇研究员 · 算盘宝负责讲解，对决中实习生西娅·茉雅担任裁判，尚未公开的成员 X1·X2·X3 坐在观众席。

所有实验·对决·仪表板，都是将 **[fintech-data](https://github.com/fintech-data)的真实公开金融数据**复制到本仓库 `data/` 后计算的。

- **直接访问:** https://adminmrobo.github.io/fintech_data_analysis/index.zh.html

## 语言

本系列提供韩语原版及6种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为支持的语言，则会切换到该语言版本。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接访问 |
|---|---|---|
| 한국어 | `index.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 首页 — FinData 集团汝矣岛总部大楼 (3D)

虚构的金融科技企业 **FinData 集团(FinData Group)** 汝矣岛总部是**双子塔**。西楼有1~7层(第一部分)，东楼上层有9~14层(第二部分)和15层瞭望台，连接两栋楼的**第8层天桥休息室**进行期中检查。一门课对应一个部门，一个部门对应一层楼。

| 楼层 | 部门 | 页面 |
|---|---|---|
| 15F (东楼) | 瞭望台 · 期末检查 | 15 期末总结与测验 (第9~14课) |
| 14F | 信息保护·数据治理中心 | 14 数据安全与质量管理 |
| 13F | 智能投顾事业部 | 13 数据驱动的金融科技服务策划 |
| 12F | 数据可视化工作室 | 12 金融科技数据可视化 |
| 11F | 市场数据实验室 | 11 深度学习模型与时间序列数据分析 |
| 10F | 信用风险建模室 | 10 回归模型(2) — 逻辑回归·决策树·特征工程 |
| 9F | 保险定价团队 | 09 回归模型(1) |
| 8F (天桥) | 期中检查休息室 | 08 期中总结与测验 (第1~7课) |
| 7F | 模型验证室 | 07 数据分析模型的评估 |
| 6F | 客户流失分析团队 | 06 数据分析实践 — KNN·SVM·划分·标准化 |
| 5F | 数据预处理中心 | 05 分类模型(1) — Colab与预处理 |
| 4F | 分析工具支持室 | 04 数据分析概念的理解 |
| 3F | 数据策划室 | 03 数据分析的准备 — 收集计划 |
| 2F | 数据收集团队 | 02 金融科技数据收集技术 |
| 1F | 金融科技战略策划室 | 01 金融科技行业的理解与金融科技数据 |
| L | 大厅 · 服务台 | 目录 |

封面 16 张均为 16 位像素画。3D 使用 three.js(jsdelivr CDN)绘制。若无法加载，仅通过右侧指示牌也可以移动。公司·分公司设置为说明用虚构设定。

## 构成与对决

| 页面 | 实践数据 | 对决 | 结果 |
|---|---|---|---|
| [01](01_fintech_industry.zh.html) | 银行客户 10,127人 | 行为1列 vs 人口统计16列 (AUC) | 果蝇 |
| [02](02_data_collection.zh.html) | 保险1,338人 · 钓鱼1,353个 | 检查的600条 vs 标签错误947条 (召回率) | 果蝇 |
| [03](03_collection_plan.zh.html) | 贷款数据字典78列 · 股价 | 每月1次收集 vs 每天收集 (误差) | 算盘宝 |
| [04](04_analysis_concepts.zh.html) | 银行客户 | 按测试分数选出的 k=15 vs 训练分数99.8%的 k=1 | 果蝇 |
| [05](05_preprocessing.zh.html) | 银行客户 | 保留Unknown类别 vs 删除行 | 平局 |
| [06](06_knn_svm.zh.html) | 银行客户 | 标准化SVM vs 原样SVM (召回率) | 果蝇 |
| [07](07_model_evaluation.zh.html) | 旅行保险 63,326条 | 逻辑回归 vs “全部无理赔” | 有条件 |
| [08](08_midterm_review.zh.html) | — | 期中检查：教材35题 · 计算7题 | — |
| [09](09_regression.zh.html) | 购物网站1,000人 · 保险 | 线性 vs KNN回归 (外推MAE) | 果蝇 |
| [10](10_logistic_tree.zh.html) | 银行客户 · 保险 · 破产6,819家公司 | 基础特征3个 vs 构造特征6个 (R²) | 算盘宝 |
| [11](11_deep_learning_timeseries.zh.html) | 股价 2013~2019 | “明天 = 今天” vs AR(10) (MAE) | 果蝇 |
| [12](12_visualization.zh.html) | 保险 · 股价 · 国际指标 | 中位数 vs 平均值 (MAE / RMSE) | 有条件 |
| [13](13_robo_advisor.zh.html) | 股价 2013~2019 | 买入持有 vs 均线交叉 (亚马逊 / 比特币) | 有条件 |
| [14](14_security_quality.zh.html) | 保险 · 原始数据全部 | 细分去标识 vs 粗分去标识 (风险人数) | 算盘宝 |
| [15](15_final_review.zh.html) | — | 期末检查：教材30题 · 计算6题 | — |

对决结果为果蝇6 · 算盘宝3 · 有条件3 · 平局1，为避免“只要怀疑就赢”的误解而进行了区分。

## 各课次页面的结构

3D总部大楼 → 封面 → 英雄区 → **致初次来访者 — 本页用3行说明** → 实验室成员 → 为什么是这个主题 → 步骤①②③ → **一览仪表板** → 对决 → 总结 → 结语 → 知识索引 → 本体·文献包 → 页脚。

每个步骤包括：本步骤要带走的一件事 · 为什么用这种方法 · **助手(Haru)替不擅长数学公式的读者提问**(学校数学单元 → 公式片段表 → 用数字算一遍) · 用日常来比喻 | 在数据分析中 · 步骤对话 · 实验 · 解法与局限 · 工作中如何使用 · 折叠的Python代码 · 随堂测验(步骤③包含 **AI判断** 题1道)。

所有页面背景均为白色，各页面无需外部文件即可打开(仅字体·3D 使用 CDN)。

## 实践笔记本与讲师指南

- **各课次 Colab 笔记本** `notebooks/` — 共13个(01~07, 09~14)。用相同数据和相同种子(42)重新计算页面中的实验·对决数字，并保存了运行结果。各页面的3行摘要框与代码框中都有「在 Colab 中打开」链接。
  例：[在 Colab 中打开 01 笔记本](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **讲师授课指南** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 以100分钟为基准的授课流程、各课3行摘要·各步骤核心·对决设置·板书语句·与原始数据不同之处。

## 实际动手的数据分析篇 (独立内容)

与讲座课次分开，是**亲自运行 fintech-data 实践代码并阅读结果**的系列。

| 篇 | 页面 | 代码·数据 | 图像说明 |
|---|---|---|---|
| #01 · 导入6个公开金融数据代码 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.zh.html) | [`hands_on/01/`](hands_on/01/) — 以代码 A~F 名称复制 Revolution~Revolution6，原始·运行版笔记本·数据 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 中，实验室成员分为两个小组(果蝇小组：果蝇研究员·西娅·Haru·X2 / 算盘宝小组：算盘宝·茉雅·X1·X3)，以小组发表·个人发表·可视化对决·咨询的方式进行，博士担任裁判。每一轮都有代码做了什么 · 数据摘要 · 运行结果 · AI判断区 · 随堂测验。

## 审阅反映

- **教学法技能(先原理的教学法)审阅：** AI判断题13道、符号阅读方法(Σ·e·φ·σ·R² 等)、补充手算示例 — `src/pages/_teaching.py`
- **角色审计(persona-review)：** 修正代码示例错误、修正仪表板标签重叠、新增可运行的 Colab 笔记本·讲师指南、在手机(宽度700px以下)·省流模式下改为仅在点击按钮时加载3D大楼

## 与原始数据不同之处 (主要项目)

| 课次 | 原始数据 | 本系列 |
|---|---|---|
| 5·6·9·10 | 鱼·葡萄酒·鲈鱼实践数据 | 用 fintech-data 银行客户·保险·营销数据走同一过程 |
| 11 | yfinance PayPal 股价(每次运行结果不同) | 仓库内股价 2013~2019 + 新增“明天 = 今天”基准比较 |
| 7 | 保险理赔案例 “准确率 77% → 97%” | 同一数据中“全部无理赔”即为98.5%，因此用召回率·AUC说明 |
| 7 | 银行流失比例 99:1 | 实际为 84:16 (8,500 : 1,627) |
| 3·4·5 | 练习题答案标示与解说不一致的题目 | 在第8课期中检查中已更正 |
| 课次编号 | 讲义第8~13课 | 本系列第9~14课 (第8课插入期中检查) |

详细内容请见各页页脚的“与原始数据不同之处”。金融相关课次(11·13)和股价实验**仅用于教学，不构成投资建议。**

## 文件

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 重新构建

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 放入封面图画

将从 Genspark 获得的图画保存到仓库根目录的 `incoming/` 文件夹，命名为 `cover_00.png` ~ `cover_15.png`，然后：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出处

- 安尚善 (2024). 金融科技数据分析基础 第1~13课讲义 v1.0~1.1 (NCS 金融科技数据分析 2001010802_19v2).
- 实践数据: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

作者 · 安尚善 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo 公司 CEO

角色(博士 · 助手(Haru) · 果蝇研究员 · 算盘宝 · 西娅 · 茉雅 · X1~X3)的名称·设定·图画著作权归安尚善(个人)所有，未经许可不得使用。图画：角色包 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 角色包)。

---

<a id="ja"></a>

# フィンテックデータ分析基礎 — 研究室解説

![フィンテックデータ分析の基礎 目次の画面](assets/og_series.jpg)

> フィンテック企業のデータはどこから来て、どう磨かれ、何を当て、どう守られるのか？

講義原稿『フィンテックデータ分析の基礎』1〜13回目を、**非専門の読者向けの研究室解説ページ**として作り直したシリーズです。8回目（中間）と15回目（期末）に要約とクイズを挟み、**全15回**です。博士・助手（ハル）・ショウジョウバエ研究員・算盤ボットが進行し、対決ではインターンのシアとモアが審判を、まだ公開されていない仲間X1・X2・X3が観客席を担当します。

すべての実験・対決・ダッシュボードは、**[fintech-data](https://github.com/fintech-data)の実際の公開金融データ**を、このリポジトリの`data/`にコピーして計算しています。

- **すぐ見る：** https://adminmrobo.github.io/fintech_data_analysis/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語ですぐ開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 最初の画面 — ピンデータグループ 汝矣島本社タワー（3D）

架空のフィンテック企業**ピンデータグループ（FinData Group）**の汝矣島本社は**双子のタワー**です。西館に1〜7階（第1部）、東館の高層部に9〜14階（第2部）と15階の展望台があり、二つの棟を結ぶ**8階のスカイブリッジラウンジ**で中間点検を行います。一つの回が一つの部署、一つの部署が一つのフロアです。

| 階 | 部署 | ページ |
|---|---|---|
| 15F（東館） | 展望台・期末点検 | 15 期末のまとめとクイズ（9〜14回目） |
| 14F | 情報保護・データガバナンスセンター | 14 データセキュリティと品質管理 |
| 13F | ロボアドバイザー事業部 | 13 データ基盤のフィンテックサービス企画 |
| 12F | データ可視化スタジオ | 12 フィンテックデータの可視化 |
| 11F | マーケットデータラボ | 11 深層学習モデルと時系列データ分析 |
| 10F | 信用リスクモデリング室 | 10 回帰モデル(2) — ロジスティック・決定木・特徴量エンジニアリング |
| 9F | 保険価格算定チーム | 09 回帰モデル(1) |
| 8F（スカイブリッジ） | 中間点検ラウンジ | 08 中間のまとめとクイズ（1〜7回目） |
| 7F | モデル検証室 | 07 データ分析モデルの評価 |
| 6F | 顧客離脱分析チーム | 06 データ分析実習 — KNN・SVM・分割・標準化 |
| 5F | データ前処理センター | 05 分類モデル(1) — Colabと前処理 |
| 4F | 分析ツール支援室 | 04 データ分析の概念の理解 |
| 3F | データ企画室 | 03 データ分析の準備 — 収集計画 |
| 2F | データ収集チーム | 02 フィンテックデータの収集技術 |
| 1F | フィンテック戦略企画室 | 01 フィンテック産業の理解とフィンテックデータ |
| L | ロビー・案内デスク | 目次 |

表紙の16枚はすべて16ビットのドット絵です。3Dはthree.js（jsdelivr CDN）で描画します。読み込めない場合は、右側の案内板だけで移動できます。会社・支社の設定は説明用の架空の設定です。

## 構成と対決

| ページ | 実習データ | 対決 | 結果 |
|---|---|---|---|
| [01](01_fintech_industry.ja.html) | 銀行の顧客10,127人 | 行動1列 vs 人口統計16列（AUC） | ショウジョウバエ |
| [02](02_data_collection.ja.html) | 保険1,338人 · フィッシング1,353件 | 点検した600件 vs ラベル誤り947件（再現率） | ショウジョウバエ |
| [03](03_collection_plan.ja.html) | ローンデータ辞書78列 · 株価 | 月1回の収集 vs 毎日の収集（誤差） | アバボット |
| [04](04_analysis_concepts.ja.html) | 銀行の顧客 | テストの点数で選んだk=15 vs 学習の点数99.8%のk=1 | ショウジョウバエ |
| [05](05_preprocessing.ja.html) | 銀行の顧客 | Unknownのカテゴリを残す vs 行を削除 | 引き分け |
| [06](06_knn_svm.ja.html) | 銀行の顧客 | 標準化したSVM vs そのままのSVM（再現率） | ショウジョウバエ |
| [07](07_model_evaluation.ja.html) | 旅行者保険63,326件 | ロジスティック vs「全員請求なし」 | 条件付き |
| [08](08_midterm_review.ja.html) | — | 中間点検：教材35問 · 計算7問 | — |
| [09](09_regression.ja.html) | ショッピングモール1,000人 · 保険 | 線形 vs KNN回帰（外挿MAE） | ショウジョウバエ |
| [10](10_logistic_tree.ja.html) | 銀行の顧客 · 保険 · 倒産6,819社 | 基本特徴量3個 vs 作った特徴量6個（R²） | アバボット |
| [11](11_deep_learning_timeseries.ja.html) | 株価 2013〜2019 | 「明日 = 今日」 vs AR(10)（MAE） | ショウジョウバエ |
| [12](12_visualization.ja.html) | 保険 · 株価 · 国際指標 | 中央値 vs 平均（MAE / RMSE） | 条件付き |
| [13](13_robo_advisor.ja.html) | 株価 2013〜2019 | 買って保有 vs 移動平均のクロス（Amazon / ビットコイン） | 条件付き |
| [14](14_security_quality.ja.html) | 保険 · 元データ全体 | まとめが少ない非識別化 vs 大きくまとめた非識別化（危険人数） | アバボット |
| [15](15_final_review.ja.html) | — | 期末点検：教材30問 · 計算6問 | — |

対決の結果は ショウジョウバエ6 · 算盤ボット3 · 条件付き3 · 引き分け1 で、「疑うだけなら勝つ」という誤解が生まれないよう分けました。

## 各回ページの構成

3D本社タワー → 表紙 → ヒーロー → **初めての方へ — このページを3行で** → 研究室のメンバー → なぜこのテーマか → 段階 ①②③ → **一目で見るダッシュボード** → 対決 → まとめ → アウトロ → 知識索引 → オントロジー・書誌パッケージ → フッター。

段階ごとに：この段階で持ち帰る一つのこと · なぜこの方法を使うのか · **数式が苦手な助手が代わりに質問します**（学校の数学の単元 → 式の部品の表 → 数字で一度やってみる） · 日常でいえば | データ分析では · 段階の会話 · 実験 · 解き方と限界 · 業務で使うとき · 折りたたんだPythonコード · 確認クイズ（段階③には**AIの判断**問題1問）。

画面はすべて白背景で、各ページは外部ファイルなしで開きます（フォントと3Dだけ CDN）。

## 実習ノートブックと講師用ガイド

- **回ごとのColabノートブック** `notebooks/` — 13個（01〜07、09〜14）。ページの実験・対決の数字を同じデータ・同じシード（42）で計算し直せ、実行結果まで保存されています。各ページの3行要約ボックスとコードボックスに「Colabで開く」リンクがあります。
  例：[01 ノートブックをColabで開く](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **講師用の進行ガイド** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100分基準の進行順、回ごとの3行要約・段階ごとの要点・対決の設定・板書の文・元データと違う箇所。

## 実際にやってみるデータ分析編（独立コンテンツ）

講義の回とは別に、fintech-data の実習コードを**自分で動かし、結果を読む**シリーズです。

| 編 | ページ | コード・データ | 画像の指示文 |
|---|---|---|---|
| #01 · 公開金融データのコード6個を読み込む | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ja.html) | [`hands_on/01/`](hands_on/01/) — Revolution〜Revolution6をコードA〜Fの名前でコピー、原本・実行版ノートブック・データ | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01は、研究室のメンバーが二つのチーム（ショウジョウバエチーム：ショウジョウバエ研究員・シア・ハル・X2 ／ 算盤ボットチーム：算盤ボット・モア・X1・X3）に分かれ、グループ発表・個人発表・可視化対決・相談で進め、博士が審判を務めます。ラウンドごとに、コードがすること・データの要約・実行結果・AI判断コーナー・確認クイズがあります。

## レビュー反映

- **教育法スキル（原理先行の教育法）レビュー：** AI判断問題13問、記号の読み方（Σ・e・φ・σ・R²など）、手計算の例の補強 — `src/pages/_teaching.py`
- **ペルソナ監査（persona-review）：** コード例の誤りを修正、ダッシュボードのラベルの重なりを修正、実行可能なColabノートブック・講師用ガイドを追加、スマートフォン（幅700px以下）・データ節約モードでは3Dタワーをボタンを押したときだけ読み込むよう変更

## 元データと違えて書いた箇所（主な項目）

| 回 | 元データ | このシリーズ |
|---|---|---|
| 5·6·9·10 | 魚・ワイン・スズキの実習データ | fintech-dataの銀行顧客・保険・マーケティングデータで同じ過程 |
| 11 | yfinanceのPayPal株価（実行時点ごとに変わる） | リポジトリ内の株価 2013〜2019 + 「明日 = 今日」を基準比較に追加 |
| 7 | 保険請求の事例「正解率 77% → 97%」 | 同じデータで「全員請求なし」が98.5%のため、再現率・AUCで説明 |
| 7 | 銀行の離脱比率 99:1 | 実際は 84:16（8,500 : 1,627） |
| 3·4·5 | 問題演習の正解表示が解説と異なる問題 | 8回目の中間点検で修正 |
| 回番号 | 原稿 8〜13回目 | このシリーズ 9〜14回目（8回目に中間点検） |

詳細は各ページのフッターの「元データと違えて書いた箇所」にあります。金融の回（11・13）と株価の実験は**教育用であり、投資助言ではありません。**

## ファイル

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 再ビルドする

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 表紙の絵を入れる

Gensparkで受け取った絵をリポジトリのルートにある`incoming/`フォルダに`cover_00.png`〜`cover_15.png`の名前で入れて：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出典

- 安相善（2024）．フィンテックデータ分析の基礎 1〜13回目の講義原稿 v1.0〜1.1（NCSフィンテックデータ分析 2001010802_19v2）．
- 実習データ：fintech-data、Revolution〜Revolution6、https://github.com/fintech-data

---

文・安相善（[www.ahnboat.xyz](https://www.ahnboat.xyz)）・(株)M-Robo 代表

キャラクター（博士・助手（ハル）・ショウジョウバエ研究員・算盤ボット・シア・モア・X1〜X3）の名前・設定・絵の著作権は安相善（個人）にあり、許可なく使用できません。絵：キャラクターパック（fruitfly-lab-expressions @ 86d04ac、ahnboat_lab_explainer キャラクターパック）。

---

<a id="uz"></a>

# Fintech maʼlumot tahlili asoslari — tadqiqot laboratoriyasi sharhi

![Fintech ma'lumot tahlili asoslari mundarija ekrani](assets/og_series.jpg)

> Fintech kompaniyasining ma'lumoti qayerdan keladi, qanday tozalanadi, nimani bashorat qiladi va qanday himoyalanadi?

Bu seriya "Fintech ma'lumot tahlili asoslari" 1–13-dars matni asosida **noekspertlar uchun tadqiqot laboratoriyasi sharhi sahifalari** sifatida qayta yaratilgan. 8-dars (oraliq) va 15-dars (yakuniy) da xulosa va test qo'shilgan, shuning uchun jami **15 dars**. Doktor · yordamchi (Haru) · meva pashshasi tadqiqotchisi · AbaBot olib boradi; bellashuvda stajyor Sia va Moa hakam, hali ochilmagan oila a'zolari X1, X2, X3 tomoshabin o'rnida.

Barcha tajriba, bellashuv va boshqaruv paneli **[fintech-data](https://github.com/fintech-data) dagi haqiqiy ochiq moliyaviy ma'lumot** bilan hisoblangan va bu repozitoriyning `data/` papkasiga nusxalangan.

- **Bu yerdan koʻring:** https://adminmrobo.github.io/fintech_data_analysis/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi nusxada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bu yerdan koʻring |
|---|---|---|
| 한국어 | `index.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Birinchi ekran — FinData Group Yeouido bosh ofis minorasi (3D)

Xayoliy fintech kompaniyasi **FinData Group (FinData Group)** Yeouido bosh ofisi **egizak minoralar**dan iborat. Gʻarbiy minorada 1–7-qavatlar (1-qism), sharqiy minoraning yuqori qismida 9–14-qavatlar (2-qism) va 15-qavatdagi kuzatuv maydoni bor; ikki binoni bogʻlovchi **8-qavatdagi osma koridor lounge**da oraliq nazorat oʻtkaziladi. Bir dars — bitta boʻlim, bitta boʻlim — bitta qavat.

| Qavat | Boʻlim | Sahifa |
|---|---|---|
| 15-qavat (sharqiy minora) | Kuzatuv maydoni · yakuniy takrorlash | 15 Yakuniy xulosa va test (9–14-darslar) |
| 14F | Axborot xavfsizligi va ma’lumot boshqaruvi markazi | 14 Ma'lumot xavfsizligi va sifatini boshqarish |
| 13F | Robo-maslahatchi bo‘limi | 13 Ma'lumotga asoslangan fintech xizmatini rejalashtirish |
| 12F | Ma'lumot vizualizatsiyasi studiyasi | 12 Fintech ma'lumotlarini vizualizatsiya qilish |
| 11F | Bozor ma’lumotlari laboratoriyasi | 11 Chuqur oʻqitish modellari va vaqt qatorlari tahlili |
| 10F | Kredit riskini modellashtirish xonasi | 10 Regressiya modellari (2) — logistik, qaror daraxti, xususiyat muhandisligi |
| 9F | Sugʻurta narxlash jamoasi | 09 Regressiya modellari (1) |
| 8-qavat (osma koridor) | Oraliq nazorat lounge'i | 08 Oraliq xulosa va test (1–7-darslar) |
| 7F | Model tekshiruv xonasi | 07 Ma'lumot tahlili modellarini baholash |
| 6F | Mijoz ketishini tahlil qilish jamoasi | 06 Ma'lumot tahlili amaliyoti — KNN·SVM·bo'lish·standartlashtirish |
| 5F | Ma'lumotni oldindan ishlash markazi | 05 Tasniflash modellari (1) — Colab va qayta ishlash |
| 4F | Tahlil vositalari xizmati | 04 Ma'lumot tahlili tushunchalarini tushunish |
| 3F | Ma'lumotlar rejalashtirish xonasi | 03 Ma'lumot tahlilига tayyorgarlik — yigʻish rejasi |
| 2F | Ma'lumot yigʻish jamoasi | 02 Fintech ma'lumotlarini yigʻish texnologiyasi |
| 1F | Fintech strategik rejalashtirish xonasi | 01 Fintech sanoatini tushunish va fintech ma'lumoti |
| L | Lobbi · axborot stoli | Mundarija |

Muqovaning 16 ta rasmi barchasi 16 bitli piksel sanʼatida. 3D tasvirni three.js (jsdelivr CDN) chizadi. Yuklanmasa, oʻng tomondagi yoʻriqnoma bilan ham yurish mumkin. Kompaniya va filial sozlamalari tushuntirish uchun oʻylab topilgan.

## Tuzilma va bellashuv

| Sahifa | Amaliy ma'lumot | Bellashuv | Natija |
|---|---|---|---|
| [01](01_fintech_industry.uz.html) | Bank mijozlari 10 127 kishi | Xatti-harakat 1 ustun va demografiya 16 ustun (AUC) | Pashsha |
| [02](02_data_collection.uz.html) | Sug'urta 1 338 kishi · fishing 1 353 ta | Tekshirilgan 600 ta va yorliq xatosi 947 ta (qamrov) | Pashsha |
| [03](03_collection_plan.uz.html) | Kredit ma'lumoti lugʻati 78 ustun · aksiya narxi | Oyiga 1 marta yigʻish va har kuni yigʻish (xato) | AbaBot |
| [04](04_analysis_concepts.uz.html) | Bank mijozi | Test ballari bo'yicha tanlangan k=15 va o'quv ballari 99.8% bo'lgan k=1 | Pashsha |
| [05](05_preprocessing.uz.html) | Bank mijozi | Unknown toifasini saqlash va qatorlarni o'chirish | Durrang |
| [06](06_knn_svm.uz.html) | Bank mijozi | Standartlashtirilgan SVM va standartlashtirilmagan SVM (qamrov) | Pashsha |
| [07](07_model_evaluation.uz.html) | Sayohat sug'urtasi 63 326 ta | Logistik va "hech kim da'vo qilmaydi" taqqoslash | Shartli |
| [08](08_midterm_review.uz.html) | — | Oraliq nazorat: darslik 35 savol · hisob 7 masala | — |
| [09](09_regression.uz.html) | Onlayn do'kon 1 000 kishi · sug'urta | Chiziqli va KNN regressiya (ekstrapolyatsiya MAE) | Pashsha |
| [10](10_logistic_tree.uz.html) | Bank mijozlari · sug'urta · bankrotlik 6 819 ta kompaniya | Asosiy 3 xususiyat va yaratilgan 6 xususiyat (R²) | AbaBot |
| [11](11_deep_learning_timeseries.uz.html) | Aksiya narxi 2013–2019 | "Ertaga = bugun" va AR(10) (MAE) | Pashsha |
| [12](12_visualization.uz.html) | Sugʻurta · aksiya narxi · xalqaro koʻrsatkichlar | Mediana va oʻrtacha (MAE / RMSE) | Shartli |
| [13](13_robo_advisor.uz.html) | Aksiya narxi 2013–2019 | Ushlab turish va harakatlanuvchi oʻrtacha kesishmasi (Amazon / Bitcoin) | Shartli |
| [14](14_security_quality.uz.html) | Sugʻurta · barcha asl ma'lumotlar | Kam guruhlangan va koʻp guruhlangan shaxssizlantirish (xavfli shaxslar soni) | AbaBot |
| [15](15_final_review.uz.html) | — | Yakuniy nazorat: darslik 30 savol · hisob 6 masala | — |

Bellashuv natijasi: meva pashshasi 6 · AbaBot 3 · shartli 3 · durang 1 — "faqat shubhalansangiz yutasiz" degan tushuncha paydo bo'lmasligi uchun ajratilgan.

## Har bir dars sahifasining tuzilmasi

3D bosh ofis minorasi → muqova → kirish → **Yangi kelganlarga — bu sahifani 3 qatorda** → laboratoriya a'zolari → nega bu mavzu → bosqichlar ①②③ → **bir qarashda boshqaruv paneli** → bellashuv → xulosa → xayrlashuv → bilimlar indeksi → ontologiya·bibliografiya toʻplami → pastki qism.

Har bir bosqichda: bu bosqichdan bitta narsa · nega bu usul · **matematik formulalardan qiynaladigan yordamchi nima deb soʻraydi** (maktab matematikasi → formula boʻlaklari jadvali → raqamlar bilan bir marta hisoblash) · kundalik hayotda | ma'lumot tahlilida · bosqich suhbati · tajriba · yechim va cheklovlar · ishda qoʻllash · yopiq Python kodi · tekshiruv testi (③ bosqichida **AI hukmi** savoli bor).

Barcha ekranlar oq fonda, har bir sahifa tashqi fayllarsiz ochiladi (faqat shrift va 3D CDN orqali).

## Amaliy noutbuklar va oʻqituvchi qoʻllanmasi

- **Darsma-dars Colab daftarlari** `notebooks/` — 13 ta (01–07, 09–14). Sahifadagi tajriba va bellashuv raqamlari bir xil ma'lumot va bir xil seed (42) bilan qayta hisoblanadi, ijro natijalari ham saqlangan. Har bir sahifadagi 3 qatorli xulosa va kod qutisida "Colab'da ochish" havolasi bor.
  Masalan: [01 noutbuk Colabda ochish](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Oʻqituvchi uchun dars rejasi** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100 daqiqalik tartib, har bir dars uchun 3 qatorli xulosa, bosqich asosiy jumlalari, bellashuv sozlamasi, taxtaga yoziladigan jumlalar, asl ma'lumotdan farq qilgan joylar.

## Haqiqiy ma'lumot tahlili amaliyoti (mustaqil kontent)

Dars boʻlimlaridan alohida, fintech-data amaliy kodlarini **oʻzingiz ishga tushirib, natijasini oʻqish** seriyasi.

| Qism | Sahifa | Kod · ma'lumot | Rasm koʻrsatmasi |
|---|---|---|---|
| #01 · Ochiq moliyaviy ma'lumot kodlarini yuklash (6 ta) | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.uz.html) | [`hands_on/01/`](hands_on/01/) — Revolution–Revolution6 ni A–F kod nomlari bilan nusxalash, asl nusxa, ishga tushirilgan noutbuk va ma'lumot | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 laboratoriya a'zolari ikki jamoaga boʻlinib (Pashsha jamoasi: Meva pashshasi tadqiqotchisi · Sia · Haru · X2 / AbaBot jamoasi: AbaBot · Moa · X1 · X3) guruh taqdimoti, yakka taqdimot, vizualizatsiya bellashuvi va maslahat bilan oʻtadi, Doktor hakamlik qiladi. Har bir raundda kod nima qilishi · ma'lumot xulosasi · ishga tushirish natijasi · AI hukmi burchagi · tekshiruv testi bor.

## Sharhlar natijasi

- **Oʻqitish usuli (avval tamoyil) sharhi:** AI hukmi savollari 13 ta, belgilarni oʻqish (Σ·e·φ·σ·R² va boshqalar), qoʻl hisobi misollari kuchaytirildi — `src/pages/_teaching.py`
- **Persona auditi (persona-review):** kod misollaridagi xatolar tuzatildi, boshqaruv panelidagi yorliqlar ustma-ust tushishi tuzatildi, ishlaydigan Colab noutbuk va oʻqituvchi qoʻllanmasi qoʻshildi, mobil (kengligi 700px va pastda) va ma'lumot tejash rejimida 3D minora faqat tugma bosilganda yuklanadi

## Asl ma'lumotdan farq qilgan joylar (asosiy bandlar)

| Dars | Asl ma'lumot | Bu seriya |
|---|---|---|
| 5·6·9·10 | Baliq·sharob·bass amaliy ma'lumoti | fintech-data bank mijozlari·sugʻurta·marketing ma'lumoti bilan xuddi shu jarayon |
| 11 | yfinance PayPal aksiya narxi (har ishga tushirishda oʻzgaradi) | Repodagi 2013–2019 yillar aksiyasi + "ertaga = bugun" asosidagi taqqoslash qo'shildi |
| 7 | Sug'urta da'vosi misoli "aniqlik 77% → 97%" | Bir xil ma'lumotda "hech kim da'vo qilmaydi" 98.5% bo'lgani uchun eslatma va AUC bilan tushuntirildi |
| 7 | Bank ketish nisbati 99:1 | Haqiqiy 84:16 (8 500 : 1 627) |
| 3·4·5 | Test savoli javob belgisi izohdan farq qiladigan savol | 8-darsdagi oraliq nazoratda tuzatildi |
| Dars raqami | Matn 8–13-darslar | Bu seriya 9–14-darslar (8-darsga oraliq nazorat) |

Batafsil ma'lumot har bir sahifa pastidagi "asl ma'lumotdan farqli joylar"da. Moliyaviy darslar (11 va 13) va aksiya tajribalari **o'quv maqsadida, investitsiya bo'yicha maslahat emas.**

## Fayllar

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Qayta yigʻish

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Muqova rasmini qoʻshish

Genspark'dan olingan rasmlarni repozitoriy ildizidagi `incoming/` papkasiga `cover_00.png` ~ `cover_15.png` nomlari bilan joylang va:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Manba

- Ahn Sangsun (2024). Fintech ma'lumot tahlili asoslari, 1–13-dars matni v1.0–1.1 (NCS Fintech ma'lumot tahlili 2001010802_19v2).
- Amaliy ma'lumot: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Matn · Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo kompaniyasi rahbari

Qahramonlar (Doktor · yordamchi (Haru) · Meva pashshasi tadqiqotchisi · AbaBot · Sia · Moa · X1–X3) nomlari, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga (shaxsan) tegishli, ruxsatsiz ishlatib boʻlmaydi. Rasmlar: qahramon paketi (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer qahramon paketi).

---

<a id="ru"></a>

# Основы анализа финтех-данных — комментарии лаборатории

![Оглавление серии Основы анализа финтех-данных](assets/og_series.jpg)

> Откуда берутся данные финтех-компании, как их очищают, что они предсказывают и как их защищают?

Эта серия переписывает конспект «Основы анализа финтех-данных», раунды 1–13, в **лабораторный разбор для читателей без технического образования**. Вставлены итоговые резюме и тесты на раунде 8 (промежуточный) и раунде 15 (итоговый) — **всего 15 раундов**. Ведут Доктор, ассистент (Хару), Исследователь-дрозофила и АбаБот; в поединках стажёры Сия и Моа судят, а ещё не раскрытые сотрудники X1, X2 и X3 сидят в зале.

Все эксперименты, поединки и панели посчитаны на **реальных открытых финансовых данных [fintech-data](https://github.com/fintech-data)**, скопированных в папку `data/` этого репозитория.

- **Открыть сразу:** https://adminmrobo.github.io/fintech_data_analysis/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Как выбрать: в меню вверху страницы — поле выбора языка 🌐, или нижний правый баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте в конец адреса, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Первый экран — головной офис группы FinData в Ёидо (3D)

Головной офис вымышленной финтех-компании **FinData Group** в Ёидо — **башни-близнецы**. В западном корпусе этажи 1–7 (часть 1), в восточном корпусе высокие этажи 9–14 (часть 2) и смотровая площадка на 15 этаже, а на 8 этаже, в **скайбридж-лаундже**, соединяющем корпуса, проходит промежуточная проверка. Один раунд — один отдел, один отдел — один этаж.

| Этаж | Отдел | Стр. |
|---|---|---|
| 15F (восточный корпус) | Смотровая площадка · итоговая проверка | 15 Итоговое резюме и тест (раунды 9–14) |
| 14F | Центр информационной безопасности и управления данными | 14 Безопасность и управление качеством данных |
| 13F | Подразделение робо-советников | 13 Проектирование финтех-сервисов на основе данных |
| 12F | Студия визуализации данных | 12 Визуализация финтех-данных |
| 11F | Лаборатория рыночных данных | 11 Модели глубокого обучения и анализ временных рядов |
| 10F | Лаборатория моделирования кредитного риска | 10 Модели регрессии (2) — логистическая, деревья решений, инжиниринг признаков |
| 9F | Отдел ценообразования страхования | 09 Модели регрессии (1) |
| 8F (скайбридж) | Зал промежуточной проверки | 08 Промежуточное резюме и тест (раунды 1–7) |
| 7F | Зал проверки моделей | 07 Оценка моделей анализа данных |
| 6F | Отдел анализа оттока клиентов | 06 Практика анализа данных — KNN, SVM, разбиение, стандартизация |
| 5F | Центр предобработки данных | 05 Модели классификации (1) — Colab и предобработка |
| 4F | Отдел поддержки аналитических инструментов | 04 Понятия анализа данных |
| 3F | Отдел планирования данных | 03 Подготовка к анализу — план сбора |
| 2F | Команда сбора данных | 02 Технологии сбора финтех-данных |
| 1F | Отдел стратегического планирования финтеха | 01 Понимание финтех-индустрии и финтех-данных |
| L | Холл · стойка информации | Оглавление |

Все 16 обложек — пиксель-арт 16-бит. 3D рисуется через three.js (CDN jsdelivr). Если его не удалось загрузить, переходить можно и по указателю справа. Настройки компании и филиалов — вымышленные, для пояснения.

## Состав и поединки

| Стр. | Учебные данные | Поединки | Результаты |
|---|---|---|---|
| [01](01_fintech_industry.ru.html) | 10 127 клиентов банка | Поведение 1 столбец против демографии 16 столбцов (AUC) | Дрозофила |
| [02](02_data_collection.ru.html) | Страхование 1 338 человек · фишинг 1 353 записи | Проверено 600 записей против 947 ошибок меток (полнота) | Дрозофила |
| [03](03_collection_plan.ru.html) | 78 столбцов данных о кредитах · цены акций | Сбор раз в месяц против ежедневного (погрешность) | АбаБот |
| [04](04_analysis_concepts.ru.html) | Клиенты банка | k=15 по баллу на контроле против 99,8% на обучении при k=1 | Дрозофила |
| [05](05_preprocessing.ru.html) | Клиенты банка | Сохранить категорию Unknown против удаления строк | Ничья |
| [06](06_knn_svm.ru.html) | Клиенты банка | SVM со стандартизацией против без неё (полнота) | Дрозофила |
| [07](07_model_evaluation.ru.html) | 63 326 случаев страхования путешествий | Логистическая регрессия против «никто не обращается» | Условно |
| [08](08_midterm_review.ru.html) | — | Промежуточная проверка: 35 вопросов из учебника · 7 расчётных задач | — |
| [09](09_regression.ru.html) | 1 000 клиентов магазина · страхование | Линейная против KNN-регрессии (экстраполяция MAE) | Дрозофила |
| [10](10_logistic_tree.ru.html) | Клиенты банка · страхование · дефолт 6 819 компаний | 3 базовых признака против 6 созданных (R²) | АбаБот |
| [11](11_deep_learning_timeseries.ru.html) | Цены акций 2013–2019 | «Завтра = сегодня» против AR(10) (MAE) | Дрозофила |
| [12](12_visualization.ru.html) | Страхование · цены акций · международные показатели | Медиана против среднего (MAE / RMSE) | Условно |
| [13](13_robo_advisor.ru.html) | Цены акций 2013–2019 | Купить и держать против пересечения скользящих средних (Amazon / биткоин) | Условно |
| [14](14_security_quality.ru.html) | Страхование · полный исходный набор | Слабое обезличивание против сильного (количество людей под риском) | АбаБот |
| [15](15_final_review.ru.html) | — | Итоговая проверка: 30 вопросов из учебника · 6 расчётных задач | — |

Итоги поединков: дрозофила 6 · АбаБот 3 · условно 3 · ничья 1. Чтобы не возникало вывода «достаточно сомневаться, чтобы выиграть», результаты разделены по критериям.

## Структура страниц раундов

3D-головной офис → обложка → герой → **Для тех, кто пришёл впервые — эта страница в 3 строках** → команда лаборатории → почему эта тема → этапы ①②③ → **Панель одним взглядом** → поединок → итоги → заключение → индекс знаний → пакет онтологии и библиографии → нижний колонтитул.

На каждом этапе: главная мысль этапа · почему выбран этот метод · **ассистент, который не любит математические формулы, задаёт вопросы за вас** (школьный раздел математики → таблица частей формулы → разобрать на числах) · в быту это · в анализе данных · беседа этапа · эксперимент · разбор и ограничения · как применить на работе · свёрнутый код на Python · вопросы для проверки (на этапе ③ — один вопрос **Суждение ИИ**).

Все экраны на белом фоне, каждая страница открывается без внешних файлов (CDN только для шрифтов и 3D).

## Практические ноутбуки и руководство для преподавателя

- **Ноутбуки Colab по раундам** `notebooks/` — 13 шт. (01–07, 09–14). Они пересчитывают цифры экспериментов и поединков на страницах на тех же данных и с тем же seed (42), сохранённые результаты выполнения тоже есть. В поле «3 строки» и в блоках кода на каждой странице есть ссылка «Открыть в Colab».
  Пример: [Открыть ноутбук 01 в Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Руководство для ведущего** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — порядок проведения на 100 минут, 3 строки и ключевые этапы по раундам, настройки поединков, фразы для доски, что записано иначе, чем в исходных данных.

## Практика анализа данных своими руками (отдельный материал)

Отдельная серия, не связанная с раундами курса: вы **сами запускаете** код практики fintech-data и **читаете результат**.

| Часть | Страница | Код · данные | Описание изображения |
|---|---|---|---|
| #01 · Загрузка 6 открытых финансовых наборов данных | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ru.html) | [`hands_on/01/`](hands_on/01/) — скопировать Revolution–Revolution6 под именами код A–F, оригиналы, исполняемый ноутбук, данные | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 проходит так: сотрудники лаборатории делятся на две команды (команда дрозофилы: Исследователь-дрозофила · Сия · Хару · X2 / команда АбаБота: АбаБот · Моа · X1 · X3), проводят групповые и индивидуальные выступления, визуальный поединок и консультации, а Доктор судит. В каждом раунде есть: что делает код · сводка данных · результат выполнения · угол суждения ИИ · вопросы для проверки.

## Учтённые замечания

- **Проверка по методике обучения (сначала принцип):** 13 вопросов «Суждение ИИ», разбор чтения обозначений (Σ, e, φ, σ, R² и т. д.), добавлены расчёты вручную — `src/pages/_teaching.py`
- **Аудит персонажей (persona-review):** исправлены ошибки в примерах кода, исправлено наложение подписей на панелях, добавлены работающие ноутбуки Colab и руководство для преподавателя; на телефоне (ширина ≤ 700px) и в режиме экономии трафика 3D-башня загружается только по нажатию кнопки

## Где записано иначе, чем в исходных данных (основное)

| Раунд | Исходные данные | Эта серия |
|---|---|---|
| 5·6·9·10 | Учебные данные с рыбой, вином и окунем | Тот же ход работы на данных fintech-data: банк, страхование, маркетинг |
| 11 | Цены PayPal через yfinance (меняются при каждом запуске) | Цены 2013–2019 из репозитория + добавлено сравнение с «завтра = сегодня» |
| 7 | Пример страховых выплат «точность 77% → 97%» | На тех же данных «никто не обращается» даёт 98,5%, поэтому объяснено через полноту и AUC |
| 7 | Доля ухода клиентов банка 99:1 | Фактически 84:16 (8 500 : 1 627) |
| 3·4·5 | Вопрос, где отмеченный правильный ответ в тесте не совпадает с разбором | Исправлено на промежуточной проверке раунда 8 |
| Номер раунда | Раунды 8–13 конспекта | Раунды 9–14 этой серии (промежуточная проверка на раунде 8) |

Подробности — в блоке «Где записано иначе, чем в исходных данных» внизу каждой страницы. Финансовые раунды (11 и 13) и эксперименты с ценами акций **носят учебный характер и не являются инвестиционной консультацией.**

## Файлы

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Пересобрать

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Добавить изображения обложек

Поместите изображения, полученные от Genspark, в папку `incoming/` в корне репозитория под именами `cover_00.png` … `cover_15.png`, затем:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Источник

- Ан Сансон (2024). Основы анализа финтех-данных, конспекты лекций раундов 1–13, v1.0–1.1 (NCS финтех-анализ данных 2001010802_19v2).
- Учебные данные: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Текст · Ан Сансон ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · генеральный директор M-Robo

Имена, образы и рисунки персонажей (Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · Сия · Моа · X1–X3) принадлежат Ан Сансону (лицу) и не могут использоваться без разрешения. Изображения: набор персонажей (fruitfly-lab-expressions @ 86d04ac, набор персонажей ahnboat_lab_explainer).

---

<a id="vi"></a>

# Cơ sở phân tích dữ liệu fintech — Giải thích phòng nghiên cứu

![Màn hình mục lục Cơ sở phân tích dữ liệu fintech](assets/og_series.jpg)

> Dữ liệu của công ty fintech đến từ đâu, được làm sạch thế nào, dự đoán điều gì và được bảo vệ ra sao?

Chuỗi này dựng lại bản thảo bài giảng 「Cơ sở phân tích dữ liệu fintech」 bài 1~13 thành **trang giải thích phòng nghiên cứu cho người không chuyên**. Có kiểm tra giữa kỳ (bài 8) và tổng kết cuối kỳ (bài 15) xen kẽ, nên **tổng cộng 15 bài**. Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt; trong các đối đầu, thực tập sinh Sia và Moa làm trọng tài, còn các thành viên X1·X2·X3 chưa công bố ngồi ghế khán giả.

Mọi thí nghiệm, đối đầu và bảng điều khiển đều được tính từ **dữ liệu tài chính công khai thật của [fintech-data](https://github.com/fintech-data)**, đã sao chép vào thư mục `data/` của kho này.

- **Xem ngay:** https://adminmrobo.github.io/fintech_data_analysis/index.vi.html

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Màn hình đầu — tòa tháp trụ sở Yeouido của FinData Group (3D)

Trụ sở Yeouido của công ty fintech giả định **FinData Group** là **tòa tháp đôi**. Tòa Tây có tầng 1~7 (Phần 1), cánh Đông có tầng 9~14 (Phần 2) và đài quan sát tầng 15, còn **sảnh cầu nối tầng 8** nối hai cánh là nơi kiểm tra giữa kỳ. Mỗi bài tương ứng một phòng ban, mỗi phòng ban một tầng.

| Tầng | Phòng ban | Trang |
|---|---|---|
| 15F (cánh Đông) | Đài quan sát · kiểm tra cuối kỳ | 15 Tổng kết cuối kỳ và câu đố (bài 9~14) |
| 14F | Trung tâm bảo mật thông tin·quản trị dữ liệu | 14 Bảo mật và quản lý chất lượng dữ liệu |
| 13F | Bộ phận robo-advisor | 13 Lập kế hoạch dịch vụ fintech dựa trên dữ liệu |
| 12F | Studio trực quan hóa dữ liệu | 12 Trực quan hóa dữ liệu fintech |
| 11F | Phòng dữ liệu thị trường | 11 Mô hình học sâu và phân tích dữ liệu chuỗi thời gian |
| 10F | Phòng mô hình hóa rủi ro tín dụng | 10 Mô hình hồi quy (2) — logistic·cây quyết định·kỹ thuật đặc trưng |
| 9F | Đội định giá bảo hiểm | 09 Mô hình hồi quy (1) |
| 8F (sảnh cầu nối) | Sảnh kiểm tra giữa kỳ | 08 Tổng kết giữa kỳ và câu đố (bài 1~7) |
| 7F | Phòng kiểm định mô hình | 07 Đánh giá mô hình phân tích dữ liệu |
| 6F | Nhóm phân tích rời bỏ khách hàng | 06 Thực hành phân tích dữ liệu — KNN·SVM·chia tập·chuẩn hóa |
| 5F | Trung tâm tiền xử lý dữ liệu | 05 Mô hình phân loại (1) — Colab và tiền xử lý |
| 4F | Phòng hỗ trợ công cụ phân tích | 04 Hiểu khái niệm phân tích dữ liệu |
| 3F | Phòng kế hoạch dữ liệu | 03 Chuẩn bị phân tích dữ liệu — kế hoạch thu thập |
| 2F | Nhóm thu thập dữ liệu | 02 Kỹ thuật thu thập dữ liệu fintech |
| 1F | Phòng Chiến lược Fintech | 01 Hiểu ngành fintech và dữ liệu fintech |
| L | Sảnh · bàn hướng dẫn | Mục lục |

16 ảnh bìa đều là pixel art 16-bit. Phần 3D được vẽ bằng three.js (CDN jsdelivr). Nếu không tải được, vẫn có thể di chuyển bằng bảng chỉ dẫn bên phải. Thiết lập công ty·chi nhánh chỉ là thiết lập minh họa giả định.

## Cấu trúc và đối đầu

| Trang | Dữ liệu thực hành | Đối đầu | Kết quả |
|---|---|---|---|
| [01](01_fintech_industry.vi.html) | Ngân hàng 10.127 khách | Hành vi 1 cột vs nhân khẩu 16 cột (AUC) | Ruồi giấm |
| [02](02_data_collection.vi.html) | Bảo hiểm 1.338 người · phishing 1.353 website | 600 hồ sơ kiểm tra vs 947 lỗi nhãn (độ nhạy) | Ruồi giấm |
| [03](03_collection_plan.vi.html) | Từ điển khoản vay 78 cột · giá cổ phiếu | Thu thập hằng tháng vs hằng ngày (sai số) | AbaBot |
| [04](04_analysis_concepts.vi.html) | Khách ngân hàng | k=15 chọn theo điểm kiểm tra vs k=1 điểm học 99,8% | Ruồi giấm |
| [05](05_preprocessing.vi.html) | Khách ngân hàng | Giữ danh mục Unknown vs xóa hàng | Hòa |
| [06](06_knn_svm.vi.html) | Khách ngân hàng | SVM có chuẩn hóa vs SVM thô (độ nhạy) | Ruồi giấm |
| [07](07_model_evaluation.vi.html) | Bảo hiểm du lịch 63.326 hồ sơ | Logistic vs "tất cả đều không yêu cầu" | Có điều kiện |
| [08](08_midterm_review.vi.html) | — | Kiểm tra giữa kỳ: 35 câu giáo án · 7 bài toán | — |
| [09](09_regression.vi.html) | Trung tâm thương mại 1.000 người · bảo hiểm | Hồi quy tuyến tính vs KNN (MAE ngoại suy) | Ruồi giấm |
| [10](10_logistic_tree.vi.html) | Khách ngân hàng · bảo hiểm · 6.819 công ty vỡ nợ | 3 đặc trưng gốc vs 6 đặc trưng tạo ra (R²) | AbaBot |
| [11](11_deep_learning_timeseries.vi.html) | Giá cổ phiếu 2013~2019 | "Ngày mai = hôm nay" vs AR(10) (MAE) | Ruồi giấm |
| [12](12_visualization.vi.html) | Bảo hiểm · giá cổ phiếu · chỉ số quốc tế | Trung vị vs trung bình (MAE / RMSE) | Có điều kiện |
| [13](13_robo_advisor.vi.html) | Giá cổ phiếu 2013~2019 | Giữ mua vs giao cắt trung bình động (Amazon / Bitcoin) | Có điều kiện |
| [14](14_security_quality.vi.html) | Bảo hiểm · toàn bộ dữ liệu gốc | Khử định danh ít gộp vs gộp mạnh (số người rủi ro) | AbaBot |
| [15](15_final_review.vi.html) | — | Kiểm tra cuối kỳ: 30 câu giáo án · 6 bài toán | — |

Kết quả đối đầu là Ruồi giấm 6 · AbaBot 3 · có điều kiện 3 · hòa 1, được tách ra để không tạo hiểu lầm rằng "chỉ cần nghi ngờ là thắng".

## Cấu trúc trang của từng bài

Tòa tháp 3D → bìa → phần mở đầu → **Dành cho người mới — trang này trong 3 dòng** → thành viên phòng nghiên cứu → vì sao chọn chủ đề này → các bước ①②③ → **Bảng điều khiển một lượt** → đối đầu → tổng kết → lời kết → chỉ mục tri thức → gói bản thể học·thư mục → chân trang.

Mỗi bước gồm: một điều cần mang theo · vì sao dùng phương pháp này · **Trợ lý không giỏi toán sẽ hỏi thay bạn về công thức** (đơn vị toán ở trường → bảng các mảnh công thức → thử một lần bằng số) · Quy đổi sang đời thường | Trong phân tích dữ liệu · hội thoại trong bước · thí nghiệm · cách giải và giới hạn · khi dùng trong công việc · mã Python gấp lại · câu đố kiểm tra (bước ③ có 1 câu **phán đoán của AI**).

Màn hình đều nền trắng, mỗi trang mở được mà không cần tệp ngoài (chỉ phông chữ và 3D dùng CDN).

## Sổ tay thực hành và hướng dẫn cho giảng viên

- **Sổ Colab theo từng bài** `notebooks/` — 13 sổ (01~07, 09~14). Tính lại các số liệu của thí nghiệm và đối đầu trong trang với cùng dữ liệu và cùng seed (42), có lưu cả kết quả chạy. Hộp 3 dòng tóm tắt và hộp mã của mỗi trang đều có liên kết 「Mở trong Colab」.
  Ví dụ: [Mở sổ 01 trong Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Hướng dẫn tiến hành cho giảng viên** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — thứ tự tiến hành theo 100 phút, tóm tắt 3 dòng từng bài, ý cốt lõi từng bước, thiết lập đối đầu, câu ghi bảng, chỗ khác dữ liệu gốc.

## Phần thực hành phân tích dữ liệu thật (nội dung độc lập)

Tách biệt với các bài học, đây là chuỗi **tự chạy mã thực hành fintech-data và đọc kết quả**.

| Phần | Trang | Mã·dữ liệu | Chỉ dẫn hình ảnh |
|---|---|---|---|
| #01 · Nạp 6 bộ mã dữ liệu tài chính công khai | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.vi.html) | [`hands_on/01/`](hands_on/01/) — sao chép Revolution~Revolution6 theo tên mã A~F, bản gốc·sổ đã chạy·dữ liệu | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 được tiến hành bằng cách chia thành hai đội (đội Ruồi giấm: Nhà nghiên cứu Ruồi giấm·Sia·Haru·X2 / đội AbaBot: AbaBot·Moa·X1·X3): báo cáo nhóm, báo cáo cá nhân, đối đầu trực quan hóa, tư vấn; Tiến sĩ làm trọng tài. Mỗi vòng có việc mã làm gì · tóm tắt dữ liệu · kết quả chạy · góc phán đoán của AI · câu đố kiểm tra.

## Phản hồi đã áp dụng

- **Rà soát kỹ năng sư phạm (nguyên tắc trước, sư phạm sau):** 13 câu phán đoán của AI, cách đọc ký hiệu (Σ·e·φ·σ·R² v.v.), bổ sung ví dụ tính tay — `src/pages/_teaching.py`
- **Kiểm toán persona (persona-review):** sửa lỗi ví dụ mã, sửa nhãn bảng điều khiển bị chồng lên nhau, thêm sổ Colab chạy được và hướng dẫn giảng viên, trên điện thoại (rộng ≤700px) hoặc chế độ tiết kiệm dữ liệu chỉ tải tòa tháp 3D khi bấm nút

## Chỗ viết khác dữ liệu gốc (các mục chính)

| Bài | Dữ liệu gốc | Chuỗi này |
|---|---|---|
| 5·6·9·10 | Dữ liệu thực hành cá·rượu vang·cá vược | Dữ liệu ngân hàng·bảo hiểm·tiếp thị của fintech-data theo cùng quy trình |
| 11 | Giá PayPal qua yfinance (thay đổi theo thời điểm chạy) | Giá cổ phiếu 2013~2019 trong kho + thêm so sánh với "ngày mai = hôm nay" |
| 7 | Ví dụ yêu cầu bảo hiểm "chính xác 77% → 97%" | Trên cùng dữ liệu, "không ai yêu cầu" đạt 98,5% nên giải thích bằng độ nhạy·AUC |
| 7 | Tỷ lệ rời bỏ ngân hàng 99:1 | Thực tế 84:16 (8,500 : 1,627) |
| 3·4·5 | Câu trong phần làm bài có đáp án đánh dấu khác lời giải | Đã sửa ở kiểm tra giữa kỳ bài 8 |
| Số bài | Bản thảo bài 8~13 | Bài 9~14 của chuỗi này (kiểm tra giữa kỳ ở bài 8) |

Chi tiết có trong mục "Chỗ viết khác dữ liệu gốc" ở chân trang từng trang. Các bài tài chính (11·13) và thí nghiệm giá cổ phiếu **chỉ mang tính giáo dục và không phải tư vấn đầu tư.**

## Tệp

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Build lại

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Đưa ảnh bìa vào

Đặt các ảnh nhận từ Genspark vào thư mục `incoming/` ở gốc kho với tên `cover_00.png` ~ `cover_15.png`, rồi:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Nguồn

- Ahn Sangsun (2024). Bản thảo bài giảng Cơ sở phân tích dữ liệu fintech bài 1~13 v1.0~1.1 (NCS Phân tích dữ liệu fintech 2001010802_19v2).
- Dữ liệu thực hành: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

Viết bởi Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · Giám đốc M-Robo

Tên, thiết lập và bản quyền hình vẽ của nhân vật (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Sia · Moa · X1~X3) thuộc về Ahn Sangsun (cá nhân), không được dùng khi chưa có sự đồng ý. Hình: bộ nhân vật (fruitfly-lab-expressions @ 86d04ac, bộ nhân vật ahnboat_lab_explainer).

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Fundamentals of Fintech Data Analysis — Lab Explainer

![Table of contents screen for Fundamentals of Fintech Data Analysis](assets/og_series.jpg)

> Where does fintech company data come from, how is it refined, what does it predict, and how is it protected?

This series rebuilds the lecture manuscript 「Fundamentals of Fintech Data Analysis」 sessions 1–13 as **research-lab explainer pages for non-specialist readers**. Midterm (session 8) and final (session 15) review summaries and quizzes are inserted, for **15 sessions in total**. The Doctor, the Assistant (Haru), the Fruit Fly Researcher, and AbaBot host. In the Showdowns, Intern Sia and Moa serve as judges, and family members X1, X2, and X3, not yet revealed, sit in the audience.

All experiments, showdowns, and dashboards were computed by copying **real public financial data from [fintech-data](https://github.com/fintech-data)** into this repository's `data/` folder.

- **View now:** https://adminmrobo.github.io/fintech_data_analysis/index.en.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick one from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visiting a Korean page, if your browser language is supported, you're moved to that language edition. If you come in via a translated URL, it opens as is.
- Append `?lang=en` (and so on) to the URL to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Opening screen — 3D view of the FinData Group Yeouido headquarters tower

The Yeouido headquarters of the fictional fintech company **FinData Group** is a twin tower. The west wing holds floors 1–7 (Part 1), the high floors of the east wing hold floors 9–14 (Part 2) and a 15th-floor observation deck, and the **8th-floor skybridge lounge** connecting the two wings hosts the midterm check. Each session is one department, and each department is one floor.

| Floor | Department | Page |
|---|---|---|
| 15F (east wing) | Observation deck · final check | 15 Final summary and quiz (Sessions 9–14) |
| 14F | Information Security and Data Governance Center | 14 Data security and quality management |
| 13F | Robo-advisor business unit | 13 Designing data-driven fintech services |
| 12F | Data Visualization Studio | 12 Fintech data visualization |
| 11F | Market Data Lab | 11 Deep learning models and time series data analysis |
| 10F | Credit Risk Modeling Lab | 10 Regression (2) — logistic, decision trees, feature engineering |
| 9F | Insurance Pricing Team | 09 Regression (1) |
| 8F (Skybridge) | Midterm Check Lounge | 08 Midterm summary and quiz (Sessions 1–7) |
| 7F | Model Validation Lab | 07 Evaluating data analysis models |
| 6F | Customer Churn Analysis Team | 06 Data analysis practice — KNN, SVM, splitting, standardization |
| 5F | Data Preparation Center | 05 Classification (1) — Colab and preprocessing |
| 4F | Analysis Tools Support Desk | 04 Understanding data analysis concepts |
| 3F | Data Planning Office | 03 Preparing for data analysis — collection planning |
| 2F | Data Collection Team | 02 Fintech data collection techniques |
| 1F | Fintech Strategy Planning Office | 01 Understanding the fintech industry and fintech data |
| L | Lobby · information desk | Contents |

All 16 cover images are 16-bit pixel art. The 3D view is drawn with three.js (jsDelivr CDN). If it fails to load, you can still navigate with the signboard on the right. Company and branch settings are fictional, for illustration only.

## Structure and showdowns

| Page | Practice data | Showdowns | Results |
|---|---|---|---|
| [01](01_fintech_industry.en.html) | 10,127 bank customers | Behavior, 1 column vs demographics, 16 columns (AUC) | Fruit Fly |
| [02](02_data_collection.en.html) | 1,338 insurance · 1,353 phishing sites | Checked 600 cases vs 947 label errors (recall) | Fruit Fly |
| [03](03_collection_plan.en.html) | Loan data dictionary, 78 columns · stock prices | Monthly collection vs daily collection (error) | AbaBot |
| [04](04_analysis_concepts.en.html) | Bank customers | k=15 chosen by test score vs k=1 with 99.8% training score | Fruit Fly |
| [05](05_preprocessing.en.html) | Bank customers | Keep the Unknown category vs delete rows | Draw |
| [06](06_knn_svm.en.html) | Bank customers | Standardized SVM vs raw SVM (recall) | Fruit Fly |
| [07](07_model_evaluation.en.html) | 63,326 travel insurance records | Logistic regression vs "no claims for everyone" | Conditional |
| [08](08_midterm_review.en.html) | — | Midterm check: 35 textbook questions · 7 calculation problems | — |
| [09](09_regression.en.html) | 1,000 shopping mall customers · insurance | Linear vs KNN regression (extrapolation MAE) | Fruit Fly |
| [10](10_logistic_tree.en.html) | Bank customers · insurance · 6,819 bankrupt firms | 3 base features vs 6 engineered features (R²) | AbaBot |
| [11](11_deep_learning_timeseries.en.html) | Stock prices 2013–2019 | "Tomorrow = today" vs AR(10) (MAE) | Fruit Fly |
| [12](12_visualization.en.html) | Insurance · stock prices · international indicators | Median vs mean (MAE / RMSE) | Conditional |
| [13](13_robo_advisor.en.html) | Stock prices 2013–2019 | Buy and hold vs moving-average crossover (Amazon / Bitcoin) | Conditional |
| [14](14_security_quality.en.html) | Insurance · full raw data | Lightly grouped de-identification vs heavily grouped (number at risk) | AbaBot |
| [15](15_final_review.en.html) | — | Final check: 30 textbook questions · 6 calculation problems | — |

Showdown results: Fruit Fly 6 · AbaBot 3 · Conditional 3 · Draw 1. Split out so no one comes away thinking "just doubting always wins."

## Structure of each session page

3D headquarters tower → cover → hero → **For first-time readers — this page in 3 lines** → lab members → why this topic → steps ①②③ → **Dashboard at a glance** → showdown → summary → outro → knowledge index → ontology and bibliography package → footer.

In each step: one takeaway · why we use this method · **when the Assistant, who struggles with math notation, asks for you** (school math unit → table of formula pieces → try it with numbers) · in everyday terms | in data analysis · step dialogue · experiment · worked solution and limitations · using it at work · collapsed Python code · checkup quiz (step ③ includes one **AI judgment** question).

All screens have white backgrounds, and each page opens without external files (only fonts and 3D are loaded from a CDN).

## Practice notebooks and instructor guide

- **Per-session Colab notebooks** `notebooks/` — 13 total (01–07, 09–14). They recompute the experiment and showdown numbers on each page with the same data and the same seed (42), and the saved outputs are included. Each page's three-line summary box and code box has an "Open in Colab" link.
  Example: [Open notebook 01 in Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Instructor teaching guide** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — the run order for a 100-minute class, the 3-line summary of each session, the key points for each step, showdown setup, board lines, and where we differ from the raw data.

## Hands-on data analysis (standalone content)

Separate from the lecture sessions, this series lets you **run the fintech-data practice code yourself and read the results**.

| Part | Page | Code and data | Image prompt |
|---|---|---|---|
| #01 · Loading six public financial data code sets | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.en.html) | [`hands_on/01/`](hands_on/01/) — copies Revolution through Revolution6 under code names A–F; original, executed notebooks, data | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 is run by lab members split into two teams (Fruit Fly team: Fruit Fly Researcher, Sia, Haru, X2 / AbaBot team: AbaBot, Moa, X1, X3) through team presentations, individual presentations, visualization showdowns, and consultations, with the Doctor as referee. Each round has what the code does · data summary · run results · an AI judgment corner · a checkup quiz.

## Review feedback

- **Teaching-method skill review (principle-first teaching):** 13 AI judgment questions, how to read notation (Σ, e, φ, σ, R², etc.), added hand-calculation examples — `src/pages/_teaching.py`
- **Persona audit (persona-review):** fixed code example errors, fixed dashboard label overlaps, added runnable Colab notebooks and an instructor guide, and changed mobile (width 700px or less) and data-saver mode so the 3D tower loads only when the button is pressed

## Where we wrote differently from the raw data (main items)

| Session | Raw data | This series |
|---|---|---|
| 5·6·9·10 | Fish, wine, and sea bass practice data | The same process on fintech-data bank customer, insurance, and marketing data |
| 11 | yfinance PayPal stock prices (vary by run time) | Added Korean stock prices 2013–2019 from the repository + "tomorrow = today" baseline comparison |
| 7 | Insurance claim case "accuracy 77% → 97%" | On the same data, "no claims for everyone" scores 98.5%, so it is explained using recall and AUC |
| 7 | Bank churn ratio 99:1 | Actual 84:16 (8,500 : 1,627) |
| 3·4·5 | A question whose answer key differed from the explanation | Fixed in the Session 8 midterm check |
| Session number | Manuscript Sessions 8–13 | Sessions 9–14 of this series (midterm check inserted at Session 8) |

Details are in the "Where this differs from the source data" section of each page's footer. The finance sessions (11 and 13) and stock experiments are **for educational purposes only and are not investment advice.**

## Files

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Rebuild

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Adding cover images

Save the images from Genspark in the `incoming/` folder at the repository root with the names `cover_00.png` through `cover_15.png`, then:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Sources

- Ahn Sangsun (2024). Fundamentals of Fintech Data Analysis, lecture manuscripts for Sessions 1–13, v1.0–1.1 (NCS Fintech Data Analysis 2001010802_19v2).
- Practice data: fintech-data, Revolution through Revolution6, https://github.com/fintech-data

---

Written by Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · CEO, M-Robo Inc.

The names, settings, and artwork of the characters (the Doctor · the Assistant (Haru) · the Fruit Fly Researcher · AbaBot · Sia · Moa · X1–X3) are copyright Ahn Sangsun (individual) and may not be used without permission. Images: character pack (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer character pack).

---

<a id="en"></a>

# Fundamentals of Fintech Data Analysis — Lab Explainer

![Table of contents screen for Fundamentals of Fintech Data Analysis](assets/og_series.jpg)

> Where does fintech company data come from, how is it refined, what does it predict, and how is it protected?

This series rebuilds the lecture manuscript 「Fundamentals of Fintech Data Analysis」 sessions 1–13 as **research-lab explainer pages for non-specialist readers**. Midterm (session 8) and final (session 15) review summaries and quizzes are inserted, for **15 sessions in total**. The Doctor, the Assistant (Haru), the Fruit Fly Researcher, and AbaBot host. In the Showdowns, Intern Sia and Moa serve as judges, and family members X1, X2, and X3, not yet revealed, sit in the audience.

All experiments, showdowns, and dashboards were computed by copying **real public financial data from [fintech-data](https://github.com/fintech-data)** into this repository's `data/` folder.

- **View now:** https://adminmrobo.github.io/fintech_data_analysis/index.en.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick one from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visiting a Korean page, if your browser language is supported, you're moved to that language edition. If you come in via a translated URL, it opens as is.
- Append `?lang=en` (and so on) to the URL to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Opening screen — 3D view of the FinData Group Yeouido headquarters tower

The Yeouido headquarters of the fictional fintech company **FinData Group** is a twin tower. The west wing holds floors 1–7 (Part 1), the high floors of the east wing hold floors 9–14 (Part 2) and a 15th-floor observation deck, and the **8th-floor skybridge lounge** connecting the two wings hosts the midterm check. Each session is one department, and each department is one floor.

| Floor | Department | Page |
|---|---|---|
| 15F (east wing) | Observation deck · final check | 15 Final summary and quiz (Sessions 9–14) |
| 14F | Information Security and Data Governance Center | 14 Data security and quality management |
| 13F | Robo-advisor business unit | 13 Designing data-driven fintech services |
| 12F | Data Visualization Studio | 12 Fintech data visualization |
| 11F | Market Data Lab | 11 Deep learning models and time series data analysis |
| 10F | Credit Risk Modeling Lab | 10 Regression (2) — logistic, decision trees, feature engineering |
| 9F | Insurance Pricing Team | 09 Regression (1) |
| 8F (Skybridge) | Midterm Check Lounge | 08 Midterm summary and quiz (Sessions 1–7) |
| 7F | Model Validation Lab | 07 Evaluating data analysis models |
| 6F | Customer Churn Analysis Team | 06 Data analysis practice — KNN, SVM, splitting, standardization |
| 5F | Data Preparation Center | 05 Classification (1) — Colab and preprocessing |
| 4F | Analysis Tools Support Desk | 04 Understanding data analysis concepts |
| 3F | Data Planning Office | 03 Preparing for data analysis — collection planning |
| 2F | Data Collection Team | 02 Fintech data collection techniques |
| 1F | Fintech Strategy Planning Office | 01 Understanding the fintech industry and fintech data |
| L | Lobby · information desk | Contents |

All 16 cover images are 16-bit pixel art. The 3D view is drawn with three.js (jsDelivr CDN). If it fails to load, you can still navigate with the signboard on the right. Company and branch settings are fictional, for illustration only.

## Structure and showdowns

| Page | Practice data | Showdowns | Results |
|---|---|---|---|
| [01](01_fintech_industry.en.html) | 10,127 bank customers | Behavior, 1 column vs demographics, 16 columns (AUC) | Fruit Fly |
| [02](02_data_collection.en.html) | 1,338 insurance · 1,353 phishing sites | Checked 600 cases vs 947 label errors (recall) | Fruit Fly |
| [03](03_collection_plan.en.html) | Loan data dictionary, 78 columns · stock prices | Monthly collection vs daily collection (error) | AbaBot |
| [04](04_analysis_concepts.en.html) | Bank customers | k=15 chosen by test score vs k=1 with 99.8% training score | Fruit Fly |
| [05](05_preprocessing.en.html) | Bank customers | Keep the Unknown category vs delete rows | Draw |
| [06](06_knn_svm.en.html) | Bank customers | Standardized SVM vs raw SVM (recall) | Fruit Fly |
| [07](07_model_evaluation.en.html) | 63,326 travel insurance records | Logistic regression vs "no claims for everyone" | Conditional |
| [08](08_midterm_review.en.html) | — | Midterm check: 35 textbook questions · 7 calculation problems | — |
| [09](09_regression.en.html) | 1,000 shopping mall customers · insurance | Linear vs KNN regression (extrapolation MAE) | Fruit Fly |
| [10](10_logistic_tree.en.html) | Bank customers · insurance · 6,819 bankrupt firms | 3 base features vs 6 engineered features (R²) | AbaBot |
| [11](11_deep_learning_timeseries.en.html) | Stock prices 2013–2019 | "Tomorrow = today" vs AR(10) (MAE) | Fruit Fly |
| [12](12_visualization.en.html) | Insurance · stock prices · international indicators | Median vs mean (MAE / RMSE) | Conditional |
| [13](13_robo_advisor.en.html) | Stock prices 2013–2019 | Buy and hold vs moving-average crossover (Amazon / Bitcoin) | Conditional |
| [14](14_security_quality.en.html) | Insurance · full raw data | Lightly grouped de-identification vs heavily grouped (number at risk) | AbaBot |
| [15](15_final_review.en.html) | — | Final check: 30 textbook questions · 6 calculation problems | — |

Showdown results: Fruit Fly 6 · AbaBot 3 · Conditional 3 · Draw 1. Split out so no one comes away thinking "just doubting always wins."

## Structure of each session page

3D headquarters tower → cover → hero → **For first-time readers — this page in 3 lines** → lab members → why this topic → steps ①②③ → **Dashboard at a glance** → showdown → summary → outro → knowledge index → ontology and bibliography package → footer.

In each step: one takeaway · why we use this method · **when the Assistant, who struggles with math notation, asks for you** (school math unit → table of formula pieces → try it with numbers) · in everyday terms | in data analysis · step dialogue · experiment · worked solution and limitations · using it at work · collapsed Python code · checkup quiz (step ③ includes one **AI judgment** question).

All screens have white backgrounds, and each page opens without external files (only fonts and 3D are loaded from a CDN).

## Practice notebooks and instructor guide

- **Per-session Colab notebooks** `notebooks/` — 13 total (01–07, 09–14). They recompute the experiment and showdown numbers on each page with the same data and the same seed (42), and the saved outputs are included. Each page's three-line summary box and code box has an "Open in Colab" link.
  Example: [Open notebook 01 in Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Instructor teaching guide** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — the run order for a 100-minute class, the 3-line summary of each session, the key points for each step, showdown setup, board lines, and where we differ from the raw data.

## Hands-on data analysis (standalone content)

Separate from the lecture sessions, this series lets you **run the fintech-data practice code yourself and read the results**.

| Part | Page | Code and data | Image prompt |
|---|---|---|---|
| #01 · Loading six public financial data code sets | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.en.html) | [`hands_on/01/`](hands_on/01/) — copies Revolution through Revolution6 under code names A–F; original, executed notebooks, data | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 is run by lab members split into two teams (Fruit Fly team: Fruit Fly Researcher, Sia, Haru, X2 / AbaBot team: AbaBot, Moa, X1, X3) through team presentations, individual presentations, visualization showdowns, and consultations, with the Doctor as referee. Each round has what the code does · data summary · run results · an AI judgment corner · a checkup quiz.

## Review feedback

- **Teaching-method skill review (principle-first teaching):** 13 AI judgment questions, how to read notation (Σ, e, φ, σ, R², etc.), added hand-calculation examples — `src/pages/_teaching.py`
- **Persona audit (persona-review):** fixed code example errors, fixed dashboard label overlaps, added runnable Colab notebooks and an instructor guide, and changed mobile (width 700px or less) and data-saver mode so the 3D tower loads only when the button is pressed

## Where we wrote differently from the raw data (main items)

| Session | Raw data | This series |
|---|---|---|
| 5·6·9·10 | Fish, wine, and sea bass practice data | The same process on fintech-data bank customer, insurance, and marketing data |
| 11 | yfinance PayPal stock prices (vary by run time) | Added Korean stock prices 2013–2019 from the repository + "tomorrow = today" baseline comparison |
| 7 | Insurance claim case "accuracy 77% → 97%" | On the same data, "no claims for everyone" scores 98.5%, so it is explained using recall and AUC |
| 7 | Bank churn ratio 99:1 | Actual 84:16 (8,500 : 1,627) |
| 3·4·5 | A question whose answer key differed from the explanation | Fixed in the Session 8 midterm check |
| Session number | Manuscript Sessions 8–13 | Sessions 9–14 of this series (midterm check inserted at Session 8) |

Details are in the "Where this differs from the source data" section of each page's footer. The finance sessions (11 and 13) and stock experiments are **for educational purposes only and are not investment advice.**

## Files

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Rebuild

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Adding cover images

Save the images from Genspark in the `incoming/` folder at the repository root with the names `cover_00.png` through `cover_15.png`, then:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Sources

- Ahn Sangsun (2024). Fundamentals of Fintech Data Analysis, lecture manuscripts for Sessions 1–13, v1.0–1.1 (NCS Fintech Data Analysis 2001010802_19v2).
- Practice data: fintech-data, Revolution through Revolution6, https://github.com/fintech-data

---

Written by Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · CEO, M-Robo Inc.

The names, settings, and artwork of the characters (the Doctor · the Assistant (Haru) · the Fruit Fly Researcher · AbaBot · Sia · Moa · X1–X3) are copyright Ahn Sangsun (individual) and may not be used without permission. Images: character pack (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer character pack).

---

<a id="zh"></a>

# 金融科技数据分析基础 — 研究室解读

![金融科技数据分析基础目录画面](assets/og_series.jpg)

> 金融科技公司的数据从哪里来，如何被整理，预测什么，又如何被保护？

本系列是将讲义「金融科技数据分析基础」第1~13课重新制作为**面向非专业读者的实验室解说页面**。在第8课(期中)和第15课(期末)插入总结与测验，**共15课**。博士 · 助手(Haru) · 果蝇研究员 · 算盘宝负责讲解，对决中实习生西娅·茉雅担任裁判，尚未公开的成员 X1·X2·X3 坐在观众席。

所有实验·对决·仪表板，都是将 **[fintech-data](https://github.com/fintech-data)的真实公开金融数据**复制到本仓库 `data/` 后计算的。

- **直接访问:** https://adminmrobo.github.io/fintech_data_analysis/index.zh.html

## 语言

本系列提供韩语原版及6种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为支持的语言，则会切换到该语言版本。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接访问 |
|---|---|---|
| 한국어 | `index.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 首页 — FinData 集团汝矣岛总部大楼 (3D)

虚构的金融科技企业 **FinData 集团(FinData Group)** 汝矣岛总部是**双子塔**。西楼有1~7层(第一部分)，东楼上层有9~14层(第二部分)和15层瞭望台，连接两栋楼的**第8层天桥休息室**进行期中检查。一门课对应一个部门，一个部门对应一层楼。

| 楼层 | 部门 | 页面 |
|---|---|---|
| 15F (东楼) | 瞭望台 · 期末检查 | 15 期末总结与测验 (第9~14课) |
| 14F | 信息保护·数据治理中心 | 14 数据安全与质量管理 |
| 13F | 智能投顾事业部 | 13 数据驱动的金融科技服务策划 |
| 12F | 数据可视化工作室 | 12 金融科技数据可视化 |
| 11F | 市场数据实验室 | 11 深度学习模型与时间序列数据分析 |
| 10F | 信用风险建模室 | 10 回归模型(2) — 逻辑回归·决策树·特征工程 |
| 9F | 保险定价团队 | 09 回归模型(1) |
| 8F (天桥) | 期中检查休息室 | 08 期中总结与测验 (第1~7课) |
| 7F | 模型验证室 | 07 数据分析模型的评估 |
| 6F | 客户流失分析团队 | 06 数据分析实践 — KNN·SVM·划分·标准化 |
| 5F | 数据预处理中心 | 05 分类模型(1) — Colab与预处理 |
| 4F | 分析工具支持室 | 04 数据分析概念的理解 |
| 3F | 数据策划室 | 03 数据分析的准备 — 收集计划 |
| 2F | 数据收集团队 | 02 金融科技数据收集技术 |
| 1F | 金融科技战略策划室 | 01 金融科技行业的理解与金融科技数据 |
| L | 大厅 · 服务台 | 目录 |

封面 16 张均为 16 位像素画。3D 使用 three.js(jsdelivr CDN)绘制。若无法加载，仅通过右侧指示牌也可以移动。公司·分公司设置为说明用虚构设定。

## 构成与对决

| 页面 | 实践数据 | 对决 | 结果 |
|---|---|---|---|
| [01](01_fintech_industry.zh.html) | 银行客户 10,127人 | 行为1列 vs 人口统计16列 (AUC) | 果蝇 |
| [02](02_data_collection.zh.html) | 保险1,338人 · 钓鱼1,353个 | 检查的600条 vs 标签错误947条 (召回率) | 果蝇 |
| [03](03_collection_plan.zh.html) | 贷款数据字典78列 · 股价 | 每月1次收集 vs 每天收集 (误差) | 算盘宝 |
| [04](04_analysis_concepts.zh.html) | 银行客户 | 按测试分数选出的 k=15 vs 训练分数99.8%的 k=1 | 果蝇 |
| [05](05_preprocessing.zh.html) | 银行客户 | 保留Unknown类别 vs 删除行 | 平局 |
| [06](06_knn_svm.zh.html) | 银行客户 | 标准化SVM vs 原样SVM (召回率) | 果蝇 |
| [07](07_model_evaluation.zh.html) | 旅行保险 63,326条 | 逻辑回归 vs “全部无理赔” | 有条件 |
| [08](08_midterm_review.zh.html) | — | 期中检查：教材35题 · 计算7题 | — |
| [09](09_regression.zh.html) | 购物网站1,000人 · 保险 | 线性 vs KNN回归 (外推MAE) | 果蝇 |
| [10](10_logistic_tree.zh.html) | 银行客户 · 保险 · 破产6,819家公司 | 基础特征3个 vs 构造特征6个 (R²) | 算盘宝 |
| [11](11_deep_learning_timeseries.zh.html) | 股价 2013~2019 | “明天 = 今天” vs AR(10) (MAE) | 果蝇 |
| [12](12_visualization.zh.html) | 保险 · 股价 · 国际指标 | 中位数 vs 平均值 (MAE / RMSE) | 有条件 |
| [13](13_robo_advisor.zh.html) | 股价 2013~2019 | 买入持有 vs 均线交叉 (亚马逊 / 比特币) | 有条件 |
| [14](14_security_quality.zh.html) | 保险 · 原始数据全部 | 细分去标识 vs 粗分去标识 (风险人数) | 算盘宝 |
| [15](15_final_review.zh.html) | — | 期末检查：教材30题 · 计算6题 | — |

对决结果为果蝇6 · 算盘宝3 · 有条件3 · 平局1，为避免“只要怀疑就赢”的误解而进行了区分。

## 各课次页面的结构

3D总部大楼 → 封面 → 英雄区 → **致初次来访者 — 本页用3行说明** → 实验室成员 → 为什么是这个主题 → 步骤①②③ → **一览仪表板** → 对决 → 总结 → 结语 → 知识索引 → 本体·文献包 → 页脚。

每个步骤包括：本步骤要带走的一件事 · 为什么用这种方法 · **助手(Haru)替不擅长数学公式的读者提问**(学校数学单元 → 公式片段表 → 用数字算一遍) · 用日常来比喻 | 在数据分析中 · 步骤对话 · 实验 · 解法与局限 · 工作中如何使用 · 折叠的Python代码 · 随堂测验(步骤③包含 **AI判断** 题1道)。

所有页面背景均为白色，各页面无需外部文件即可打开(仅字体·3D 使用 CDN)。

## 实践笔记本与讲师指南

- **各课次 Colab 笔记本** `notebooks/` — 共13个(01~07, 09~14)。用相同数据和相同种子(42)重新计算页面中的实验·对决数字，并保存了运行结果。各页面的3行摘要框与代码框中都有「在 Colab 中打开」链接。
  例：[在 Colab 中打开 01 笔记本](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **讲师授课指南** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 以100分钟为基准的授课流程、各课3行摘要·各步骤核心·对决设置·板书语句·与原始数据不同之处。

## 实际动手的数据分析篇 (独立内容)

与讲座课次分开，是**亲自运行 fintech-data 实践代码并阅读结果**的系列。

| 篇 | 页面 | 代码·数据 | 图像说明 |
|---|---|---|---|
| #01 · 导入6个公开金融数据代码 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.zh.html) | [`hands_on/01/`](hands_on/01/) — 以代码 A~F 名称复制 Revolution~Revolution6，原始·运行版笔记本·数据 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 中，实验室成员分为两个小组(果蝇小组：果蝇研究员·西娅·Haru·X2 / 算盘宝小组：算盘宝·茉雅·X1·X3)，以小组发表·个人发表·可视化对决·咨询的方式进行，博士担任裁判。每一轮都有代码做了什么 · 数据摘要 · 运行结果 · AI判断区 · 随堂测验。

## 审阅反映

- **教学法技能(先原理的教学法)审阅：** AI判断题13道、符号阅读方法(Σ·e·φ·σ·R² 等)、补充手算示例 — `src/pages/_teaching.py`
- **角色审计(persona-review)：** 修正代码示例错误、修正仪表板标签重叠、新增可运行的 Colab 笔记本·讲师指南、在手机(宽度700px以下)·省流模式下改为仅在点击按钮时加载3D大楼

## 与原始数据不同之处 (主要项目)

| 课次 | 原始数据 | 本系列 |
|---|---|---|
| 5·6·9·10 | 鱼·葡萄酒·鲈鱼实践数据 | 用 fintech-data 银行客户·保险·营销数据走同一过程 |
| 11 | yfinance PayPal 股价(每次运行结果不同) | 仓库内股价 2013~2019 + 新增“明天 = 今天”基准比较 |
| 7 | 保险理赔案例 “准确率 77% → 97%” | 同一数据中“全部无理赔”即为98.5%，因此用召回率·AUC说明 |
| 7 | 银行流失比例 99:1 | 实际为 84:16 (8,500 : 1,627) |
| 3·4·5 | 练习题答案标示与解说不一致的题目 | 在第8课期中检查中已更正 |
| 课次编号 | 讲义第8~13课 | 本系列第9~14课 (第8课插入期中检查) |

详细内容请见各页页脚的“与原始数据不同之处”。金融相关课次(11·13)和股价实验**仅用于教学，不构成投资建议。**

## 文件

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 重新构建

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 放入封面图画

将从 Genspark 获得的图画保存到仓库根目录的 `incoming/` 文件夹，命名为 `cover_00.png` ~ `cover_15.png`，然后：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出处

- 安尚善 (2024). 金融科技数据分析基础 第1~13课讲义 v1.0~1.1 (NCS 金融科技数据分析 2001010802_19v2).
- 实践数据: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

作者 · 安尚善 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo 公司 CEO

角色(博士 · 助手(Haru) · 果蝇研究员 · 算盘宝 · 西娅 · 茉雅 · X1~X3)的名称·设定·图画著作权归安尚善(个人)所有，未经许可不得使用。图画：角色包 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 角色包)。

---

<a id="ja"></a>

# フィンテックデータ分析基礎 — 研究室解説

![フィンテックデータ分析の基礎 目次の画面](assets/og_series.jpg)

> フィンテック企業のデータはどこから来て、どう磨かれ、何を当て、どう守られるのか？

講義原稿『フィンテックデータ分析の基礎』1〜13回目を、**非専門の読者向けの研究室解説ページ**として作り直したシリーズです。8回目（中間）と15回目（期末）に要約とクイズを挟み、**全15回**です。博士・助手（ハル）・ショウジョウバエ研究員・算盤ボットが進行し、対決ではインターンのシアとモアが審判を、まだ公開されていない仲間X1・X2・X3が観客席を担当します。

すべての実験・対決・ダッシュボードは、**[fintech-data](https://github.com/fintech-data)の実際の公開金融データ**を、このリポジトリの`data/`にコピーして計算しています。

- **すぐ見る：** https://adminmrobo.github.io/fintech_data_analysis/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語ですぐ開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 最初の画面 — ピンデータグループ 汝矣島本社タワー（3D）

架空のフィンテック企業**ピンデータグループ（FinData Group）**の汝矣島本社は**双子のタワー**です。西館に1〜7階（第1部）、東館の高層部に9〜14階（第2部）と15階の展望台があり、二つの棟を結ぶ**8階のスカイブリッジラウンジ**で中間点検を行います。一つの回が一つの部署、一つの部署が一つのフロアです。

| 階 | 部署 | ページ |
|---|---|---|
| 15F（東館） | 展望台・期末点検 | 15 期末のまとめとクイズ（9〜14回目） |
| 14F | 情報保護・データガバナンスセンター | 14 データセキュリティと品質管理 |
| 13F | ロボアドバイザー事業部 | 13 データ基盤のフィンテックサービス企画 |
| 12F | データ可視化スタジオ | 12 フィンテックデータの可視化 |
| 11F | マーケットデータラボ | 11 深層学習モデルと時系列データ分析 |
| 10F | 信用リスクモデリング室 | 10 回帰モデル(2) — ロジスティック・決定木・特徴量エンジニアリング |
| 9F | 保険価格算定チーム | 09 回帰モデル(1) |
| 8F（スカイブリッジ） | 中間点検ラウンジ | 08 中間のまとめとクイズ（1〜7回目） |
| 7F | モデル検証室 | 07 データ分析モデルの評価 |
| 6F | 顧客離脱分析チーム | 06 データ分析実習 — KNN・SVM・分割・標準化 |
| 5F | データ前処理センター | 05 分類モデル(1) — Colabと前処理 |
| 4F | 分析ツール支援室 | 04 データ分析の概念の理解 |
| 3F | データ企画室 | 03 データ分析の準備 — 収集計画 |
| 2F | データ収集チーム | 02 フィンテックデータの収集技術 |
| 1F | フィンテック戦略企画室 | 01 フィンテック産業の理解とフィンテックデータ |
| L | ロビー・案内デスク | 目次 |

表紙の16枚はすべて16ビットのドット絵です。3Dはthree.js（jsdelivr CDN）で描画します。読み込めない場合は、右側の案内板だけで移動できます。会社・支社の設定は説明用の架空の設定です。

## 構成と対決

| ページ | 実習データ | 対決 | 結果 |
|---|---|---|---|
| [01](01_fintech_industry.ja.html) | 銀行の顧客10,127人 | 行動1列 vs 人口統計16列（AUC） | ショウジョウバエ |
| [02](02_data_collection.ja.html) | 保険1,338人 · フィッシング1,353件 | 点検した600件 vs ラベル誤り947件（再現率） | ショウジョウバエ |
| [03](03_collection_plan.ja.html) | ローンデータ辞書78列 · 株価 | 月1回の収集 vs 毎日の収集（誤差） | アバボット |
| [04](04_analysis_concepts.ja.html) | 銀行の顧客 | テストの点数で選んだk=15 vs 学習の点数99.8%のk=1 | ショウジョウバエ |
| [05](05_preprocessing.ja.html) | 銀行の顧客 | Unknownのカテゴリを残す vs 行を削除 | 引き分け |
| [06](06_knn_svm.ja.html) | 銀行の顧客 | 標準化したSVM vs そのままのSVM（再現率） | ショウジョウバエ |
| [07](07_model_evaluation.ja.html) | 旅行者保険63,326件 | ロジスティック vs「全員請求なし」 | 条件付き |
| [08](08_midterm_review.ja.html) | — | 中間点検：教材35問 · 計算7問 | — |
| [09](09_regression.ja.html) | ショッピングモール1,000人 · 保険 | 線形 vs KNN回帰（外挿MAE） | ショウジョウバエ |
| [10](10_logistic_tree.ja.html) | 銀行の顧客 · 保険 · 倒産6,819社 | 基本特徴量3個 vs 作った特徴量6個（R²） | アバボット |
| [11](11_deep_learning_timeseries.ja.html) | 株価 2013〜2019 | 「明日 = 今日」 vs AR(10)（MAE） | ショウジョウバエ |
| [12](12_visualization.ja.html) | 保険 · 株価 · 国際指標 | 中央値 vs 平均（MAE / RMSE） | 条件付き |
| [13](13_robo_advisor.ja.html) | 株価 2013〜2019 | 買って保有 vs 移動平均のクロス（Amazon / ビットコイン） | 条件付き |
| [14](14_security_quality.ja.html) | 保険 · 元データ全体 | まとめが少ない非識別化 vs 大きくまとめた非識別化（危険人数） | アバボット |
| [15](15_final_review.ja.html) | — | 期末点検：教材30問 · 計算6問 | — |

対決の結果は ショウジョウバエ6 · 算盤ボット3 · 条件付き3 · 引き分け1 で、「疑うだけなら勝つ」という誤解が生まれないよう分けました。

## 各回ページの構成

3D本社タワー → 表紙 → ヒーロー → **初めての方へ — このページを3行で** → 研究室のメンバー → なぜこのテーマか → 段階 ①②③ → **一目で見るダッシュボード** → 対決 → まとめ → アウトロ → 知識索引 → オントロジー・書誌パッケージ → フッター。

段階ごとに：この段階で持ち帰る一つのこと · なぜこの方法を使うのか · **数式が苦手な助手が代わりに質問します**（学校の数学の単元 → 式の部品の表 → 数字で一度やってみる） · 日常でいえば | データ分析では · 段階の会話 · 実験 · 解き方と限界 · 業務で使うとき · 折りたたんだPythonコード · 確認クイズ（段階③には**AIの判断**問題1問）。

画面はすべて白背景で、各ページは外部ファイルなしで開きます（フォントと3Dだけ CDN）。

## 実習ノートブックと講師用ガイド

- **回ごとのColabノートブック** `notebooks/` — 13個（01〜07、09〜14）。ページの実験・対決の数字を同じデータ・同じシード（42）で計算し直せ、実行結果まで保存されています。各ページの3行要約ボックスとコードボックスに「Colabで開く」リンクがあります。
  例：[01 ノートブックをColabで開く](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **講師用の進行ガイド** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100分基準の進行順、回ごとの3行要約・段階ごとの要点・対決の設定・板書の文・元データと違う箇所。

## 実際にやってみるデータ分析編（独立コンテンツ）

講義の回とは別に、fintech-data の実習コードを**自分で動かし、結果を読む**シリーズです。

| 編 | ページ | コード・データ | 画像の指示文 |
|---|---|---|---|
| #01 · 公開金融データのコード6個を読み込む | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ja.html) | [`hands_on/01/`](hands_on/01/) — Revolution〜Revolution6をコードA〜Fの名前でコピー、原本・実行版ノートブック・データ | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01は、研究室のメンバーが二つのチーム（ショウジョウバエチーム：ショウジョウバエ研究員・シア・ハル・X2 ／ 算盤ボットチーム：算盤ボット・モア・X1・X3）に分かれ、グループ発表・個人発表・可視化対決・相談で進め、博士が審判を務めます。ラウンドごとに、コードがすること・データの要約・実行結果・AI判断コーナー・確認クイズがあります。

## レビュー反映

- **教育法スキル（原理先行の教育法）レビュー：** AI判断問題13問、記号の読み方（Σ・e・φ・σ・R²など）、手計算の例の補強 — `src/pages/_teaching.py`
- **ペルソナ監査（persona-review）：** コード例の誤りを修正、ダッシュボードのラベルの重なりを修正、実行可能なColabノートブック・講師用ガイドを追加、スマートフォン（幅700px以下）・データ節約モードでは3Dタワーをボタンを押したときだけ読み込むよう変更

## 元データと違えて書いた箇所（主な項目）

| 回 | 元データ | このシリーズ |
|---|---|---|
| 5·6·9·10 | 魚・ワイン・スズキの実習データ | fintech-dataの銀行顧客・保険・マーケティングデータで同じ過程 |
| 11 | yfinanceのPayPal株価（実行時点ごとに変わる） | リポジトリ内の株価 2013〜2019 + 「明日 = 今日」を基準比較に追加 |
| 7 | 保険請求の事例「正解率 77% → 97%」 | 同じデータで「全員請求なし」が98.5%のため、再現率・AUCで説明 |
| 7 | 銀行の離脱比率 99:1 | 実際は 84:16（8,500 : 1,627） |
| 3·4·5 | 問題演習の正解表示が解説と異なる問題 | 8回目の中間点検で修正 |
| 回番号 | 原稿 8〜13回目 | このシリーズ 9〜14回目（8回目に中間点検） |

詳細は各ページのフッターの「元データと違えて書いた箇所」にあります。金融の回（11・13）と株価の実験は**教育用であり、投資助言ではありません。**

## ファイル

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 再ビルドする

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 表紙の絵を入れる

Gensparkで受け取った絵をリポジトリのルートにある`incoming/`フォルダに`cover_00.png`〜`cover_15.png`の名前で入れて：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出典

- 安相善（2024）．フィンテックデータ分析の基礎 1〜13回目の講義原稿 v1.0〜1.1（NCSフィンテックデータ分析 2001010802_19v2）．
- 実習データ：fintech-data、Revolution〜Revolution6、https://github.com/fintech-data

---

文・安相善（[www.ahnboat.xyz](https://www.ahnboat.xyz)）・(株)M-Robo 代表

キャラクター（博士・助手（ハル）・ショウジョウバエ研究員・算盤ボット・シア・モア・X1〜X3）の名前・設定・絵の著作権は安相善（個人）にあり、許可なく使用できません。絵：キャラクターパック（fruitfly-lab-expressions @ 86d04ac、ahnboat_lab_explainer キャラクターパック）。

---

<a id="uz"></a>

# Fintech maʼlumot tahlili asoslari — tadqiqot laboratoriyasi sharhi

![Fintech ma'lumot tahlili asoslari mundarija ekrani](assets/og_series.jpg)

> Fintech kompaniyasining ma'lumoti qayerdan keladi, qanday tozalanadi, nimani bashorat qiladi va qanday himoyalanadi?

Bu seriya "Fintech ma'lumot tahlili asoslari" 1–13-dars matni asosida **noekspertlar uchun tadqiqot laboratoriyasi sharhi sahifalari** sifatida qayta yaratilgan. 8-dars (oraliq) va 15-dars (yakuniy) da xulosa va test qo'shilgan, shuning uchun jami **15 dars**. Doktor · yordamchi (Haru) · meva pashshasi tadqiqotchisi · AbaBot olib boradi; bellashuvda stajyor Sia va Moa hakam, hali ochilmagan oila a'zolari X1, X2, X3 tomoshabin o'rnida.

Barcha tajriba, bellashuv va boshqaruv paneli **[fintech-data](https://github.com/fintech-data) dagi haqiqiy ochiq moliyaviy ma'lumot** bilan hisoblangan va bu repozitoriyning `data/` papkasiga nusxalangan.

- **Bu yerdan koʻring:** https://adminmrobo.github.io/fintech_data_analysis/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi nusxada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bu yerdan koʻring |
|---|---|---|
| 한국어 | `index.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Birinchi ekran — FinData Group Yeouido bosh ofis minorasi (3D)

Xayoliy fintech kompaniyasi **FinData Group (FinData Group)** Yeouido bosh ofisi **egizak minoralar**dan iborat. Gʻarbiy minorada 1–7-qavatlar (1-qism), sharqiy minoraning yuqori qismida 9–14-qavatlar (2-qism) va 15-qavatdagi kuzatuv maydoni bor; ikki binoni bogʻlovchi **8-qavatdagi osma koridor lounge**da oraliq nazorat oʻtkaziladi. Bir dars — bitta boʻlim, bitta boʻlim — bitta qavat.

| Qavat | Boʻlim | Sahifa |
|---|---|---|
| 15-qavat (sharqiy minora) | Kuzatuv maydoni · yakuniy takrorlash | 15 Yakuniy xulosa va test (9–14-darslar) |
| 14F | Axborot xavfsizligi va ma’lumot boshqaruvi markazi | 14 Ma'lumot xavfsizligi va sifatini boshqarish |
| 13F | Robo-maslahatchi bo‘limi | 13 Ma'lumotga asoslangan fintech xizmatini rejalashtirish |
| 12F | Ma'lumot vizualizatsiyasi studiyasi | 12 Fintech ma'lumotlarini vizualizatsiya qilish |
| 11F | Bozor ma’lumotlari laboratoriyasi | 11 Chuqur oʻqitish modellari va vaqt qatorlari tahlili |
| 10F | Kredit riskini modellashtirish xonasi | 10 Regressiya modellari (2) — logistik, qaror daraxti, xususiyat muhandisligi |
| 9F | Sugʻurta narxlash jamoasi | 09 Regressiya modellari (1) |
| 8-qavat (osma koridor) | Oraliq nazorat lounge'i | 08 Oraliq xulosa va test (1–7-darslar) |
| 7F | Model tekshiruv xonasi | 07 Ma'lumot tahlili modellarini baholash |
| 6F | Mijoz ketishini tahlil qilish jamoasi | 06 Ma'lumot tahlili amaliyoti — KNN·SVM·bo'lish·standartlashtirish |
| 5F | Ma'lumotni oldindan ishlash markazi | 05 Tasniflash modellari (1) — Colab va qayta ishlash |
| 4F | Tahlil vositalari xizmati | 04 Ma'lumot tahlili tushunchalarini tushunish |
| 3F | Ma'lumotlar rejalashtirish xonasi | 03 Ma'lumot tahlilига tayyorgarlik — yigʻish rejasi |
| 2F | Ma'lumot yigʻish jamoasi | 02 Fintech ma'lumotlarini yigʻish texnologiyasi |
| 1F | Fintech strategik rejalashtirish xonasi | 01 Fintech sanoatini tushunish va fintech ma'lumoti |
| L | Lobbi · axborot stoli | Mundarija |

Muqovaning 16 ta rasmi barchasi 16 bitli piksel sanʼatida. 3D tasvirni three.js (jsdelivr CDN) chizadi. Yuklanmasa, oʻng tomondagi yoʻriqnoma bilan ham yurish mumkin. Kompaniya va filial sozlamalari tushuntirish uchun oʻylab topilgan.

## Tuzilma va bellashuv

| Sahifa | Amaliy ma'lumot | Bellashuv | Natija |
|---|---|---|---|
| [01](01_fintech_industry.uz.html) | Bank mijozlari 10 127 kishi | Xatti-harakat 1 ustun va demografiya 16 ustun (AUC) | Pashsha |
| [02](02_data_collection.uz.html) | Sug'urta 1 338 kishi · fishing 1 353 ta | Tekshirilgan 600 ta va yorliq xatosi 947 ta (qamrov) | Pashsha |
| [03](03_collection_plan.uz.html) | Kredit ma'lumoti lugʻati 78 ustun · aksiya narxi | Oyiga 1 marta yigʻish va har kuni yigʻish (xato) | AbaBot |
| [04](04_analysis_concepts.uz.html) | Bank mijozi | Test ballari bo'yicha tanlangan k=15 va o'quv ballari 99.8% bo'lgan k=1 | Pashsha |
| [05](05_preprocessing.uz.html) | Bank mijozi | Unknown toifasini saqlash va qatorlarni o'chirish | Durrang |
| [06](06_knn_svm.uz.html) | Bank mijozi | Standartlashtirilgan SVM va standartlashtirilmagan SVM (qamrov) | Pashsha |
| [07](07_model_evaluation.uz.html) | Sayohat sug'urtasi 63 326 ta | Logistik va "hech kim da'vo qilmaydi" taqqoslash | Shartli |
| [08](08_midterm_review.uz.html) | — | Oraliq nazorat: darslik 35 savol · hisob 7 masala | — |
| [09](09_regression.uz.html) | Onlayn do'kon 1 000 kishi · sug'urta | Chiziqli va KNN regressiya (ekstrapolyatsiya MAE) | Pashsha |
| [10](10_logistic_tree.uz.html) | Bank mijozlari · sug'urta · bankrotlik 6 819 ta kompaniya | Asosiy 3 xususiyat va yaratilgan 6 xususiyat (R²) | AbaBot |
| [11](11_deep_learning_timeseries.uz.html) | Aksiya narxi 2013–2019 | "Ertaga = bugun" va AR(10) (MAE) | Pashsha |
| [12](12_visualization.uz.html) | Sugʻurta · aksiya narxi · xalqaro koʻrsatkichlar | Mediana va oʻrtacha (MAE / RMSE) | Shartli |
| [13](13_robo_advisor.uz.html) | Aksiya narxi 2013–2019 | Ushlab turish va harakatlanuvchi oʻrtacha kesishmasi (Amazon / Bitcoin) | Shartli |
| [14](14_security_quality.uz.html) | Sugʻurta · barcha asl ma'lumotlar | Kam guruhlangan va koʻp guruhlangan shaxssizlantirish (xavfli shaxslar soni) | AbaBot |
| [15](15_final_review.uz.html) | — | Yakuniy nazorat: darslik 30 savol · hisob 6 masala | — |

Bellashuv natijasi: meva pashshasi 6 · AbaBot 3 · shartli 3 · durang 1 — "faqat shubhalansangiz yutasiz" degan tushuncha paydo bo'lmasligi uchun ajratilgan.

## Har bir dars sahifasining tuzilmasi

3D bosh ofis minorasi → muqova → kirish → **Yangi kelganlarga — bu sahifani 3 qatorda** → laboratoriya a'zolari → nega bu mavzu → bosqichlar ①②③ → **bir qarashda boshqaruv paneli** → bellashuv → xulosa → xayrlashuv → bilimlar indeksi → ontologiya·bibliografiya toʻplami → pastki qism.

Har bir bosqichda: bu bosqichdan bitta narsa · nega bu usul · **matematik formulalardan qiynaladigan yordamchi nima deb soʻraydi** (maktab matematikasi → formula boʻlaklari jadvali → raqamlar bilan bir marta hisoblash) · kundalik hayotda | ma'lumot tahlilida · bosqich suhbati · tajriba · yechim va cheklovlar · ishda qoʻllash · yopiq Python kodi · tekshiruv testi (③ bosqichida **AI hukmi** savoli bor).

Barcha ekranlar oq fonda, har bir sahifa tashqi fayllarsiz ochiladi (faqat shrift va 3D CDN orqali).

## Amaliy noutbuklar va oʻqituvchi qoʻllanmasi

- **Darsma-dars Colab daftarlari** `notebooks/` — 13 ta (01–07, 09–14). Sahifadagi tajriba va bellashuv raqamlari bir xil ma'lumot va bir xil seed (42) bilan qayta hisoblanadi, ijro natijalari ham saqlangan. Har bir sahifadagi 3 qatorli xulosa va kod qutisida "Colab'da ochish" havolasi bor.
  Masalan: [01 noutbuk Colabda ochish](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Oʻqituvchi uchun dars rejasi** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100 daqiqalik tartib, har bir dars uchun 3 qatorli xulosa, bosqich asosiy jumlalari, bellashuv sozlamasi, taxtaga yoziladigan jumlalar, asl ma'lumotdan farq qilgan joylar.

## Haqiqiy ma'lumot tahlili amaliyoti (mustaqil kontent)

Dars boʻlimlaridan alohida, fintech-data amaliy kodlarini **oʻzingiz ishga tushirib, natijasini oʻqish** seriyasi.

| Qism | Sahifa | Kod · ma'lumot | Rasm koʻrsatmasi |
|---|---|---|---|
| #01 · Ochiq moliyaviy ma'lumot kodlarini yuklash (6 ta) | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.uz.html) | [`hands_on/01/`](hands_on/01/) — Revolution–Revolution6 ni A–F kod nomlari bilan nusxalash, asl nusxa, ishga tushirilgan noutbuk va ma'lumot | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 laboratoriya a'zolari ikki jamoaga boʻlinib (Pashsha jamoasi: Meva pashshasi tadqiqotchisi · Sia · Haru · X2 / AbaBot jamoasi: AbaBot · Moa · X1 · X3) guruh taqdimoti, yakka taqdimot, vizualizatsiya bellashuvi va maslahat bilan oʻtadi, Doktor hakamlik qiladi. Har bir raundda kod nima qilishi · ma'lumot xulosasi · ishga tushirish natijasi · AI hukmi burchagi · tekshiruv testi bor.

## Sharhlar natijasi

- **Oʻqitish usuli (avval tamoyil) sharhi:** AI hukmi savollari 13 ta, belgilarni oʻqish (Σ·e·φ·σ·R² va boshqalar), qoʻl hisobi misollari kuchaytirildi — `src/pages/_teaching.py`
- **Persona auditi (persona-review):** kod misollaridagi xatolar tuzatildi, boshqaruv panelidagi yorliqlar ustma-ust tushishi tuzatildi, ishlaydigan Colab noutbuk va oʻqituvchi qoʻllanmasi qoʻshildi, mobil (kengligi 700px va pastda) va ma'lumot tejash rejimida 3D minora faqat tugma bosilganda yuklanadi

## Asl ma'lumotdan farq qilgan joylar (asosiy bandlar)

| Dars | Asl ma'lumot | Bu seriya |
|---|---|---|
| 5·6·9·10 | Baliq·sharob·bass amaliy ma'lumoti | fintech-data bank mijozlari·sugʻurta·marketing ma'lumoti bilan xuddi shu jarayon |
| 11 | yfinance PayPal aksiya narxi (har ishga tushirishda oʻzgaradi) | Repodagi 2013–2019 yillar aksiyasi + "ertaga = bugun" asosidagi taqqoslash qo'shildi |
| 7 | Sug'urta da'vosi misoli "aniqlik 77% → 97%" | Bir xil ma'lumotda "hech kim da'vo qilmaydi" 98.5% bo'lgani uchun eslatma va AUC bilan tushuntirildi |
| 7 | Bank ketish nisbati 99:1 | Haqiqiy 84:16 (8 500 : 1 627) |
| 3·4·5 | Test savoli javob belgisi izohdan farq qiladigan savol | 8-darsdagi oraliq nazoratda tuzatildi |
| Dars raqami | Matn 8–13-darslar | Bu seriya 9–14-darslar (8-darsga oraliq nazorat) |

Batafsil ma'lumot har bir sahifa pastidagi "asl ma'lumotdan farqli joylar"da. Moliyaviy darslar (11 va 13) va aksiya tajribalari **o'quv maqsadida, investitsiya bo'yicha maslahat emas.**

## Fayllar

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Qayta yigʻish

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Muqova rasmini qoʻshish

Genspark'dan olingan rasmlarni repozitoriy ildizidagi `incoming/` papkasiga `cover_00.png` ~ `cover_15.png` nomlari bilan joylang va:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Manba

- Ahn Sangsun (2024). Fintech ma'lumot tahlili asoslari, 1–13-dars matni v1.0–1.1 (NCS Fintech ma'lumot tahlili 2001010802_19v2).
- Amaliy ma'lumot: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Matn · Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo kompaniyasi rahbari

Qahramonlar (Doktor · yordamchi (Haru) · Meva pashshasi tadqiqotchisi · AbaBot · Sia · Moa · X1–X3) nomlari, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga (shaxsan) tegishli, ruxsatsiz ishlatib boʻlmaydi. Rasmlar: qahramon paketi (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer qahramon paketi).

---

<a id="ru"></a>

# Основы анализа финтех-данных — комментарии лаборатории

![Оглавление серии Основы анализа финтех-данных](assets/og_series.jpg)

> Откуда берутся данные финтех-компании, как их очищают, что они предсказывают и как их защищают?

Эта серия переписывает конспект «Основы анализа финтех-данных», раунды 1–13, в **лабораторный разбор для читателей без технического образования**. Вставлены итоговые резюме и тесты на раунде 8 (промежуточный) и раунде 15 (итоговый) — **всего 15 раундов**. Ведут Доктор, ассистент (Хару), Исследователь-дрозофила и АбаБот; в поединках стажёры Сия и Моа судят, а ещё не раскрытые сотрудники X1, X2 и X3 сидят в зале.

Все эксперименты, поединки и панели посчитаны на **реальных открытых финансовых данных [fintech-data](https://github.com/fintech-data)**, скопированных в папку `data/` этого репозитория.

- **Открыть сразу:** https://adminmrobo.github.io/fintech_data_analysis/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Как выбрать: в меню вверху страницы — поле выбора языка 🌐, или нижний правый баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте в конец адреса, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Первый экран — головной офис группы FinData в Ёидо (3D)

Головной офис вымышленной финтех-компании **FinData Group** в Ёидо — **башни-близнецы**. В западном корпусе этажи 1–7 (часть 1), в восточном корпусе высокие этажи 9–14 (часть 2) и смотровая площадка на 15 этаже, а на 8 этаже, в **скайбридж-лаундже**, соединяющем корпуса, проходит промежуточная проверка. Один раунд — один отдел, один отдел — один этаж.

| Этаж | Отдел | Стр. |
|---|---|---|
| 15F (восточный корпус) | Смотровая площадка · итоговая проверка | 15 Итоговое резюме и тест (раунды 9–14) |
| 14F | Центр информационной безопасности и управления данными | 14 Безопасность и управление качеством данных |
| 13F | Подразделение робо-советников | 13 Проектирование финтех-сервисов на основе данных |
| 12F | Студия визуализации данных | 12 Визуализация финтех-данных |
| 11F | Лаборатория рыночных данных | 11 Модели глубокого обучения и анализ временных рядов |
| 10F | Лаборатория моделирования кредитного риска | 10 Модели регрессии (2) — логистическая, деревья решений, инжиниринг признаков |
| 9F | Отдел ценообразования страхования | 09 Модели регрессии (1) |
| 8F (скайбридж) | Зал промежуточной проверки | 08 Промежуточное резюме и тест (раунды 1–7) |
| 7F | Зал проверки моделей | 07 Оценка моделей анализа данных |
| 6F | Отдел анализа оттока клиентов | 06 Практика анализа данных — KNN, SVM, разбиение, стандартизация |
| 5F | Центр предобработки данных | 05 Модели классификации (1) — Colab и предобработка |
| 4F | Отдел поддержки аналитических инструментов | 04 Понятия анализа данных |
| 3F | Отдел планирования данных | 03 Подготовка к анализу — план сбора |
| 2F | Команда сбора данных | 02 Технологии сбора финтех-данных |
| 1F | Отдел стратегического планирования финтеха | 01 Понимание финтех-индустрии и финтех-данных |
| L | Холл · стойка информации | Оглавление |

Все 16 обложек — пиксель-арт 16-бит. 3D рисуется через three.js (CDN jsdelivr). Если его не удалось загрузить, переходить можно и по указателю справа. Настройки компании и филиалов — вымышленные, для пояснения.

## Состав и поединки

| Стр. | Учебные данные | Поединки | Результаты |
|---|---|---|---|
| [01](01_fintech_industry.ru.html) | 10 127 клиентов банка | Поведение 1 столбец против демографии 16 столбцов (AUC) | Дрозофила |
| [02](02_data_collection.ru.html) | Страхование 1 338 человек · фишинг 1 353 записи | Проверено 600 записей против 947 ошибок меток (полнота) | Дрозофила |
| [03](03_collection_plan.ru.html) | 78 столбцов данных о кредитах · цены акций | Сбор раз в месяц против ежедневного (погрешность) | АбаБот |
| [04](04_analysis_concepts.ru.html) | Клиенты банка | k=15 по баллу на контроле против 99,8% на обучении при k=1 | Дрозофила |
| [05](05_preprocessing.ru.html) | Клиенты банка | Сохранить категорию Unknown против удаления строк | Ничья |
| [06](06_knn_svm.ru.html) | Клиенты банка | SVM со стандартизацией против без неё (полнота) | Дрозофила |
| [07](07_model_evaluation.ru.html) | 63 326 случаев страхования путешествий | Логистическая регрессия против «никто не обращается» | Условно |
| [08](08_midterm_review.ru.html) | — | Промежуточная проверка: 35 вопросов из учебника · 7 расчётных задач | — |
| [09](09_regression.ru.html) | 1 000 клиентов магазина · страхование | Линейная против KNN-регрессии (экстраполяция MAE) | Дрозофила |
| [10](10_logistic_tree.ru.html) | Клиенты банка · страхование · дефолт 6 819 компаний | 3 базовых признака против 6 созданных (R²) | АбаБот |
| [11](11_deep_learning_timeseries.ru.html) | Цены акций 2013–2019 | «Завтра = сегодня» против AR(10) (MAE) | Дрозофила |
| [12](12_visualization.ru.html) | Страхование · цены акций · международные показатели | Медиана против среднего (MAE / RMSE) | Условно |
| [13](13_robo_advisor.ru.html) | Цены акций 2013–2019 | Купить и держать против пересечения скользящих средних (Amazon / биткоин) | Условно |
| [14](14_security_quality.ru.html) | Страхование · полный исходный набор | Слабое обезличивание против сильного (количество людей под риском) | АбаБот |
| [15](15_final_review.ru.html) | — | Итоговая проверка: 30 вопросов из учебника · 6 расчётных задач | — |

Итоги поединков: дрозофила 6 · АбаБот 3 · условно 3 · ничья 1. Чтобы не возникало вывода «достаточно сомневаться, чтобы выиграть», результаты разделены по критериям.

## Структура страниц раундов

3D-головной офис → обложка → герой → **Для тех, кто пришёл впервые — эта страница в 3 строках** → команда лаборатории → почему эта тема → этапы ①②③ → **Панель одним взглядом** → поединок → итоги → заключение → индекс знаний → пакет онтологии и библиографии → нижний колонтитул.

На каждом этапе: главная мысль этапа · почему выбран этот метод · **ассистент, который не любит математические формулы, задаёт вопросы за вас** (школьный раздел математики → таблица частей формулы → разобрать на числах) · в быту это · в анализе данных · беседа этапа · эксперимент · разбор и ограничения · как применить на работе · свёрнутый код на Python · вопросы для проверки (на этапе ③ — один вопрос **Суждение ИИ**).

Все экраны на белом фоне, каждая страница открывается без внешних файлов (CDN только для шрифтов и 3D).

## Практические ноутбуки и руководство для преподавателя

- **Ноутбуки Colab по раундам** `notebooks/` — 13 шт. (01–07, 09–14). Они пересчитывают цифры экспериментов и поединков на страницах на тех же данных и с тем же seed (42), сохранённые результаты выполнения тоже есть. В поле «3 строки» и в блоках кода на каждой странице есть ссылка «Открыть в Colab».
  Пример: [Открыть ноутбук 01 в Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Руководство для ведущего** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — порядок проведения на 100 минут, 3 строки и ключевые этапы по раундам, настройки поединков, фразы для доски, что записано иначе, чем в исходных данных.

## Практика анализа данных своими руками (отдельный материал)

Отдельная серия, не связанная с раундами курса: вы **сами запускаете** код практики fintech-data и **читаете результат**.

| Часть | Страница | Код · данные | Описание изображения |
|---|---|---|---|
| #01 · Загрузка 6 открытых финансовых наборов данных | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ru.html) | [`hands_on/01/`](hands_on/01/) — скопировать Revolution–Revolution6 под именами код A–F, оригиналы, исполняемый ноутбук, данные | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 проходит так: сотрудники лаборатории делятся на две команды (команда дрозофилы: Исследователь-дрозофила · Сия · Хару · X2 / команда АбаБота: АбаБот · Моа · X1 · X3), проводят групповые и индивидуальные выступления, визуальный поединок и консультации, а Доктор судит. В каждом раунде есть: что делает код · сводка данных · результат выполнения · угол суждения ИИ · вопросы для проверки.

## Учтённые замечания

- **Проверка по методике обучения (сначала принцип):** 13 вопросов «Суждение ИИ», разбор чтения обозначений (Σ, e, φ, σ, R² и т. д.), добавлены расчёты вручную — `src/pages/_teaching.py`
- **Аудит персонажей (persona-review):** исправлены ошибки в примерах кода, исправлено наложение подписей на панелях, добавлены работающие ноутбуки Colab и руководство для преподавателя; на телефоне (ширина ≤ 700px) и в режиме экономии трафика 3D-башня загружается только по нажатию кнопки

## Где записано иначе, чем в исходных данных (основное)

| Раунд | Исходные данные | Эта серия |
|---|---|---|
| 5·6·9·10 | Учебные данные с рыбой, вином и окунем | Тот же ход работы на данных fintech-data: банк, страхование, маркетинг |
| 11 | Цены PayPal через yfinance (меняются при каждом запуске) | Цены 2013–2019 из репозитория + добавлено сравнение с «завтра = сегодня» |
| 7 | Пример страховых выплат «точность 77% → 97%» | На тех же данных «никто не обращается» даёт 98,5%, поэтому объяснено через полноту и AUC |
| 7 | Доля ухода клиентов банка 99:1 | Фактически 84:16 (8 500 : 1 627) |
| 3·4·5 | Вопрос, где отмеченный правильный ответ в тесте не совпадает с разбором | Исправлено на промежуточной проверке раунда 8 |
| Номер раунда | Раунды 8–13 конспекта | Раунды 9–14 этой серии (промежуточная проверка на раунде 8) |

Подробности — в блоке «Где записано иначе, чем в исходных данных» внизу каждой страницы. Финансовые раунды (11 и 13) и эксперименты с ценами акций **носят учебный характер и не являются инвестиционной консультацией.**

## Файлы

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Пересобрать

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Добавить изображения обложек

Поместите изображения, полученные от Genspark, в папку `incoming/` в корне репозитория под именами `cover_00.png` … `cover_15.png`, затем:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Источник

- Ан Сансон (2024). Основы анализа финтех-данных, конспекты лекций раундов 1–13, v1.0–1.1 (NCS финтех-анализ данных 2001010802_19v2).
- Учебные данные: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Текст · Ан Сансон ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · генеральный директор M-Robo

Имена, образы и рисунки персонажей (Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · Сия · Моа · X1–X3) принадлежат Ан Сансону (лицу) и не могут использоваться без разрешения. Изображения: набор персонажей (fruitfly-lab-expressions @ 86d04ac, набор персонажей ahnboat_lab_explainer).

---

<a id="vi"></a>

# Cơ sở phân tích dữ liệu fintech — Giải thích phòng nghiên cứu

![Màn hình mục lục Cơ sở phân tích dữ liệu fintech](assets/og_series.jpg)

> Dữ liệu của công ty fintech đến từ đâu, được làm sạch thế nào, dự đoán điều gì và được bảo vệ ra sao?

Chuỗi này dựng lại bản thảo bài giảng 「Cơ sở phân tích dữ liệu fintech」 bài 1~13 thành **trang giải thích phòng nghiên cứu cho người không chuyên**. Có kiểm tra giữa kỳ (bài 8) và tổng kết cuối kỳ (bài 15) xen kẽ, nên **tổng cộng 15 bài**. Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt; trong các đối đầu, thực tập sinh Sia và Moa làm trọng tài, còn các thành viên X1·X2·X3 chưa công bố ngồi ghế khán giả.

Mọi thí nghiệm, đối đầu và bảng điều khiển đều được tính từ **dữ liệu tài chính công khai thật của [fintech-data](https://github.com/fintech-data)**, đã sao chép vào thư mục `data/` của kho này.

- **Xem ngay:** https://adminmrobo.github.io/fintech_data_analysis/index.vi.html

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Màn hình đầu — tòa tháp trụ sở Yeouido của FinData Group (3D)

Trụ sở Yeouido của công ty fintech giả định **FinData Group** là **tòa tháp đôi**. Tòa Tây có tầng 1~7 (Phần 1), cánh Đông có tầng 9~14 (Phần 2) và đài quan sát tầng 15, còn **sảnh cầu nối tầng 8** nối hai cánh là nơi kiểm tra giữa kỳ. Mỗi bài tương ứng một phòng ban, mỗi phòng ban một tầng.

| Tầng | Phòng ban | Trang |
|---|---|---|
| 15F (cánh Đông) | Đài quan sát · kiểm tra cuối kỳ | 15 Tổng kết cuối kỳ và câu đố (bài 9~14) |
| 14F | Trung tâm bảo mật thông tin·quản trị dữ liệu | 14 Bảo mật và quản lý chất lượng dữ liệu |
| 13F | Bộ phận robo-advisor | 13 Lập kế hoạch dịch vụ fintech dựa trên dữ liệu |
| 12F | Studio trực quan hóa dữ liệu | 12 Trực quan hóa dữ liệu fintech |
| 11F | Phòng dữ liệu thị trường | 11 Mô hình học sâu và phân tích dữ liệu chuỗi thời gian |
| 10F | Phòng mô hình hóa rủi ro tín dụng | 10 Mô hình hồi quy (2) — logistic·cây quyết định·kỹ thuật đặc trưng |
| 9F | Đội định giá bảo hiểm | 09 Mô hình hồi quy (1) |
| 8F (sảnh cầu nối) | Sảnh kiểm tra giữa kỳ | 08 Tổng kết giữa kỳ và câu đố (bài 1~7) |
| 7F | Phòng kiểm định mô hình | 07 Đánh giá mô hình phân tích dữ liệu |
| 6F | Nhóm phân tích rời bỏ khách hàng | 06 Thực hành phân tích dữ liệu — KNN·SVM·chia tập·chuẩn hóa |
| 5F | Trung tâm tiền xử lý dữ liệu | 05 Mô hình phân loại (1) — Colab và tiền xử lý |
| 4F | Phòng hỗ trợ công cụ phân tích | 04 Hiểu khái niệm phân tích dữ liệu |
| 3F | Phòng kế hoạch dữ liệu | 03 Chuẩn bị phân tích dữ liệu — kế hoạch thu thập |
| 2F | Nhóm thu thập dữ liệu | 02 Kỹ thuật thu thập dữ liệu fintech |
| 1F | Phòng Chiến lược Fintech | 01 Hiểu ngành fintech và dữ liệu fintech |
| L | Sảnh · bàn hướng dẫn | Mục lục |

16 ảnh bìa đều là pixel art 16-bit. Phần 3D được vẽ bằng three.js (CDN jsdelivr). Nếu không tải được, vẫn có thể di chuyển bằng bảng chỉ dẫn bên phải. Thiết lập công ty·chi nhánh chỉ là thiết lập minh họa giả định.

## Cấu trúc và đối đầu

| Trang | Dữ liệu thực hành | Đối đầu | Kết quả |
|---|---|---|---|
| [01](01_fintech_industry.vi.html) | Ngân hàng 10.127 khách | Hành vi 1 cột vs nhân khẩu 16 cột (AUC) | Ruồi giấm |
| [02](02_data_collection.vi.html) | Bảo hiểm 1.338 người · phishing 1.353 website | 600 hồ sơ kiểm tra vs 947 lỗi nhãn (độ nhạy) | Ruồi giấm |
| [03](03_collection_plan.vi.html) | Từ điển khoản vay 78 cột · giá cổ phiếu | Thu thập hằng tháng vs hằng ngày (sai số) | AbaBot |
| [04](04_analysis_concepts.vi.html) | Khách ngân hàng | k=15 chọn theo điểm kiểm tra vs k=1 điểm học 99,8% | Ruồi giấm |
| [05](05_preprocessing.vi.html) | Khách ngân hàng | Giữ danh mục Unknown vs xóa hàng | Hòa |
| [06](06_knn_svm.vi.html) | Khách ngân hàng | SVM có chuẩn hóa vs SVM thô (độ nhạy) | Ruồi giấm |
| [07](07_model_evaluation.vi.html) | Bảo hiểm du lịch 63.326 hồ sơ | Logistic vs "tất cả đều không yêu cầu" | Có điều kiện |
| [08](08_midterm_review.vi.html) | — | Kiểm tra giữa kỳ: 35 câu giáo án · 7 bài toán | — |
| [09](09_regression.vi.html) | Trung tâm thương mại 1.000 người · bảo hiểm | Hồi quy tuyến tính vs KNN (MAE ngoại suy) | Ruồi giấm |
| [10](10_logistic_tree.vi.html) | Khách ngân hàng · bảo hiểm · 6.819 công ty vỡ nợ | 3 đặc trưng gốc vs 6 đặc trưng tạo ra (R²) | AbaBot |
| [11](11_deep_learning_timeseries.vi.html) | Giá cổ phiếu 2013~2019 | "Ngày mai = hôm nay" vs AR(10) (MAE) | Ruồi giấm |
| [12](12_visualization.vi.html) | Bảo hiểm · giá cổ phiếu · chỉ số quốc tế | Trung vị vs trung bình (MAE / RMSE) | Có điều kiện |
| [13](13_robo_advisor.vi.html) | Giá cổ phiếu 2013~2019 | Giữ mua vs giao cắt trung bình động (Amazon / Bitcoin) | Có điều kiện |
| [14](14_security_quality.vi.html) | Bảo hiểm · toàn bộ dữ liệu gốc | Khử định danh ít gộp vs gộp mạnh (số người rủi ro) | AbaBot |
| [15](15_final_review.vi.html) | — | Kiểm tra cuối kỳ: 30 câu giáo án · 6 bài toán | — |

Kết quả đối đầu là Ruồi giấm 6 · AbaBot 3 · có điều kiện 3 · hòa 1, được tách ra để không tạo hiểu lầm rằng "chỉ cần nghi ngờ là thắng".

## Cấu trúc trang của từng bài

Tòa tháp 3D → bìa → phần mở đầu → **Dành cho người mới — trang này trong 3 dòng** → thành viên phòng nghiên cứu → vì sao chọn chủ đề này → các bước ①②③ → **Bảng điều khiển một lượt** → đối đầu → tổng kết → lời kết → chỉ mục tri thức → gói bản thể học·thư mục → chân trang.

Mỗi bước gồm: một điều cần mang theo · vì sao dùng phương pháp này · **Trợ lý không giỏi toán sẽ hỏi thay bạn về công thức** (đơn vị toán ở trường → bảng các mảnh công thức → thử một lần bằng số) · Quy đổi sang đời thường | Trong phân tích dữ liệu · hội thoại trong bước · thí nghiệm · cách giải và giới hạn · khi dùng trong công việc · mã Python gấp lại · câu đố kiểm tra (bước ③ có 1 câu **phán đoán của AI**).

Màn hình đều nền trắng, mỗi trang mở được mà không cần tệp ngoài (chỉ phông chữ và 3D dùng CDN).

## Sổ tay thực hành và hướng dẫn cho giảng viên

- **Sổ Colab theo từng bài** `notebooks/` — 13 sổ (01~07, 09~14). Tính lại các số liệu của thí nghiệm và đối đầu trong trang với cùng dữ liệu và cùng seed (42), có lưu cả kết quả chạy. Hộp 3 dòng tóm tắt và hộp mã của mỗi trang đều có liên kết 「Mở trong Colab」.
  Ví dụ: [Mở sổ 01 trong Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Hướng dẫn tiến hành cho giảng viên** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — thứ tự tiến hành theo 100 phút, tóm tắt 3 dòng từng bài, ý cốt lõi từng bước, thiết lập đối đầu, câu ghi bảng, chỗ khác dữ liệu gốc.

## Phần thực hành phân tích dữ liệu thật (nội dung độc lập)

Tách biệt với các bài học, đây là chuỗi **tự chạy mã thực hành fintech-data và đọc kết quả**.

| Phần | Trang | Mã·dữ liệu | Chỉ dẫn hình ảnh |
|---|---|---|---|
| #01 · Nạp 6 bộ mã dữ liệu tài chính công khai | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.vi.html) | [`hands_on/01/`](hands_on/01/) — sao chép Revolution~Revolution6 theo tên mã A~F, bản gốc·sổ đã chạy·dữ liệu | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 được tiến hành bằng cách chia thành hai đội (đội Ruồi giấm: Nhà nghiên cứu Ruồi giấm·Sia·Haru·X2 / đội AbaBot: AbaBot·Moa·X1·X3): báo cáo nhóm, báo cáo cá nhân, đối đầu trực quan hóa, tư vấn; Tiến sĩ làm trọng tài. Mỗi vòng có việc mã làm gì · tóm tắt dữ liệu · kết quả chạy · góc phán đoán của AI · câu đố kiểm tra.

## Phản hồi đã áp dụng

- **Rà soát kỹ năng sư phạm (nguyên tắc trước, sư phạm sau):** 13 câu phán đoán của AI, cách đọc ký hiệu (Σ·e·φ·σ·R² v.v.), bổ sung ví dụ tính tay — `src/pages/_teaching.py`
- **Kiểm toán persona (persona-review):** sửa lỗi ví dụ mã, sửa nhãn bảng điều khiển bị chồng lên nhau, thêm sổ Colab chạy được và hướng dẫn giảng viên, trên điện thoại (rộng ≤700px) hoặc chế độ tiết kiệm dữ liệu chỉ tải tòa tháp 3D khi bấm nút

## Chỗ viết khác dữ liệu gốc (các mục chính)

| Bài | Dữ liệu gốc | Chuỗi này |
|---|---|---|
| 5·6·9·10 | Dữ liệu thực hành cá·rượu vang·cá vược | Dữ liệu ngân hàng·bảo hiểm·tiếp thị của fintech-data theo cùng quy trình |
| 11 | Giá PayPal qua yfinance (thay đổi theo thời điểm chạy) | Giá cổ phiếu 2013~2019 trong kho + thêm so sánh với "ngày mai = hôm nay" |
| 7 | Ví dụ yêu cầu bảo hiểm "chính xác 77% → 97%" | Trên cùng dữ liệu, "không ai yêu cầu" đạt 98,5% nên giải thích bằng độ nhạy·AUC |
| 7 | Tỷ lệ rời bỏ ngân hàng 99:1 | Thực tế 84:16 (8,500 : 1,627) |
| 3·4·5 | Câu trong phần làm bài có đáp án đánh dấu khác lời giải | Đã sửa ở kiểm tra giữa kỳ bài 8 |
| Số bài | Bản thảo bài 8~13 | Bài 9~14 của chuỗi này (kiểm tra giữa kỳ ở bài 8) |

Chi tiết có trong mục "Chỗ viết khác dữ liệu gốc" ở chân trang từng trang. Các bài tài chính (11·13) và thí nghiệm giá cổ phiếu **chỉ mang tính giáo dục và không phải tư vấn đầu tư.**

## Tệp

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Build lại

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Đưa ảnh bìa vào

Đặt các ảnh nhận từ Genspark vào thư mục `incoming/` ở gốc kho với tên `cover_00.png` ~ `cover_15.png`, rồi:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Nguồn

- Ahn Sangsun (2024). Bản thảo bài giảng Cơ sở phân tích dữ liệu fintech bài 1~13 v1.0~1.1 (NCS Phân tích dữ liệu fintech 2001010802_19v2).
- Dữ liệu thực hành: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

Viết bởi Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · Giám đốc M-Robo

Tên, thiết lập và bản quyền hình vẽ của nhân vật (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Sia · Moa · X1~X3) thuộc về Ahn Sangsun (cá nhân), không được dùng khi chưa có sự đồng ý. Hình: bộ nhân vật (fruitfly-lab-expressions @ 86d04ac, bộ nhân vật ahnboat_lab_explainer).

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 金融科技数据分析基础 — 研究室解读

![金融科技数据分析基础目录画面](assets/og_series.jpg)

> 金融科技公司的数据从哪里来，如何被整理，预测什么，又如何被保护？

本系列是将讲义「金融科技数据分析基础」第1~13课重新制作为**面向非专业读者的实验室解说页面**。在第8课(期中)和第15课(期末)插入总结与测验，**共15课**。博士 · 助手(Haru) · 果蝇研究员 · 算盘宝负责讲解，对决中实习生西娅·茉雅担任裁判，尚未公开的成员 X1·X2·X3 坐在观众席。

所有实验·对决·仪表板，都是将 **[fintech-data](https://github.com/fintech-data)的真实公开金融数据**复制到本仓库 `data/` 后计算的。

- **直接访问:** https://adminmrobo.github.io/fintech_data_analysis/index.zh.html

## 语言

本系列提供韩语原版及6种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为支持的语言，则会切换到该语言版本。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接访问 |
|---|---|---|
| 한국어 | `index.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 首页 — FinData 集团汝矣岛总部大楼 (3D)

虚构的金融科技企业 **FinData 集团(FinData Group)** 汝矣岛总部是**双子塔**。西楼有1~7层(第一部分)，东楼上层有9~14层(第二部分)和15层瞭望台，连接两栋楼的**第8层天桥休息室**进行期中检查。一门课对应一个部门，一个部门对应一层楼。

| 楼层 | 部门 | 页面 |
|---|---|---|
| 15F (东楼) | 瞭望台 · 期末检查 | 15 期末总结与测验 (第9~14课) |
| 14F | 信息保护·数据治理中心 | 14 数据安全与质量管理 |
| 13F | 智能投顾事业部 | 13 数据驱动的金融科技服务策划 |
| 12F | 数据可视化工作室 | 12 金融科技数据可视化 |
| 11F | 市场数据实验室 | 11 深度学习模型与时间序列数据分析 |
| 10F | 信用风险建模室 | 10 回归模型(2) — 逻辑回归·决策树·特征工程 |
| 9F | 保险定价团队 | 09 回归模型(1) |
| 8F (天桥) | 期中检查休息室 | 08 期中总结与测验 (第1~7课) |
| 7F | 模型验证室 | 07 数据分析模型的评估 |
| 6F | 客户流失分析团队 | 06 数据分析实践 — KNN·SVM·划分·标准化 |
| 5F | 数据预处理中心 | 05 分类模型(1) — Colab与预处理 |
| 4F | 分析工具支持室 | 04 数据分析概念的理解 |
| 3F | 数据策划室 | 03 数据分析的准备 — 收集计划 |
| 2F | 数据收集团队 | 02 金融科技数据收集技术 |
| 1F | 金融科技战略策划室 | 01 金融科技行业的理解与金融科技数据 |
| L | 大厅 · 服务台 | 目录 |

封面 16 张均为 16 位像素画。3D 使用 three.js(jsdelivr CDN)绘制。若无法加载，仅通过右侧指示牌也可以移动。公司·分公司设置为说明用虚构设定。

## 构成与对决

| 页面 | 实践数据 | 对决 | 结果 |
|---|---|---|---|
| [01](01_fintech_industry.zh.html) | 银行客户 10,127人 | 行为1列 vs 人口统计16列 (AUC) | 果蝇 |
| [02](02_data_collection.zh.html) | 保险1,338人 · 钓鱼1,353个 | 检查的600条 vs 标签错误947条 (召回率) | 果蝇 |
| [03](03_collection_plan.zh.html) | 贷款数据字典78列 · 股价 | 每月1次收集 vs 每天收集 (误差) | 算盘宝 |
| [04](04_analysis_concepts.zh.html) | 银行客户 | 按测试分数选出的 k=15 vs 训练分数99.8%的 k=1 | 果蝇 |
| [05](05_preprocessing.zh.html) | 银行客户 | 保留Unknown类别 vs 删除行 | 平局 |
| [06](06_knn_svm.zh.html) | 银行客户 | 标准化SVM vs 原样SVM (召回率) | 果蝇 |
| [07](07_model_evaluation.zh.html) | 旅行保险 63,326条 | 逻辑回归 vs “全部无理赔” | 有条件 |
| [08](08_midterm_review.zh.html) | — | 期中检查：教材35题 · 计算7题 | — |
| [09](09_regression.zh.html) | 购物网站1,000人 · 保险 | 线性 vs KNN回归 (外推MAE) | 果蝇 |
| [10](10_logistic_tree.zh.html) | 银行客户 · 保险 · 破产6,819家公司 | 基础特征3个 vs 构造特征6个 (R²) | 算盘宝 |
| [11](11_deep_learning_timeseries.zh.html) | 股价 2013~2019 | “明天 = 今天” vs AR(10) (MAE) | 果蝇 |
| [12](12_visualization.zh.html) | 保险 · 股价 · 国际指标 | 中位数 vs 平均值 (MAE / RMSE) | 有条件 |
| [13](13_robo_advisor.zh.html) | 股价 2013~2019 | 买入持有 vs 均线交叉 (亚马逊 / 比特币) | 有条件 |
| [14](14_security_quality.zh.html) | 保险 · 原始数据全部 | 细分去标识 vs 粗分去标识 (风险人数) | 算盘宝 |
| [15](15_final_review.zh.html) | — | 期末检查：教材30题 · 计算6题 | — |

对决结果为果蝇6 · 算盘宝3 · 有条件3 · 平局1，为避免“只要怀疑就赢”的误解而进行了区分。

## 各课次页面的结构

3D总部大楼 → 封面 → 英雄区 → **致初次来访者 — 本页用3行说明** → 实验室成员 → 为什么是这个主题 → 步骤①②③ → **一览仪表板** → 对决 → 总结 → 结语 → 知识索引 → 本体·文献包 → 页脚。

每个步骤包括：本步骤要带走的一件事 · 为什么用这种方法 · **助手(Haru)替不擅长数学公式的读者提问**(学校数学单元 → 公式片段表 → 用数字算一遍) · 用日常来比喻 | 在数据分析中 · 步骤对话 · 实验 · 解法与局限 · 工作中如何使用 · 折叠的Python代码 · 随堂测验(步骤③包含 **AI判断** 题1道)。

所有页面背景均为白色，各页面无需外部文件即可打开(仅字体·3D 使用 CDN)。

## 实践笔记本与讲师指南

- **各课次 Colab 笔记本** `notebooks/` — 共13个(01~07, 09~14)。用相同数据和相同种子(42)重新计算页面中的实验·对决数字，并保存了运行结果。各页面的3行摘要框与代码框中都有「在 Colab 中打开」链接。
  例：[在 Colab 中打开 01 笔记本](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **讲师授课指南** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 以100分钟为基准的授课流程、各课3行摘要·各步骤核心·对决设置·板书语句·与原始数据不同之处。

## 实际动手的数据分析篇 (独立内容)

与讲座课次分开，是**亲自运行 fintech-data 实践代码并阅读结果**的系列。

| 篇 | 页面 | 代码·数据 | 图像说明 |
|---|---|---|---|
| #01 · 导入6个公开金融数据代码 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.zh.html) | [`hands_on/01/`](hands_on/01/) — 以代码 A~F 名称复制 Revolution~Revolution6，原始·运行版笔记本·数据 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 中，实验室成员分为两个小组(果蝇小组：果蝇研究员·西娅·Haru·X2 / 算盘宝小组：算盘宝·茉雅·X1·X3)，以小组发表·个人发表·可视化对决·咨询的方式进行，博士担任裁判。每一轮都有代码做了什么 · 数据摘要 · 运行结果 · AI判断区 · 随堂测验。

## 审阅反映

- **教学法技能(先原理的教学法)审阅：** AI判断题13道、符号阅读方法(Σ·e·φ·σ·R² 等)、补充手算示例 — `src/pages/_teaching.py`
- **角色审计(persona-review)：** 修正代码示例错误、修正仪表板标签重叠、新增可运行的 Colab 笔记本·讲师指南、在手机(宽度700px以下)·省流模式下改为仅在点击按钮时加载3D大楼

## 与原始数据不同之处 (主要项目)

| 课次 | 原始数据 | 本系列 |
|---|---|---|
| 5·6·9·10 | 鱼·葡萄酒·鲈鱼实践数据 | 用 fintech-data 银行客户·保险·营销数据走同一过程 |
| 11 | yfinance PayPal 股价(每次运行结果不同) | 仓库内股价 2013~2019 + 新增“明天 = 今天”基准比较 |
| 7 | 保险理赔案例 “准确率 77% → 97%” | 同一数据中“全部无理赔”即为98.5%，因此用召回率·AUC说明 |
| 7 | 银行流失比例 99:1 | 实际为 84:16 (8,500 : 1,627) |
| 3·4·5 | 练习题答案标示与解说不一致的题目 | 在第8课期中检查中已更正 |
| 课次编号 | 讲义第8~13课 | 本系列第9~14课 (第8课插入期中检查) |

详细内容请见各页页脚的“与原始数据不同之处”。金融相关课次(11·13)和股价实验**仅用于教学，不构成投资建议。**

## 文件

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 重新构建

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 放入封面图画

将从 Genspark 获得的图画保存到仓库根目录的 `incoming/` 文件夹，命名为 `cover_00.png` ~ `cover_15.png`，然后：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出处

- 安尚善 (2024). 金融科技数据分析基础 第1~13课讲义 v1.0~1.1 (NCS 金融科技数据分析 2001010802_19v2).
- 实践数据: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

作者 · 安尚善 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo 公司 CEO

角色(博士 · 助手(Haru) · 果蝇研究员 · 算盘宝 · 西娅 · 茉雅 · X1~X3)的名称·设定·图画著作权归安尚善(个人)所有，未经许可不得使用。图画：角色包 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 角色包)。

---

<a id="en"></a>

# Fundamentals of Fintech Data Analysis — Lab Explainer

![Table of contents screen for Fundamentals of Fintech Data Analysis](assets/og_series.jpg)

> Where does fintech company data come from, how is it refined, what does it predict, and how is it protected?

This series rebuilds the lecture manuscript 「Fundamentals of Fintech Data Analysis」 sessions 1–13 as **research-lab explainer pages for non-specialist readers**. Midterm (session 8) and final (session 15) review summaries and quizzes are inserted, for **15 sessions in total**. The Doctor, the Assistant (Haru), the Fruit Fly Researcher, and AbaBot host. In the Showdowns, Intern Sia and Moa serve as judges, and family members X1, X2, and X3, not yet revealed, sit in the audience.

All experiments, showdowns, and dashboards were computed by copying **real public financial data from [fintech-data](https://github.com/fintech-data)** into this repository's `data/` folder.

- **View now:** https://adminmrobo.github.io/fintech_data_analysis/index.en.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick one from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visiting a Korean page, if your browser language is supported, you're moved to that language edition. If you come in via a translated URL, it opens as is.
- Append `?lang=en` (and so on) to the URL to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Opening screen — 3D view of the FinData Group Yeouido headquarters tower

The Yeouido headquarters of the fictional fintech company **FinData Group** is a twin tower. The west wing holds floors 1–7 (Part 1), the high floors of the east wing hold floors 9–14 (Part 2) and a 15th-floor observation deck, and the **8th-floor skybridge lounge** connecting the two wings hosts the midterm check. Each session is one department, and each department is one floor.

| Floor | Department | Page |
|---|---|---|
| 15F (east wing) | Observation deck · final check | 15 Final summary and quiz (Sessions 9–14) |
| 14F | Information Security and Data Governance Center | 14 Data security and quality management |
| 13F | Robo-advisor business unit | 13 Designing data-driven fintech services |
| 12F | Data Visualization Studio | 12 Fintech data visualization |
| 11F | Market Data Lab | 11 Deep learning models and time series data analysis |
| 10F | Credit Risk Modeling Lab | 10 Regression (2) — logistic, decision trees, feature engineering |
| 9F | Insurance Pricing Team | 09 Regression (1) |
| 8F (Skybridge) | Midterm Check Lounge | 08 Midterm summary and quiz (Sessions 1–7) |
| 7F | Model Validation Lab | 07 Evaluating data analysis models |
| 6F | Customer Churn Analysis Team | 06 Data analysis practice — KNN, SVM, splitting, standardization |
| 5F | Data Preparation Center | 05 Classification (1) — Colab and preprocessing |
| 4F | Analysis Tools Support Desk | 04 Understanding data analysis concepts |
| 3F | Data Planning Office | 03 Preparing for data analysis — collection planning |
| 2F | Data Collection Team | 02 Fintech data collection techniques |
| 1F | Fintech Strategy Planning Office | 01 Understanding the fintech industry and fintech data |
| L | Lobby · information desk | Contents |

All 16 cover images are 16-bit pixel art. The 3D view is drawn with three.js (jsDelivr CDN). If it fails to load, you can still navigate with the signboard on the right. Company and branch settings are fictional, for illustration only.

## Structure and showdowns

| Page | Practice data | Showdowns | Results |
|---|---|---|---|
| [01](01_fintech_industry.en.html) | 10,127 bank customers | Behavior, 1 column vs demographics, 16 columns (AUC) | Fruit Fly |
| [02](02_data_collection.en.html) | 1,338 insurance · 1,353 phishing sites | Checked 600 cases vs 947 label errors (recall) | Fruit Fly |
| [03](03_collection_plan.en.html) | Loan data dictionary, 78 columns · stock prices | Monthly collection vs daily collection (error) | AbaBot |
| [04](04_analysis_concepts.en.html) | Bank customers | k=15 chosen by test score vs k=1 with 99.8% training score | Fruit Fly |
| [05](05_preprocessing.en.html) | Bank customers | Keep the Unknown category vs delete rows | Draw |
| [06](06_knn_svm.en.html) | Bank customers | Standardized SVM vs raw SVM (recall) | Fruit Fly |
| [07](07_model_evaluation.en.html) | 63,326 travel insurance records | Logistic regression vs "no claims for everyone" | Conditional |
| [08](08_midterm_review.en.html) | — | Midterm check: 35 textbook questions · 7 calculation problems | — |
| [09](09_regression.en.html) | 1,000 shopping mall customers · insurance | Linear vs KNN regression (extrapolation MAE) | Fruit Fly |
| [10](10_logistic_tree.en.html) | Bank customers · insurance · 6,819 bankrupt firms | 3 base features vs 6 engineered features (R²) | AbaBot |
| [11](11_deep_learning_timeseries.en.html) | Stock prices 2013–2019 | "Tomorrow = today" vs AR(10) (MAE) | Fruit Fly |
| [12](12_visualization.en.html) | Insurance · stock prices · international indicators | Median vs mean (MAE / RMSE) | Conditional |
| [13](13_robo_advisor.en.html) | Stock prices 2013–2019 | Buy and hold vs moving-average crossover (Amazon / Bitcoin) | Conditional |
| [14](14_security_quality.en.html) | Insurance · full raw data | Lightly grouped de-identification vs heavily grouped (number at risk) | AbaBot |
| [15](15_final_review.en.html) | — | Final check: 30 textbook questions · 6 calculation problems | — |

Showdown results: Fruit Fly 6 · AbaBot 3 · Conditional 3 · Draw 1. Split out so no one comes away thinking "just doubting always wins."

## Structure of each session page

3D headquarters tower → cover → hero → **For first-time readers — this page in 3 lines** → lab members → why this topic → steps ①②③ → **Dashboard at a glance** → showdown → summary → outro → knowledge index → ontology and bibliography package → footer.

In each step: one takeaway · why we use this method · **when the Assistant, who struggles with math notation, asks for you** (school math unit → table of formula pieces → try it with numbers) · in everyday terms | in data analysis · step dialogue · experiment · worked solution and limitations · using it at work · collapsed Python code · checkup quiz (step ③ includes one **AI judgment** question).

All screens have white backgrounds, and each page opens without external files (only fonts and 3D are loaded from a CDN).

## Practice notebooks and instructor guide

- **Per-session Colab notebooks** `notebooks/` — 13 total (01–07, 09–14). They recompute the experiment and showdown numbers on each page with the same data and the same seed (42), and the saved outputs are included. Each page's three-line summary box and code box has an "Open in Colab" link.
  Example: [Open notebook 01 in Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Instructor teaching guide** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — the run order for a 100-minute class, the 3-line summary of each session, the key points for each step, showdown setup, board lines, and where we differ from the raw data.

## Hands-on data analysis (standalone content)

Separate from the lecture sessions, this series lets you **run the fintech-data practice code yourself and read the results**.

| Part | Page | Code and data | Image prompt |
|---|---|---|---|
| #01 · Loading six public financial data code sets | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.en.html) | [`hands_on/01/`](hands_on/01/) — copies Revolution through Revolution6 under code names A–F; original, executed notebooks, data | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 is run by lab members split into two teams (Fruit Fly team: Fruit Fly Researcher, Sia, Haru, X2 / AbaBot team: AbaBot, Moa, X1, X3) through team presentations, individual presentations, visualization showdowns, and consultations, with the Doctor as referee. Each round has what the code does · data summary · run results · an AI judgment corner · a checkup quiz.

## Review feedback

- **Teaching-method skill review (principle-first teaching):** 13 AI judgment questions, how to read notation (Σ, e, φ, σ, R², etc.), added hand-calculation examples — `src/pages/_teaching.py`
- **Persona audit (persona-review):** fixed code example errors, fixed dashboard label overlaps, added runnable Colab notebooks and an instructor guide, and changed mobile (width 700px or less) and data-saver mode so the 3D tower loads only when the button is pressed

## Where we wrote differently from the raw data (main items)

| Session | Raw data | This series |
|---|---|---|
| 5·6·9·10 | Fish, wine, and sea bass practice data | The same process on fintech-data bank customer, insurance, and marketing data |
| 11 | yfinance PayPal stock prices (vary by run time) | Added Korean stock prices 2013–2019 from the repository + "tomorrow = today" baseline comparison |
| 7 | Insurance claim case "accuracy 77% → 97%" | On the same data, "no claims for everyone" scores 98.5%, so it is explained using recall and AUC |
| 7 | Bank churn ratio 99:1 | Actual 84:16 (8,500 : 1,627) |
| 3·4·5 | A question whose answer key differed from the explanation | Fixed in the Session 8 midterm check |
| Session number | Manuscript Sessions 8–13 | Sessions 9–14 of this series (midterm check inserted at Session 8) |

Details are in the "Where this differs from the source data" section of each page's footer. The finance sessions (11 and 13) and stock experiments are **for educational purposes only and are not investment advice.**

## Files

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Rebuild

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Adding cover images

Save the images from Genspark in the `incoming/` folder at the repository root with the names `cover_00.png` through `cover_15.png`, then:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Sources

- Ahn Sangsun (2024). Fundamentals of Fintech Data Analysis, lecture manuscripts for Sessions 1–13, v1.0–1.1 (NCS Fintech Data Analysis 2001010802_19v2).
- Practice data: fintech-data, Revolution through Revolution6, https://github.com/fintech-data

---

Written by Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · CEO, M-Robo Inc.

The names, settings, and artwork of the characters (the Doctor · the Assistant (Haru) · the Fruit Fly Researcher · AbaBot · Sia · Moa · X1–X3) are copyright Ahn Sangsun (individual) and may not be used without permission. Images: character pack (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer character pack).

---

<a id="zh"></a>

# 金融科技数据分析基础 — 研究室解读

![金融科技数据分析基础目录画面](assets/og_series.jpg)

> 金融科技公司的数据从哪里来，如何被整理，预测什么，又如何被保护？

本系列是将讲义「金融科技数据分析基础」第1~13课重新制作为**面向非专业读者的实验室解说页面**。在第8课(期中)和第15课(期末)插入总结与测验，**共15课**。博士 · 助手(Haru) · 果蝇研究员 · 算盘宝负责讲解，对决中实习生西娅·茉雅担任裁判，尚未公开的成员 X1·X2·X3 坐在观众席。

所有实验·对决·仪表板，都是将 **[fintech-data](https://github.com/fintech-data)的真实公开金融数据**复制到本仓库 `data/` 后计算的。

- **直接访问:** https://adminmrobo.github.io/fintech_data_analysis/index.zh.html

## 语言

本系列提供韩语原版及6种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为支持的语言，则会切换到该语言版本。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接访问 |
|---|---|---|
| 한국어 | `index.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 首页 — FinData 集团汝矣岛总部大楼 (3D)

虚构的金融科技企业 **FinData 集团(FinData Group)** 汝矣岛总部是**双子塔**。西楼有1~7层(第一部分)，东楼上层有9~14层(第二部分)和15层瞭望台，连接两栋楼的**第8层天桥休息室**进行期中检查。一门课对应一个部门，一个部门对应一层楼。

| 楼层 | 部门 | 页面 |
|---|---|---|
| 15F (东楼) | 瞭望台 · 期末检查 | 15 期末总结与测验 (第9~14课) |
| 14F | 信息保护·数据治理中心 | 14 数据安全与质量管理 |
| 13F | 智能投顾事业部 | 13 数据驱动的金融科技服务策划 |
| 12F | 数据可视化工作室 | 12 金融科技数据可视化 |
| 11F | 市场数据实验室 | 11 深度学习模型与时间序列数据分析 |
| 10F | 信用风险建模室 | 10 回归模型(2) — 逻辑回归·决策树·特征工程 |
| 9F | 保险定价团队 | 09 回归模型(1) |
| 8F (天桥) | 期中检查休息室 | 08 期中总结与测验 (第1~7课) |
| 7F | 模型验证室 | 07 数据分析模型的评估 |
| 6F | 客户流失分析团队 | 06 数据分析实践 — KNN·SVM·划分·标准化 |
| 5F | 数据预处理中心 | 05 分类模型(1) — Colab与预处理 |
| 4F | 分析工具支持室 | 04 数据分析概念的理解 |
| 3F | 数据策划室 | 03 数据分析的准备 — 收集计划 |
| 2F | 数据收集团队 | 02 金融科技数据收集技术 |
| 1F | 金融科技战略策划室 | 01 金融科技行业的理解与金融科技数据 |
| L | 大厅 · 服务台 | 目录 |

封面 16 张均为 16 位像素画。3D 使用 three.js(jsdelivr CDN)绘制。若无法加载，仅通过右侧指示牌也可以移动。公司·分公司设置为说明用虚构设定。

## 构成与对决

| 页面 | 实践数据 | 对决 | 结果 |
|---|---|---|---|
| [01](01_fintech_industry.zh.html) | 银行客户 10,127人 | 行为1列 vs 人口统计16列 (AUC) | 果蝇 |
| [02](02_data_collection.zh.html) | 保险1,338人 · 钓鱼1,353个 | 检查的600条 vs 标签错误947条 (召回率) | 果蝇 |
| [03](03_collection_plan.zh.html) | 贷款数据字典78列 · 股价 | 每月1次收集 vs 每天收集 (误差) | 算盘宝 |
| [04](04_analysis_concepts.zh.html) | 银行客户 | 按测试分数选出的 k=15 vs 训练分数99.8%的 k=1 | 果蝇 |
| [05](05_preprocessing.zh.html) | 银行客户 | 保留Unknown类别 vs 删除行 | 平局 |
| [06](06_knn_svm.zh.html) | 银行客户 | 标准化SVM vs 原样SVM (召回率) | 果蝇 |
| [07](07_model_evaluation.zh.html) | 旅行保险 63,326条 | 逻辑回归 vs “全部无理赔” | 有条件 |
| [08](08_midterm_review.zh.html) | — | 期中检查：教材35题 · 计算7题 | — |
| [09](09_regression.zh.html) | 购物网站1,000人 · 保险 | 线性 vs KNN回归 (外推MAE) | 果蝇 |
| [10](10_logistic_tree.zh.html) | 银行客户 · 保险 · 破产6,819家公司 | 基础特征3个 vs 构造特征6个 (R²) | 算盘宝 |
| [11](11_deep_learning_timeseries.zh.html) | 股价 2013~2019 | “明天 = 今天” vs AR(10) (MAE) | 果蝇 |
| [12](12_visualization.zh.html) | 保险 · 股价 · 国际指标 | 中位数 vs 平均值 (MAE / RMSE) | 有条件 |
| [13](13_robo_advisor.zh.html) | 股价 2013~2019 | 买入持有 vs 均线交叉 (亚马逊 / 比特币) | 有条件 |
| [14](14_security_quality.zh.html) | 保险 · 原始数据全部 | 细分去标识 vs 粗分去标识 (风险人数) | 算盘宝 |
| [15](15_final_review.zh.html) | — | 期末检查：教材30题 · 计算6题 | — |

对决结果为果蝇6 · 算盘宝3 · 有条件3 · 平局1，为避免“只要怀疑就赢”的误解而进行了区分。

## 各课次页面的结构

3D总部大楼 → 封面 → 英雄区 → **致初次来访者 — 本页用3行说明** → 实验室成员 → 为什么是这个主题 → 步骤①②③ → **一览仪表板** → 对决 → 总结 → 结语 → 知识索引 → 本体·文献包 → 页脚。

每个步骤包括：本步骤要带走的一件事 · 为什么用这种方法 · **助手(Haru)替不擅长数学公式的读者提问**(学校数学单元 → 公式片段表 → 用数字算一遍) · 用日常来比喻 | 在数据分析中 · 步骤对话 · 实验 · 解法与局限 · 工作中如何使用 · 折叠的Python代码 · 随堂测验(步骤③包含 **AI判断** 题1道)。

所有页面背景均为白色，各页面无需外部文件即可打开(仅字体·3D 使用 CDN)。

## 实践笔记本与讲师指南

- **各课次 Colab 笔记本** `notebooks/` — 共13个(01~07, 09~14)。用相同数据和相同种子(42)重新计算页面中的实验·对决数字，并保存了运行结果。各页面的3行摘要框与代码框中都有「在 Colab 中打开」链接。
  例：[在 Colab 中打开 01 笔记本](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **讲师授课指南** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 以100分钟为基准的授课流程、各课3行摘要·各步骤核心·对决设置·板书语句·与原始数据不同之处。

## 实际动手的数据分析篇 (独立内容)

与讲座课次分开，是**亲自运行 fintech-data 实践代码并阅读结果**的系列。

| 篇 | 页面 | 代码·数据 | 图像说明 |
|---|---|---|---|
| #01 · 导入6个公开金融数据代码 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.zh.html) | [`hands_on/01/`](hands_on/01/) — 以代码 A~F 名称复制 Revolution~Revolution6，原始·运行版笔记本·数据 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 中，实验室成员分为两个小组(果蝇小组：果蝇研究员·西娅·Haru·X2 / 算盘宝小组：算盘宝·茉雅·X1·X3)，以小组发表·个人发表·可视化对决·咨询的方式进行，博士担任裁判。每一轮都有代码做了什么 · 数据摘要 · 运行结果 · AI判断区 · 随堂测验。

## 审阅反映

- **教学法技能(先原理的教学法)审阅：** AI判断题13道、符号阅读方法(Σ·e·φ·σ·R² 等)、补充手算示例 — `src/pages/_teaching.py`
- **角色审计(persona-review)：** 修正代码示例错误、修正仪表板标签重叠、新增可运行的 Colab 笔记本·讲师指南、在手机(宽度700px以下)·省流模式下改为仅在点击按钮时加载3D大楼

## 与原始数据不同之处 (主要项目)

| 课次 | 原始数据 | 本系列 |
|---|---|---|
| 5·6·9·10 | 鱼·葡萄酒·鲈鱼实践数据 | 用 fintech-data 银行客户·保险·营销数据走同一过程 |
| 11 | yfinance PayPal 股价(每次运行结果不同) | 仓库内股价 2013~2019 + 新增“明天 = 今天”基准比较 |
| 7 | 保险理赔案例 “准确率 77% → 97%” | 同一数据中“全部无理赔”即为98.5%，因此用召回率·AUC说明 |
| 7 | 银行流失比例 99:1 | 实际为 84:16 (8,500 : 1,627) |
| 3·4·5 | 练习题答案标示与解说不一致的题目 | 在第8课期中检查中已更正 |
| 课次编号 | 讲义第8~13课 | 本系列第9~14课 (第8课插入期中检查) |

详细内容请见各页页脚的“与原始数据不同之处”。金融相关课次(11·13)和股价实验**仅用于教学，不构成投资建议。**

## 文件

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 重新构建

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 放入封面图画

将从 Genspark 获得的图画保存到仓库根目录的 `incoming/` 文件夹，命名为 `cover_00.png` ~ `cover_15.png`，然后：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出处

- 安尚善 (2024). 金融科技数据分析基础 第1~13课讲义 v1.0~1.1 (NCS 金融科技数据分析 2001010802_19v2).
- 实践数据: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

作者 · 安尚善 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo 公司 CEO

角色(博士 · 助手(Haru) · 果蝇研究员 · 算盘宝 · 西娅 · 茉雅 · X1~X3)的名称·设定·图画著作权归安尚善(个人)所有，未经许可不得使用。图画：角色包 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 角色包)。

---

<a id="ja"></a>

# フィンテックデータ分析基礎 — 研究室解説

![フィンテックデータ分析の基礎 目次の画面](assets/og_series.jpg)

> フィンテック企業のデータはどこから来て、どう磨かれ、何を当て、どう守られるのか？

講義原稿『フィンテックデータ分析の基礎』1〜13回目を、**非専門の読者向けの研究室解説ページ**として作り直したシリーズです。8回目（中間）と15回目（期末）に要約とクイズを挟み、**全15回**です。博士・助手（ハル）・ショウジョウバエ研究員・算盤ボットが進行し、対決ではインターンのシアとモアが審判を、まだ公開されていない仲間X1・X2・X3が観客席を担当します。

すべての実験・対決・ダッシュボードは、**[fintech-data](https://github.com/fintech-data)の実際の公開金融データ**を、このリポジトリの`data/`にコピーして計算しています。

- **すぐ見る：** https://adminmrobo.github.io/fintech_data_analysis/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語ですぐ開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 最初の画面 — ピンデータグループ 汝矣島本社タワー（3D）

架空のフィンテック企業**ピンデータグループ（FinData Group）**の汝矣島本社は**双子のタワー**です。西館に1〜7階（第1部）、東館の高層部に9〜14階（第2部）と15階の展望台があり、二つの棟を結ぶ**8階のスカイブリッジラウンジ**で中間点検を行います。一つの回が一つの部署、一つの部署が一つのフロアです。

| 階 | 部署 | ページ |
|---|---|---|
| 15F（東館） | 展望台・期末点検 | 15 期末のまとめとクイズ（9〜14回目） |
| 14F | 情報保護・データガバナンスセンター | 14 データセキュリティと品質管理 |
| 13F | ロボアドバイザー事業部 | 13 データ基盤のフィンテックサービス企画 |
| 12F | データ可視化スタジオ | 12 フィンテックデータの可視化 |
| 11F | マーケットデータラボ | 11 深層学習モデルと時系列データ分析 |
| 10F | 信用リスクモデリング室 | 10 回帰モデル(2) — ロジスティック・決定木・特徴量エンジニアリング |
| 9F | 保険価格算定チーム | 09 回帰モデル(1) |
| 8F（スカイブリッジ） | 中間点検ラウンジ | 08 中間のまとめとクイズ（1〜7回目） |
| 7F | モデル検証室 | 07 データ分析モデルの評価 |
| 6F | 顧客離脱分析チーム | 06 データ分析実習 — KNN・SVM・分割・標準化 |
| 5F | データ前処理センター | 05 分類モデル(1) — Colabと前処理 |
| 4F | 分析ツール支援室 | 04 データ分析の概念の理解 |
| 3F | データ企画室 | 03 データ分析の準備 — 収集計画 |
| 2F | データ収集チーム | 02 フィンテックデータの収集技術 |
| 1F | フィンテック戦略企画室 | 01 フィンテック産業の理解とフィンテックデータ |
| L | ロビー・案内デスク | 目次 |

表紙の16枚はすべて16ビットのドット絵です。3Dはthree.js（jsdelivr CDN）で描画します。読み込めない場合は、右側の案内板だけで移動できます。会社・支社の設定は説明用の架空の設定です。

## 構成と対決

| ページ | 実習データ | 対決 | 結果 |
|---|---|---|---|
| [01](01_fintech_industry.ja.html) | 銀行の顧客10,127人 | 行動1列 vs 人口統計16列（AUC） | ショウジョウバエ |
| [02](02_data_collection.ja.html) | 保険1,338人 · フィッシング1,353件 | 点検した600件 vs ラベル誤り947件（再現率） | ショウジョウバエ |
| [03](03_collection_plan.ja.html) | ローンデータ辞書78列 · 株価 | 月1回の収集 vs 毎日の収集（誤差） | アバボット |
| [04](04_analysis_concepts.ja.html) | 銀行の顧客 | テストの点数で選んだk=15 vs 学習の点数99.8%のk=1 | ショウジョウバエ |
| [05](05_preprocessing.ja.html) | 銀行の顧客 | Unknownのカテゴリを残す vs 行を削除 | 引き分け |
| [06](06_knn_svm.ja.html) | 銀行の顧客 | 標準化したSVM vs そのままのSVM（再現率） | ショウジョウバエ |
| [07](07_model_evaluation.ja.html) | 旅行者保険63,326件 | ロジスティック vs「全員請求なし」 | 条件付き |
| [08](08_midterm_review.ja.html) | — | 中間点検：教材35問 · 計算7問 | — |
| [09](09_regression.ja.html) | ショッピングモール1,000人 · 保険 | 線形 vs KNN回帰（外挿MAE） | ショウジョウバエ |
| [10](10_logistic_tree.ja.html) | 銀行の顧客 · 保険 · 倒産6,819社 | 基本特徴量3個 vs 作った特徴量6個（R²） | アバボット |
| [11](11_deep_learning_timeseries.ja.html) | 株価 2013〜2019 | 「明日 = 今日」 vs AR(10)（MAE） | ショウジョウバエ |
| [12](12_visualization.ja.html) | 保険 · 株価 · 国際指標 | 中央値 vs 平均（MAE / RMSE） | 条件付き |
| [13](13_robo_advisor.ja.html) | 株価 2013〜2019 | 買って保有 vs 移動平均のクロス（Amazon / ビットコイン） | 条件付き |
| [14](14_security_quality.ja.html) | 保険 · 元データ全体 | まとめが少ない非識別化 vs 大きくまとめた非識別化（危険人数） | アバボット |
| [15](15_final_review.ja.html) | — | 期末点検：教材30問 · 計算6問 | — |

対決の結果は ショウジョウバエ6 · 算盤ボット3 · 条件付き3 · 引き分け1 で、「疑うだけなら勝つ」という誤解が生まれないよう分けました。

## 各回ページの構成

3D本社タワー → 表紙 → ヒーロー → **初めての方へ — このページを3行で** → 研究室のメンバー → なぜこのテーマか → 段階 ①②③ → **一目で見るダッシュボード** → 対決 → まとめ → アウトロ → 知識索引 → オントロジー・書誌パッケージ → フッター。

段階ごとに：この段階で持ち帰る一つのこと · なぜこの方法を使うのか · **数式が苦手な助手が代わりに質問します**（学校の数学の単元 → 式の部品の表 → 数字で一度やってみる） · 日常でいえば | データ分析では · 段階の会話 · 実験 · 解き方と限界 · 業務で使うとき · 折りたたんだPythonコード · 確認クイズ（段階③には**AIの判断**問題1問）。

画面はすべて白背景で、各ページは外部ファイルなしで開きます（フォントと3Dだけ CDN）。

## 実習ノートブックと講師用ガイド

- **回ごとのColabノートブック** `notebooks/` — 13個（01〜07、09〜14）。ページの実験・対決の数字を同じデータ・同じシード（42）で計算し直せ、実行結果まで保存されています。各ページの3行要約ボックスとコードボックスに「Colabで開く」リンクがあります。
  例：[01 ノートブックをColabで開く](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **講師用の進行ガイド** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100分基準の進行順、回ごとの3行要約・段階ごとの要点・対決の設定・板書の文・元データと違う箇所。

## 実際にやってみるデータ分析編（独立コンテンツ）

講義の回とは別に、fintech-data の実習コードを**自分で動かし、結果を読む**シリーズです。

| 編 | ページ | コード・データ | 画像の指示文 |
|---|---|---|---|
| #01 · 公開金融データのコード6個を読み込む | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ja.html) | [`hands_on/01/`](hands_on/01/) — Revolution〜Revolution6をコードA〜Fの名前でコピー、原本・実行版ノートブック・データ | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01は、研究室のメンバーが二つのチーム（ショウジョウバエチーム：ショウジョウバエ研究員・シア・ハル・X2 ／ 算盤ボットチーム：算盤ボット・モア・X1・X3）に分かれ、グループ発表・個人発表・可視化対決・相談で進め、博士が審判を務めます。ラウンドごとに、コードがすること・データの要約・実行結果・AI判断コーナー・確認クイズがあります。

## レビュー反映

- **教育法スキル（原理先行の教育法）レビュー：** AI判断問題13問、記号の読み方（Σ・e・φ・σ・R²など）、手計算の例の補強 — `src/pages/_teaching.py`
- **ペルソナ監査（persona-review）：** コード例の誤りを修正、ダッシュボードのラベルの重なりを修正、実行可能なColabノートブック・講師用ガイドを追加、スマートフォン（幅700px以下）・データ節約モードでは3Dタワーをボタンを押したときだけ読み込むよう変更

## 元データと違えて書いた箇所（主な項目）

| 回 | 元データ | このシリーズ |
|---|---|---|
| 5·6·9·10 | 魚・ワイン・スズキの実習データ | fintech-dataの銀行顧客・保険・マーケティングデータで同じ過程 |
| 11 | yfinanceのPayPal株価（実行時点ごとに変わる） | リポジトリ内の株価 2013〜2019 + 「明日 = 今日」を基準比較に追加 |
| 7 | 保険請求の事例「正解率 77% → 97%」 | 同じデータで「全員請求なし」が98.5%のため、再現率・AUCで説明 |
| 7 | 銀行の離脱比率 99:1 | 実際は 84:16（8,500 : 1,627） |
| 3·4·5 | 問題演習の正解表示が解説と異なる問題 | 8回目の中間点検で修正 |
| 回番号 | 原稿 8〜13回目 | このシリーズ 9〜14回目（8回目に中間点検） |

詳細は各ページのフッターの「元データと違えて書いた箇所」にあります。金融の回（11・13）と株価の実験は**教育用であり、投資助言ではありません。**

## ファイル

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 再ビルドする

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 表紙の絵を入れる

Gensparkで受け取った絵をリポジトリのルートにある`incoming/`フォルダに`cover_00.png`〜`cover_15.png`の名前で入れて：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出典

- 安相善（2024）．フィンテックデータ分析の基礎 1〜13回目の講義原稿 v1.0〜1.1（NCSフィンテックデータ分析 2001010802_19v2）．
- 実習データ：fintech-data、Revolution〜Revolution6、https://github.com/fintech-data

---

文・安相善（[www.ahnboat.xyz](https://www.ahnboat.xyz)）・(株)M-Robo 代表

キャラクター（博士・助手（ハル）・ショウジョウバエ研究員・算盤ボット・シア・モア・X1〜X3）の名前・設定・絵の著作権は安相善（個人）にあり、許可なく使用できません。絵：キャラクターパック（fruitfly-lab-expressions @ 86d04ac、ahnboat_lab_explainer キャラクターパック）。

---

<a id="uz"></a>

# Fintech maʼlumot tahlili asoslari — tadqiqot laboratoriyasi sharhi

![Fintech ma'lumot tahlili asoslari mundarija ekrani](assets/og_series.jpg)

> Fintech kompaniyasining ma'lumoti qayerdan keladi, qanday tozalanadi, nimani bashorat qiladi va qanday himoyalanadi?

Bu seriya "Fintech ma'lumot tahlili asoslari" 1–13-dars matni asosida **noekspertlar uchun tadqiqot laboratoriyasi sharhi sahifalari** sifatida qayta yaratilgan. 8-dars (oraliq) va 15-dars (yakuniy) da xulosa va test qo'shilgan, shuning uchun jami **15 dars**. Doktor · yordamchi (Haru) · meva pashshasi tadqiqotchisi · AbaBot olib boradi; bellashuvda stajyor Sia va Moa hakam, hali ochilmagan oila a'zolari X1, X2, X3 tomoshabin o'rnida.

Barcha tajriba, bellashuv va boshqaruv paneli **[fintech-data](https://github.com/fintech-data) dagi haqiqiy ochiq moliyaviy ma'lumot** bilan hisoblangan va bu repozitoriyning `data/` papkasiga nusxalangan.

- **Bu yerdan koʻring:** https://adminmrobo.github.io/fintech_data_analysis/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi nusxada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bu yerdan koʻring |
|---|---|---|
| 한국어 | `index.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Birinchi ekran — FinData Group Yeouido bosh ofis minorasi (3D)

Xayoliy fintech kompaniyasi **FinData Group (FinData Group)** Yeouido bosh ofisi **egizak minoralar**dan iborat. Gʻarbiy minorada 1–7-qavatlar (1-qism), sharqiy minoraning yuqori qismida 9–14-qavatlar (2-qism) va 15-qavatdagi kuzatuv maydoni bor; ikki binoni bogʻlovchi **8-qavatdagi osma koridor lounge**da oraliq nazorat oʻtkaziladi. Bir dars — bitta boʻlim, bitta boʻlim — bitta qavat.

| Qavat | Boʻlim | Sahifa |
|---|---|---|
| 15-qavat (sharqiy minora) | Kuzatuv maydoni · yakuniy takrorlash | 15 Yakuniy xulosa va test (9–14-darslar) |
| 14F | Axborot xavfsizligi va ma’lumot boshqaruvi markazi | 14 Ma'lumot xavfsizligi va sifatini boshqarish |
| 13F | Robo-maslahatchi bo‘limi | 13 Ma'lumotga asoslangan fintech xizmatini rejalashtirish |
| 12F | Ma'lumot vizualizatsiyasi studiyasi | 12 Fintech ma'lumotlarini vizualizatsiya qilish |
| 11F | Bozor ma’lumotlari laboratoriyasi | 11 Chuqur oʻqitish modellari va vaqt qatorlari tahlili |
| 10F | Kredit riskini modellashtirish xonasi | 10 Regressiya modellari (2) — logistik, qaror daraxti, xususiyat muhandisligi |
| 9F | Sugʻurta narxlash jamoasi | 09 Regressiya modellari (1) |
| 8-qavat (osma koridor) | Oraliq nazorat lounge'i | 08 Oraliq xulosa va test (1–7-darslar) |
| 7F | Model tekshiruv xonasi | 07 Ma'lumot tahlili modellarini baholash |
| 6F | Mijoz ketishini tahlil qilish jamoasi | 06 Ma'lumot tahlili amaliyoti — KNN·SVM·bo'lish·standartlashtirish |
| 5F | Ma'lumotni oldindan ishlash markazi | 05 Tasniflash modellari (1) — Colab va qayta ishlash |
| 4F | Tahlil vositalari xizmati | 04 Ma'lumot tahlili tushunchalarini tushunish |
| 3F | Ma'lumotlar rejalashtirish xonasi | 03 Ma'lumot tahlilига tayyorgarlik — yigʻish rejasi |
| 2F | Ma'lumot yigʻish jamoasi | 02 Fintech ma'lumotlarini yigʻish texnologiyasi |
| 1F | Fintech strategik rejalashtirish xonasi | 01 Fintech sanoatini tushunish va fintech ma'lumoti |
| L | Lobbi · axborot stoli | Mundarija |

Muqovaning 16 ta rasmi barchasi 16 bitli piksel sanʼatida. 3D tasvirni three.js (jsdelivr CDN) chizadi. Yuklanmasa, oʻng tomondagi yoʻriqnoma bilan ham yurish mumkin. Kompaniya va filial sozlamalari tushuntirish uchun oʻylab topilgan.

## Tuzilma va bellashuv

| Sahifa | Amaliy ma'lumot | Bellashuv | Natija |
|---|---|---|---|
| [01](01_fintech_industry.uz.html) | Bank mijozlari 10 127 kishi | Xatti-harakat 1 ustun va demografiya 16 ustun (AUC) | Pashsha |
| [02](02_data_collection.uz.html) | Sug'urta 1 338 kishi · fishing 1 353 ta | Tekshirilgan 600 ta va yorliq xatosi 947 ta (qamrov) | Pashsha |
| [03](03_collection_plan.uz.html) | Kredit ma'lumoti lugʻati 78 ustun · aksiya narxi | Oyiga 1 marta yigʻish va har kuni yigʻish (xato) | AbaBot |
| [04](04_analysis_concepts.uz.html) | Bank mijozi | Test ballari bo'yicha tanlangan k=15 va o'quv ballari 99.8% bo'lgan k=1 | Pashsha |
| [05](05_preprocessing.uz.html) | Bank mijozi | Unknown toifasini saqlash va qatorlarni o'chirish | Durrang |
| [06](06_knn_svm.uz.html) | Bank mijozi | Standartlashtirilgan SVM va standartlashtirilmagan SVM (qamrov) | Pashsha |
| [07](07_model_evaluation.uz.html) | Sayohat sug'urtasi 63 326 ta | Logistik va "hech kim da'vo qilmaydi" taqqoslash | Shartli |
| [08](08_midterm_review.uz.html) | — | Oraliq nazorat: darslik 35 savol · hisob 7 masala | — |
| [09](09_regression.uz.html) | Onlayn do'kon 1 000 kishi · sug'urta | Chiziqli va KNN regressiya (ekstrapolyatsiya MAE) | Pashsha |
| [10](10_logistic_tree.uz.html) | Bank mijozlari · sug'urta · bankrotlik 6 819 ta kompaniya | Asosiy 3 xususiyat va yaratilgan 6 xususiyat (R²) | AbaBot |
| [11](11_deep_learning_timeseries.uz.html) | Aksiya narxi 2013–2019 | "Ertaga = bugun" va AR(10) (MAE) | Pashsha |
| [12](12_visualization.uz.html) | Sugʻurta · aksiya narxi · xalqaro koʻrsatkichlar | Mediana va oʻrtacha (MAE / RMSE) | Shartli |
| [13](13_robo_advisor.uz.html) | Aksiya narxi 2013–2019 | Ushlab turish va harakatlanuvchi oʻrtacha kesishmasi (Amazon / Bitcoin) | Shartli |
| [14](14_security_quality.uz.html) | Sugʻurta · barcha asl ma'lumotlar | Kam guruhlangan va koʻp guruhlangan shaxssizlantirish (xavfli shaxslar soni) | AbaBot |
| [15](15_final_review.uz.html) | — | Yakuniy nazorat: darslik 30 savol · hisob 6 masala | — |

Bellashuv natijasi: meva pashshasi 6 · AbaBot 3 · shartli 3 · durang 1 — "faqat shubhalansangiz yutasiz" degan tushuncha paydo bo'lmasligi uchun ajratilgan.

## Har bir dars sahifasining tuzilmasi

3D bosh ofis minorasi → muqova → kirish → **Yangi kelganlarga — bu sahifani 3 qatorda** → laboratoriya a'zolari → nega bu mavzu → bosqichlar ①②③ → **bir qarashda boshqaruv paneli** → bellashuv → xulosa → xayrlashuv → bilimlar indeksi → ontologiya·bibliografiya toʻplami → pastki qism.

Har bir bosqichda: bu bosqichdan bitta narsa · nega bu usul · **matematik formulalardan qiynaladigan yordamchi nima deb soʻraydi** (maktab matematikasi → formula boʻlaklari jadvali → raqamlar bilan bir marta hisoblash) · kundalik hayotda | ma'lumot tahlilida · bosqich suhbati · tajriba · yechim va cheklovlar · ishda qoʻllash · yopiq Python kodi · tekshiruv testi (③ bosqichida **AI hukmi** savoli bor).

Barcha ekranlar oq fonda, har bir sahifa tashqi fayllarsiz ochiladi (faqat shrift va 3D CDN orqali).

## Amaliy noutbuklar va oʻqituvchi qoʻllanmasi

- **Darsma-dars Colab daftarlari** `notebooks/` — 13 ta (01–07, 09–14). Sahifadagi tajriba va bellashuv raqamlari bir xil ma'lumot va bir xil seed (42) bilan qayta hisoblanadi, ijro natijalari ham saqlangan. Har bir sahifadagi 3 qatorli xulosa va kod qutisida "Colab'da ochish" havolasi bor.
  Masalan: [01 noutbuk Colabda ochish](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Oʻqituvchi uchun dars rejasi** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100 daqiqalik tartib, har bir dars uchun 3 qatorli xulosa, bosqich asosiy jumlalari, bellashuv sozlamasi, taxtaga yoziladigan jumlalar, asl ma'lumotdan farq qilgan joylar.

## Haqiqiy ma'lumot tahlili amaliyoti (mustaqil kontent)

Dars boʻlimlaridan alohida, fintech-data amaliy kodlarini **oʻzingiz ishga tushirib, natijasini oʻqish** seriyasi.

| Qism | Sahifa | Kod · ma'lumot | Rasm koʻrsatmasi |
|---|---|---|---|
| #01 · Ochiq moliyaviy ma'lumot kodlarini yuklash (6 ta) | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.uz.html) | [`hands_on/01/`](hands_on/01/) — Revolution–Revolution6 ni A–F kod nomlari bilan nusxalash, asl nusxa, ishga tushirilgan noutbuk va ma'lumot | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 laboratoriya a'zolari ikki jamoaga boʻlinib (Pashsha jamoasi: Meva pashshasi tadqiqotchisi · Sia · Haru · X2 / AbaBot jamoasi: AbaBot · Moa · X1 · X3) guruh taqdimoti, yakka taqdimot, vizualizatsiya bellashuvi va maslahat bilan oʻtadi, Doktor hakamlik qiladi. Har bir raundda kod nima qilishi · ma'lumot xulosasi · ishga tushirish natijasi · AI hukmi burchagi · tekshiruv testi bor.

## Sharhlar natijasi

- **Oʻqitish usuli (avval tamoyil) sharhi:** AI hukmi savollari 13 ta, belgilarni oʻqish (Σ·e·φ·σ·R² va boshqalar), qoʻl hisobi misollari kuchaytirildi — `src/pages/_teaching.py`
- **Persona auditi (persona-review):** kod misollaridagi xatolar tuzatildi, boshqaruv panelidagi yorliqlar ustma-ust tushishi tuzatildi, ishlaydigan Colab noutbuk va oʻqituvchi qoʻllanmasi qoʻshildi, mobil (kengligi 700px va pastda) va ma'lumot tejash rejimida 3D minora faqat tugma bosilganda yuklanadi

## Asl ma'lumotdan farq qilgan joylar (asosiy bandlar)

| Dars | Asl ma'lumot | Bu seriya |
|---|---|---|
| 5·6·9·10 | Baliq·sharob·bass amaliy ma'lumoti | fintech-data bank mijozlari·sugʻurta·marketing ma'lumoti bilan xuddi shu jarayon |
| 11 | yfinance PayPal aksiya narxi (har ishga tushirishda oʻzgaradi) | Repodagi 2013–2019 yillar aksiyasi + "ertaga = bugun" asosidagi taqqoslash qo'shildi |
| 7 | Sug'urta da'vosi misoli "aniqlik 77% → 97%" | Bir xil ma'lumotda "hech kim da'vo qilmaydi" 98.5% bo'lgani uchun eslatma va AUC bilan tushuntirildi |
| 7 | Bank ketish nisbati 99:1 | Haqiqiy 84:16 (8 500 : 1 627) |
| 3·4·5 | Test savoli javob belgisi izohdan farq qiladigan savol | 8-darsdagi oraliq nazoratda tuzatildi |
| Dars raqami | Matn 8–13-darslar | Bu seriya 9–14-darslar (8-darsga oraliq nazorat) |

Batafsil ma'lumot har bir sahifa pastidagi "asl ma'lumotdan farqli joylar"da. Moliyaviy darslar (11 va 13) va aksiya tajribalari **o'quv maqsadida, investitsiya bo'yicha maslahat emas.**

## Fayllar

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Qayta yigʻish

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Muqova rasmini qoʻshish

Genspark'dan olingan rasmlarni repozitoriy ildizidagi `incoming/` papkasiga `cover_00.png` ~ `cover_15.png` nomlari bilan joylang va:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Manba

- Ahn Sangsun (2024). Fintech ma'lumot tahlili asoslari, 1–13-dars matni v1.0–1.1 (NCS Fintech ma'lumot tahlili 2001010802_19v2).
- Amaliy ma'lumot: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Matn · Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo kompaniyasi rahbari

Qahramonlar (Doktor · yordamchi (Haru) · Meva pashshasi tadqiqotchisi · AbaBot · Sia · Moa · X1–X3) nomlari, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga (shaxsan) tegishli, ruxsatsiz ishlatib boʻlmaydi. Rasmlar: qahramon paketi (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer qahramon paketi).

---

<a id="ru"></a>

# Основы анализа финтех-данных — комментарии лаборатории

![Оглавление серии Основы анализа финтех-данных](assets/og_series.jpg)

> Откуда берутся данные финтех-компании, как их очищают, что они предсказывают и как их защищают?

Эта серия переписывает конспект «Основы анализа финтех-данных», раунды 1–13, в **лабораторный разбор для читателей без технического образования**. Вставлены итоговые резюме и тесты на раунде 8 (промежуточный) и раунде 15 (итоговый) — **всего 15 раундов**. Ведут Доктор, ассистент (Хару), Исследователь-дрозофила и АбаБот; в поединках стажёры Сия и Моа судят, а ещё не раскрытые сотрудники X1, X2 и X3 сидят в зале.

Все эксперименты, поединки и панели посчитаны на **реальных открытых финансовых данных [fintech-data](https://github.com/fintech-data)**, скопированных в папку `data/` этого репозитория.

- **Открыть сразу:** https://adminmrobo.github.io/fintech_data_analysis/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Как выбрать: в меню вверху страницы — поле выбора языка 🌐, или нижний правый баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте в конец адреса, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Первый экран — головной офис группы FinData в Ёидо (3D)

Головной офис вымышленной финтех-компании **FinData Group** в Ёидо — **башни-близнецы**. В западном корпусе этажи 1–7 (часть 1), в восточном корпусе высокие этажи 9–14 (часть 2) и смотровая площадка на 15 этаже, а на 8 этаже, в **скайбридж-лаундже**, соединяющем корпуса, проходит промежуточная проверка. Один раунд — один отдел, один отдел — один этаж.

| Этаж | Отдел | Стр. |
|---|---|---|
| 15F (восточный корпус) | Смотровая площадка · итоговая проверка | 15 Итоговое резюме и тест (раунды 9–14) |
| 14F | Центр информационной безопасности и управления данными | 14 Безопасность и управление качеством данных |
| 13F | Подразделение робо-советников | 13 Проектирование финтех-сервисов на основе данных |
| 12F | Студия визуализации данных | 12 Визуализация финтех-данных |
| 11F | Лаборатория рыночных данных | 11 Модели глубокого обучения и анализ временных рядов |
| 10F | Лаборатория моделирования кредитного риска | 10 Модели регрессии (2) — логистическая, деревья решений, инжиниринг признаков |
| 9F | Отдел ценообразования страхования | 09 Модели регрессии (1) |
| 8F (скайбридж) | Зал промежуточной проверки | 08 Промежуточное резюме и тест (раунды 1–7) |
| 7F | Зал проверки моделей | 07 Оценка моделей анализа данных |
| 6F | Отдел анализа оттока клиентов | 06 Практика анализа данных — KNN, SVM, разбиение, стандартизация |
| 5F | Центр предобработки данных | 05 Модели классификации (1) — Colab и предобработка |
| 4F | Отдел поддержки аналитических инструментов | 04 Понятия анализа данных |
| 3F | Отдел планирования данных | 03 Подготовка к анализу — план сбора |
| 2F | Команда сбора данных | 02 Технологии сбора финтех-данных |
| 1F | Отдел стратегического планирования финтеха | 01 Понимание финтех-индустрии и финтех-данных |
| L | Холл · стойка информации | Оглавление |

Все 16 обложек — пиксель-арт 16-бит. 3D рисуется через three.js (CDN jsdelivr). Если его не удалось загрузить, переходить можно и по указателю справа. Настройки компании и филиалов — вымышленные, для пояснения.

## Состав и поединки

| Стр. | Учебные данные | Поединки | Результаты |
|---|---|---|---|
| [01](01_fintech_industry.ru.html) | 10 127 клиентов банка | Поведение 1 столбец против демографии 16 столбцов (AUC) | Дрозофила |
| [02](02_data_collection.ru.html) | Страхование 1 338 человек · фишинг 1 353 записи | Проверено 600 записей против 947 ошибок меток (полнота) | Дрозофила |
| [03](03_collection_plan.ru.html) | 78 столбцов данных о кредитах · цены акций | Сбор раз в месяц против ежедневного (погрешность) | АбаБот |
| [04](04_analysis_concepts.ru.html) | Клиенты банка | k=15 по баллу на контроле против 99,8% на обучении при k=1 | Дрозофила |
| [05](05_preprocessing.ru.html) | Клиенты банка | Сохранить категорию Unknown против удаления строк | Ничья |
| [06](06_knn_svm.ru.html) | Клиенты банка | SVM со стандартизацией против без неё (полнота) | Дрозофила |
| [07](07_model_evaluation.ru.html) | 63 326 случаев страхования путешествий | Логистическая регрессия против «никто не обращается» | Условно |
| [08](08_midterm_review.ru.html) | — | Промежуточная проверка: 35 вопросов из учебника · 7 расчётных задач | — |
| [09](09_regression.ru.html) | 1 000 клиентов магазина · страхование | Линейная против KNN-регрессии (экстраполяция MAE) | Дрозофила |
| [10](10_logistic_tree.ru.html) | Клиенты банка · страхование · дефолт 6 819 компаний | 3 базовых признака против 6 созданных (R²) | АбаБот |
| [11](11_deep_learning_timeseries.ru.html) | Цены акций 2013–2019 | «Завтра = сегодня» против AR(10) (MAE) | Дрозофила |
| [12](12_visualization.ru.html) | Страхование · цены акций · международные показатели | Медиана против среднего (MAE / RMSE) | Условно |
| [13](13_robo_advisor.ru.html) | Цены акций 2013–2019 | Купить и держать против пересечения скользящих средних (Amazon / биткоин) | Условно |
| [14](14_security_quality.ru.html) | Страхование · полный исходный набор | Слабое обезличивание против сильного (количество людей под риском) | АбаБот |
| [15](15_final_review.ru.html) | — | Итоговая проверка: 30 вопросов из учебника · 6 расчётных задач | — |

Итоги поединков: дрозофила 6 · АбаБот 3 · условно 3 · ничья 1. Чтобы не возникало вывода «достаточно сомневаться, чтобы выиграть», результаты разделены по критериям.

## Структура страниц раундов

3D-головной офис → обложка → герой → **Для тех, кто пришёл впервые — эта страница в 3 строках** → команда лаборатории → почему эта тема → этапы ①②③ → **Панель одним взглядом** → поединок → итоги → заключение → индекс знаний → пакет онтологии и библиографии → нижний колонтитул.

На каждом этапе: главная мысль этапа · почему выбран этот метод · **ассистент, который не любит математические формулы, задаёт вопросы за вас** (школьный раздел математики → таблица частей формулы → разобрать на числах) · в быту это · в анализе данных · беседа этапа · эксперимент · разбор и ограничения · как применить на работе · свёрнутый код на Python · вопросы для проверки (на этапе ③ — один вопрос **Суждение ИИ**).

Все экраны на белом фоне, каждая страница открывается без внешних файлов (CDN только для шрифтов и 3D).

## Практические ноутбуки и руководство для преподавателя

- **Ноутбуки Colab по раундам** `notebooks/` — 13 шт. (01–07, 09–14). Они пересчитывают цифры экспериментов и поединков на страницах на тех же данных и с тем же seed (42), сохранённые результаты выполнения тоже есть. В поле «3 строки» и в блоках кода на каждой странице есть ссылка «Открыть в Colab».
  Пример: [Открыть ноутбук 01 в Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Руководство для ведущего** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — порядок проведения на 100 минут, 3 строки и ключевые этапы по раундам, настройки поединков, фразы для доски, что записано иначе, чем в исходных данных.

## Практика анализа данных своими руками (отдельный материал)

Отдельная серия, не связанная с раундами курса: вы **сами запускаете** код практики fintech-data и **читаете результат**.

| Часть | Страница | Код · данные | Описание изображения |
|---|---|---|---|
| #01 · Загрузка 6 открытых финансовых наборов данных | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ru.html) | [`hands_on/01/`](hands_on/01/) — скопировать Revolution–Revolution6 под именами код A–F, оригиналы, исполняемый ноутбук, данные | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 проходит так: сотрудники лаборатории делятся на две команды (команда дрозофилы: Исследователь-дрозофила · Сия · Хару · X2 / команда АбаБота: АбаБот · Моа · X1 · X3), проводят групповые и индивидуальные выступления, визуальный поединок и консультации, а Доктор судит. В каждом раунде есть: что делает код · сводка данных · результат выполнения · угол суждения ИИ · вопросы для проверки.

## Учтённые замечания

- **Проверка по методике обучения (сначала принцип):** 13 вопросов «Суждение ИИ», разбор чтения обозначений (Σ, e, φ, σ, R² и т. д.), добавлены расчёты вручную — `src/pages/_teaching.py`
- **Аудит персонажей (persona-review):** исправлены ошибки в примерах кода, исправлено наложение подписей на панелях, добавлены работающие ноутбуки Colab и руководство для преподавателя; на телефоне (ширина ≤ 700px) и в режиме экономии трафика 3D-башня загружается только по нажатию кнопки

## Где записано иначе, чем в исходных данных (основное)

| Раунд | Исходные данные | Эта серия |
|---|---|---|
| 5·6·9·10 | Учебные данные с рыбой, вином и окунем | Тот же ход работы на данных fintech-data: банк, страхование, маркетинг |
| 11 | Цены PayPal через yfinance (меняются при каждом запуске) | Цены 2013–2019 из репозитория + добавлено сравнение с «завтра = сегодня» |
| 7 | Пример страховых выплат «точность 77% → 97%» | На тех же данных «никто не обращается» даёт 98,5%, поэтому объяснено через полноту и AUC |
| 7 | Доля ухода клиентов банка 99:1 | Фактически 84:16 (8 500 : 1 627) |
| 3·4·5 | Вопрос, где отмеченный правильный ответ в тесте не совпадает с разбором | Исправлено на промежуточной проверке раунда 8 |
| Номер раунда | Раунды 8–13 конспекта | Раунды 9–14 этой серии (промежуточная проверка на раунде 8) |

Подробности — в блоке «Где записано иначе, чем в исходных данных» внизу каждой страницы. Финансовые раунды (11 и 13) и эксперименты с ценами акций **носят учебный характер и не являются инвестиционной консультацией.**

## Файлы

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Пересобрать

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Добавить изображения обложек

Поместите изображения, полученные от Genspark, в папку `incoming/` в корне репозитория под именами `cover_00.png` … `cover_15.png`, затем:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Источник

- Ан Сансон (2024). Основы анализа финтех-данных, конспекты лекций раундов 1–13, v1.0–1.1 (NCS финтех-анализ данных 2001010802_19v2).
- Учебные данные: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Текст · Ан Сансон ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · генеральный директор M-Robo

Имена, образы и рисунки персонажей (Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · Сия · Моа · X1–X3) принадлежат Ан Сансону (лицу) и не могут использоваться без разрешения. Изображения: набор персонажей (fruitfly-lab-expressions @ 86d04ac, набор персонажей ahnboat_lab_explainer).

---

<a id="vi"></a>

# Cơ sở phân tích dữ liệu fintech — Giải thích phòng nghiên cứu

![Màn hình mục lục Cơ sở phân tích dữ liệu fintech](assets/og_series.jpg)

> Dữ liệu của công ty fintech đến từ đâu, được làm sạch thế nào, dự đoán điều gì và được bảo vệ ra sao?

Chuỗi này dựng lại bản thảo bài giảng 「Cơ sở phân tích dữ liệu fintech」 bài 1~13 thành **trang giải thích phòng nghiên cứu cho người không chuyên**. Có kiểm tra giữa kỳ (bài 8) và tổng kết cuối kỳ (bài 15) xen kẽ, nên **tổng cộng 15 bài**. Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt; trong các đối đầu, thực tập sinh Sia và Moa làm trọng tài, còn các thành viên X1·X2·X3 chưa công bố ngồi ghế khán giả.

Mọi thí nghiệm, đối đầu và bảng điều khiển đều được tính từ **dữ liệu tài chính công khai thật của [fintech-data](https://github.com/fintech-data)**, đã sao chép vào thư mục `data/` của kho này.

- **Xem ngay:** https://adminmrobo.github.io/fintech_data_analysis/index.vi.html

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Màn hình đầu — tòa tháp trụ sở Yeouido của FinData Group (3D)

Trụ sở Yeouido của công ty fintech giả định **FinData Group** là **tòa tháp đôi**. Tòa Tây có tầng 1~7 (Phần 1), cánh Đông có tầng 9~14 (Phần 2) và đài quan sát tầng 15, còn **sảnh cầu nối tầng 8** nối hai cánh là nơi kiểm tra giữa kỳ. Mỗi bài tương ứng một phòng ban, mỗi phòng ban một tầng.

| Tầng | Phòng ban | Trang |
|---|---|---|
| 15F (cánh Đông) | Đài quan sát · kiểm tra cuối kỳ | 15 Tổng kết cuối kỳ và câu đố (bài 9~14) |
| 14F | Trung tâm bảo mật thông tin·quản trị dữ liệu | 14 Bảo mật và quản lý chất lượng dữ liệu |
| 13F | Bộ phận robo-advisor | 13 Lập kế hoạch dịch vụ fintech dựa trên dữ liệu |
| 12F | Studio trực quan hóa dữ liệu | 12 Trực quan hóa dữ liệu fintech |
| 11F | Phòng dữ liệu thị trường | 11 Mô hình học sâu và phân tích dữ liệu chuỗi thời gian |
| 10F | Phòng mô hình hóa rủi ro tín dụng | 10 Mô hình hồi quy (2) — logistic·cây quyết định·kỹ thuật đặc trưng |
| 9F | Đội định giá bảo hiểm | 09 Mô hình hồi quy (1) |
| 8F (sảnh cầu nối) | Sảnh kiểm tra giữa kỳ | 08 Tổng kết giữa kỳ và câu đố (bài 1~7) |
| 7F | Phòng kiểm định mô hình | 07 Đánh giá mô hình phân tích dữ liệu |
| 6F | Nhóm phân tích rời bỏ khách hàng | 06 Thực hành phân tích dữ liệu — KNN·SVM·chia tập·chuẩn hóa |
| 5F | Trung tâm tiền xử lý dữ liệu | 05 Mô hình phân loại (1) — Colab và tiền xử lý |
| 4F | Phòng hỗ trợ công cụ phân tích | 04 Hiểu khái niệm phân tích dữ liệu |
| 3F | Phòng kế hoạch dữ liệu | 03 Chuẩn bị phân tích dữ liệu — kế hoạch thu thập |
| 2F | Nhóm thu thập dữ liệu | 02 Kỹ thuật thu thập dữ liệu fintech |
| 1F | Phòng Chiến lược Fintech | 01 Hiểu ngành fintech và dữ liệu fintech |
| L | Sảnh · bàn hướng dẫn | Mục lục |

16 ảnh bìa đều là pixel art 16-bit. Phần 3D được vẽ bằng three.js (CDN jsdelivr). Nếu không tải được, vẫn có thể di chuyển bằng bảng chỉ dẫn bên phải. Thiết lập công ty·chi nhánh chỉ là thiết lập minh họa giả định.

## Cấu trúc và đối đầu

| Trang | Dữ liệu thực hành | Đối đầu | Kết quả |
|---|---|---|---|
| [01](01_fintech_industry.vi.html) | Ngân hàng 10.127 khách | Hành vi 1 cột vs nhân khẩu 16 cột (AUC) | Ruồi giấm |
| [02](02_data_collection.vi.html) | Bảo hiểm 1.338 người · phishing 1.353 website | 600 hồ sơ kiểm tra vs 947 lỗi nhãn (độ nhạy) | Ruồi giấm |
| [03](03_collection_plan.vi.html) | Từ điển khoản vay 78 cột · giá cổ phiếu | Thu thập hằng tháng vs hằng ngày (sai số) | AbaBot |
| [04](04_analysis_concepts.vi.html) | Khách ngân hàng | k=15 chọn theo điểm kiểm tra vs k=1 điểm học 99,8% | Ruồi giấm |
| [05](05_preprocessing.vi.html) | Khách ngân hàng | Giữ danh mục Unknown vs xóa hàng | Hòa |
| [06](06_knn_svm.vi.html) | Khách ngân hàng | SVM có chuẩn hóa vs SVM thô (độ nhạy) | Ruồi giấm |
| [07](07_model_evaluation.vi.html) | Bảo hiểm du lịch 63.326 hồ sơ | Logistic vs "tất cả đều không yêu cầu" | Có điều kiện |
| [08](08_midterm_review.vi.html) | — | Kiểm tra giữa kỳ: 35 câu giáo án · 7 bài toán | — |
| [09](09_regression.vi.html) | Trung tâm thương mại 1.000 người · bảo hiểm | Hồi quy tuyến tính vs KNN (MAE ngoại suy) | Ruồi giấm |
| [10](10_logistic_tree.vi.html) | Khách ngân hàng · bảo hiểm · 6.819 công ty vỡ nợ | 3 đặc trưng gốc vs 6 đặc trưng tạo ra (R²) | AbaBot |
| [11](11_deep_learning_timeseries.vi.html) | Giá cổ phiếu 2013~2019 | "Ngày mai = hôm nay" vs AR(10) (MAE) | Ruồi giấm |
| [12](12_visualization.vi.html) | Bảo hiểm · giá cổ phiếu · chỉ số quốc tế | Trung vị vs trung bình (MAE / RMSE) | Có điều kiện |
| [13](13_robo_advisor.vi.html) | Giá cổ phiếu 2013~2019 | Giữ mua vs giao cắt trung bình động (Amazon / Bitcoin) | Có điều kiện |
| [14](14_security_quality.vi.html) | Bảo hiểm · toàn bộ dữ liệu gốc | Khử định danh ít gộp vs gộp mạnh (số người rủi ro) | AbaBot |
| [15](15_final_review.vi.html) | — | Kiểm tra cuối kỳ: 30 câu giáo án · 6 bài toán | — |

Kết quả đối đầu là Ruồi giấm 6 · AbaBot 3 · có điều kiện 3 · hòa 1, được tách ra để không tạo hiểu lầm rằng "chỉ cần nghi ngờ là thắng".

## Cấu trúc trang của từng bài

Tòa tháp 3D → bìa → phần mở đầu → **Dành cho người mới — trang này trong 3 dòng** → thành viên phòng nghiên cứu → vì sao chọn chủ đề này → các bước ①②③ → **Bảng điều khiển một lượt** → đối đầu → tổng kết → lời kết → chỉ mục tri thức → gói bản thể học·thư mục → chân trang.

Mỗi bước gồm: một điều cần mang theo · vì sao dùng phương pháp này · **Trợ lý không giỏi toán sẽ hỏi thay bạn về công thức** (đơn vị toán ở trường → bảng các mảnh công thức → thử một lần bằng số) · Quy đổi sang đời thường | Trong phân tích dữ liệu · hội thoại trong bước · thí nghiệm · cách giải và giới hạn · khi dùng trong công việc · mã Python gấp lại · câu đố kiểm tra (bước ③ có 1 câu **phán đoán của AI**).

Màn hình đều nền trắng, mỗi trang mở được mà không cần tệp ngoài (chỉ phông chữ và 3D dùng CDN).

## Sổ tay thực hành và hướng dẫn cho giảng viên

- **Sổ Colab theo từng bài** `notebooks/` — 13 sổ (01~07, 09~14). Tính lại các số liệu của thí nghiệm và đối đầu trong trang với cùng dữ liệu và cùng seed (42), có lưu cả kết quả chạy. Hộp 3 dòng tóm tắt và hộp mã của mỗi trang đều có liên kết 「Mở trong Colab」.
  Ví dụ: [Mở sổ 01 trong Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Hướng dẫn tiến hành cho giảng viên** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — thứ tự tiến hành theo 100 phút, tóm tắt 3 dòng từng bài, ý cốt lõi từng bước, thiết lập đối đầu, câu ghi bảng, chỗ khác dữ liệu gốc.

## Phần thực hành phân tích dữ liệu thật (nội dung độc lập)

Tách biệt với các bài học, đây là chuỗi **tự chạy mã thực hành fintech-data và đọc kết quả**.

| Phần | Trang | Mã·dữ liệu | Chỉ dẫn hình ảnh |
|---|---|---|---|
| #01 · Nạp 6 bộ mã dữ liệu tài chính công khai | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.vi.html) | [`hands_on/01/`](hands_on/01/) — sao chép Revolution~Revolution6 theo tên mã A~F, bản gốc·sổ đã chạy·dữ liệu | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 được tiến hành bằng cách chia thành hai đội (đội Ruồi giấm: Nhà nghiên cứu Ruồi giấm·Sia·Haru·X2 / đội AbaBot: AbaBot·Moa·X1·X3): báo cáo nhóm, báo cáo cá nhân, đối đầu trực quan hóa, tư vấn; Tiến sĩ làm trọng tài. Mỗi vòng có việc mã làm gì · tóm tắt dữ liệu · kết quả chạy · góc phán đoán của AI · câu đố kiểm tra.

## Phản hồi đã áp dụng

- **Rà soát kỹ năng sư phạm (nguyên tắc trước, sư phạm sau):** 13 câu phán đoán của AI, cách đọc ký hiệu (Σ·e·φ·σ·R² v.v.), bổ sung ví dụ tính tay — `src/pages/_teaching.py`
- **Kiểm toán persona (persona-review):** sửa lỗi ví dụ mã, sửa nhãn bảng điều khiển bị chồng lên nhau, thêm sổ Colab chạy được và hướng dẫn giảng viên, trên điện thoại (rộng ≤700px) hoặc chế độ tiết kiệm dữ liệu chỉ tải tòa tháp 3D khi bấm nút

## Chỗ viết khác dữ liệu gốc (các mục chính)

| Bài | Dữ liệu gốc | Chuỗi này |
|---|---|---|
| 5·6·9·10 | Dữ liệu thực hành cá·rượu vang·cá vược | Dữ liệu ngân hàng·bảo hiểm·tiếp thị của fintech-data theo cùng quy trình |
| 11 | Giá PayPal qua yfinance (thay đổi theo thời điểm chạy) | Giá cổ phiếu 2013~2019 trong kho + thêm so sánh với "ngày mai = hôm nay" |
| 7 | Ví dụ yêu cầu bảo hiểm "chính xác 77% → 97%" | Trên cùng dữ liệu, "không ai yêu cầu" đạt 98,5% nên giải thích bằng độ nhạy·AUC |
| 7 | Tỷ lệ rời bỏ ngân hàng 99:1 | Thực tế 84:16 (8,500 : 1,627) |
| 3·4·5 | Câu trong phần làm bài có đáp án đánh dấu khác lời giải | Đã sửa ở kiểm tra giữa kỳ bài 8 |
| Số bài | Bản thảo bài 8~13 | Bài 9~14 của chuỗi này (kiểm tra giữa kỳ ở bài 8) |

Chi tiết có trong mục "Chỗ viết khác dữ liệu gốc" ở chân trang từng trang. Các bài tài chính (11·13) và thí nghiệm giá cổ phiếu **chỉ mang tính giáo dục và không phải tư vấn đầu tư.**

## Tệp

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Build lại

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Đưa ảnh bìa vào

Đặt các ảnh nhận từ Genspark vào thư mục `incoming/` ở gốc kho với tên `cover_00.png` ~ `cover_15.png`, rồi:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Nguồn

- Ahn Sangsun (2024). Bản thảo bài giảng Cơ sở phân tích dữ liệu fintech bài 1~13 v1.0~1.1 (NCS Phân tích dữ liệu fintech 2001010802_19v2).
- Dữ liệu thực hành: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

Viết bởi Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · Giám đốc M-Robo

Tên, thiết lập và bản quyền hình vẽ của nhân vật (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Sia · Moa · X1~X3) thuộc về Ahn Sangsun (cá nhân), không được dùng khi chưa có sự đồng ý. Hình: bộ nhân vật (fruitfly-lab-expressions @ 86d04ac, bộ nhân vật ahnboat_lab_explainer).

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# フィンテックデータ分析基礎 — 研究室解説

![フィンテックデータ分析の基礎 目次の画面](assets/og_series.jpg)

> フィンテック企業のデータはどこから来て、どう磨かれ、何を当て、どう守られるのか？

講義原稿『フィンテックデータ分析の基礎』1〜13回目を、**非専門の読者向けの研究室解説ページ**として作り直したシリーズです。8回目（中間）と15回目（期末）に要約とクイズを挟み、**全15回**です。博士・助手（ハル）・ショウジョウバエ研究員・算盤ボットが進行し、対決ではインターンのシアとモアが審判を、まだ公開されていない仲間X1・X2・X3が観客席を担当します。

すべての実験・対決・ダッシュボードは、**[fintech-data](https://github.com/fintech-data)の実際の公開金融データ**を、このリポジトリの`data/`にコピーして計算しています。

- **すぐ見る：** https://adminmrobo.github.io/fintech_data_analysis/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語ですぐ開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 最初の画面 — ピンデータグループ 汝矣島本社タワー（3D）

架空のフィンテック企業**ピンデータグループ（FinData Group）**の汝矣島本社は**双子のタワー**です。西館に1〜7階（第1部）、東館の高層部に9〜14階（第2部）と15階の展望台があり、二つの棟を結ぶ**8階のスカイブリッジラウンジ**で中間点検を行います。一つの回が一つの部署、一つの部署が一つのフロアです。

| 階 | 部署 | ページ |
|---|---|---|
| 15F（東館） | 展望台・期末点検 | 15 期末のまとめとクイズ（9〜14回目） |
| 14F | 情報保護・データガバナンスセンター | 14 データセキュリティと品質管理 |
| 13F | ロボアドバイザー事業部 | 13 データ基盤のフィンテックサービス企画 |
| 12F | データ可視化スタジオ | 12 フィンテックデータの可視化 |
| 11F | マーケットデータラボ | 11 深層学習モデルと時系列データ分析 |
| 10F | 信用リスクモデリング室 | 10 回帰モデル(2) — ロジスティック・決定木・特徴量エンジニアリング |
| 9F | 保険価格算定チーム | 09 回帰モデル(1) |
| 8F（スカイブリッジ） | 中間点検ラウンジ | 08 中間のまとめとクイズ（1〜7回目） |
| 7F | モデル検証室 | 07 データ分析モデルの評価 |
| 6F | 顧客離脱分析チーム | 06 データ分析実習 — KNN・SVM・分割・標準化 |
| 5F | データ前処理センター | 05 分類モデル(1) — Colabと前処理 |
| 4F | 分析ツール支援室 | 04 データ分析の概念の理解 |
| 3F | データ企画室 | 03 データ分析の準備 — 収集計画 |
| 2F | データ収集チーム | 02 フィンテックデータの収集技術 |
| 1F | フィンテック戦略企画室 | 01 フィンテック産業の理解とフィンテックデータ |
| L | ロビー・案内デスク | 目次 |

表紙の16枚はすべて16ビットのドット絵です。3Dはthree.js（jsdelivr CDN）で描画します。読み込めない場合は、右側の案内板だけで移動できます。会社・支社の設定は説明用の架空の設定です。

## 構成と対決

| ページ | 実習データ | 対決 | 結果 |
|---|---|---|---|
| [01](01_fintech_industry.ja.html) | 銀行の顧客10,127人 | 行動1列 vs 人口統計16列（AUC） | ショウジョウバエ |
| [02](02_data_collection.ja.html) | 保険1,338人 · フィッシング1,353件 | 点検した600件 vs ラベル誤り947件（再現率） | ショウジョウバエ |
| [03](03_collection_plan.ja.html) | ローンデータ辞書78列 · 株価 | 月1回の収集 vs 毎日の収集（誤差） | アバボット |
| [04](04_analysis_concepts.ja.html) | 銀行の顧客 | テストの点数で選んだk=15 vs 学習の点数99.8%のk=1 | ショウジョウバエ |
| [05](05_preprocessing.ja.html) | 銀行の顧客 | Unknownのカテゴリを残す vs 行を削除 | 引き分け |
| [06](06_knn_svm.ja.html) | 銀行の顧客 | 標準化したSVM vs そのままのSVM（再現率） | ショウジョウバエ |
| [07](07_model_evaluation.ja.html) | 旅行者保険63,326件 | ロジスティック vs「全員請求なし」 | 条件付き |
| [08](08_midterm_review.ja.html) | — | 中間点検：教材35問 · 計算7問 | — |
| [09](09_regression.ja.html) | ショッピングモール1,000人 · 保険 | 線形 vs KNN回帰（外挿MAE） | ショウジョウバエ |
| [10](10_logistic_tree.ja.html) | 銀行の顧客 · 保険 · 倒産6,819社 | 基本特徴量3個 vs 作った特徴量6個（R²） | アバボット |
| [11](11_deep_learning_timeseries.ja.html) | 株価 2013〜2019 | 「明日 = 今日」 vs AR(10)（MAE） | ショウジョウバエ |
| [12](12_visualization.ja.html) | 保険 · 株価 · 国際指標 | 中央値 vs 平均（MAE / RMSE） | 条件付き |
| [13](13_robo_advisor.ja.html) | 株価 2013〜2019 | 買って保有 vs 移動平均のクロス（Amazon / ビットコイン） | 条件付き |
| [14](14_security_quality.ja.html) | 保険 · 元データ全体 | まとめが少ない非識別化 vs 大きくまとめた非識別化（危険人数） | アバボット |
| [15](15_final_review.ja.html) | — | 期末点検：教材30問 · 計算6問 | — |

対決の結果は ショウジョウバエ6 · 算盤ボット3 · 条件付き3 · 引き分け1 で、「疑うだけなら勝つ」という誤解が生まれないよう分けました。

## 各回ページの構成

3D本社タワー → 表紙 → ヒーロー → **初めての方へ — このページを3行で** → 研究室のメンバー → なぜこのテーマか → 段階 ①②③ → **一目で見るダッシュボード** → 対決 → まとめ → アウトロ → 知識索引 → オントロジー・書誌パッケージ → フッター。

段階ごとに：この段階で持ち帰る一つのこと · なぜこの方法を使うのか · **数式が苦手な助手が代わりに質問します**（学校の数学の単元 → 式の部品の表 → 数字で一度やってみる） · 日常でいえば | データ分析では · 段階の会話 · 実験 · 解き方と限界 · 業務で使うとき · 折りたたんだPythonコード · 確認クイズ（段階③には**AIの判断**問題1問）。

画面はすべて白背景で、各ページは外部ファイルなしで開きます（フォントと3Dだけ CDN）。

## 実習ノートブックと講師用ガイド

- **回ごとのColabノートブック** `notebooks/` — 13個（01〜07、09〜14）。ページの実験・対決の数字を同じデータ・同じシード（42）で計算し直せ、実行結果まで保存されています。各ページの3行要約ボックスとコードボックスに「Colabで開く」リンクがあります。
  例：[01 ノートブックをColabで開く](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **講師用の進行ガイド** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100分基準の進行順、回ごとの3行要約・段階ごとの要点・対決の設定・板書の文・元データと違う箇所。

## 実際にやってみるデータ分析編（独立コンテンツ）

講義の回とは別に、fintech-data の実習コードを**自分で動かし、結果を読む**シリーズです。

| 編 | ページ | コード・データ | 画像の指示文 |
|---|---|---|---|
| #01 · 公開金融データのコード6個を読み込む | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ja.html) | [`hands_on/01/`](hands_on/01/) — Revolution〜Revolution6をコードA〜Fの名前でコピー、原本・実行版ノートブック・データ | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01は、研究室のメンバーが二つのチーム（ショウジョウバエチーム：ショウジョウバエ研究員・シア・ハル・X2 ／ 算盤ボットチーム：算盤ボット・モア・X1・X3）に分かれ、グループ発表・個人発表・可視化対決・相談で進め、博士が審判を務めます。ラウンドごとに、コードがすること・データの要約・実行結果・AI判断コーナー・確認クイズがあります。

## レビュー反映

- **教育法スキル（原理先行の教育法）レビュー：** AI判断問題13問、記号の読み方（Σ・e・φ・σ・R²など）、手計算の例の補強 — `src/pages/_teaching.py`
- **ペルソナ監査（persona-review）：** コード例の誤りを修正、ダッシュボードのラベルの重なりを修正、実行可能なColabノートブック・講師用ガイドを追加、スマートフォン（幅700px以下）・データ節約モードでは3Dタワーをボタンを押したときだけ読み込むよう変更

## 元データと違えて書いた箇所（主な項目）

| 回 | 元データ | このシリーズ |
|---|---|---|
| 5·6·9·10 | 魚・ワイン・スズキの実習データ | fintech-dataの銀行顧客・保険・マーケティングデータで同じ過程 |
| 11 | yfinanceのPayPal株価（実行時点ごとに変わる） | リポジトリ内の株価 2013〜2019 + 「明日 = 今日」を基準比較に追加 |
| 7 | 保険請求の事例「正解率 77% → 97%」 | 同じデータで「全員請求なし」が98.5%のため、再現率・AUCで説明 |
| 7 | 銀行の離脱比率 99:1 | 実際は 84:16（8,500 : 1,627） |
| 3·4·5 | 問題演習の正解表示が解説と異なる問題 | 8回目の中間点検で修正 |
| 回番号 | 原稿 8〜13回目 | このシリーズ 9〜14回目（8回目に中間点検） |

詳細は各ページのフッターの「元データと違えて書いた箇所」にあります。金融の回（11・13）と株価の実験は**教育用であり、投資助言ではありません。**

## ファイル

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 再ビルドする

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 表紙の絵を入れる

Gensparkで受け取った絵をリポジトリのルートにある`incoming/`フォルダに`cover_00.png`〜`cover_15.png`の名前で入れて：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出典

- 安相善（2024）．フィンテックデータ分析の基礎 1〜13回目の講義原稿 v1.0〜1.1（NCSフィンテックデータ分析 2001010802_19v2）．
- 実習データ：fintech-data、Revolution〜Revolution6、https://github.com/fintech-data

---

文・安相善（[www.ahnboat.xyz](https://www.ahnboat.xyz)）・(株)M-Robo 代表

キャラクター（博士・助手（ハル）・ショウジョウバエ研究員・算盤ボット・シア・モア・X1〜X3）の名前・設定・絵の著作権は安相善（個人）にあり、許可なく使用できません。絵：キャラクターパック（fruitfly-lab-expressions @ 86d04ac、ahnboat_lab_explainer キャラクターパック）。

---

<a id="en"></a>

# Fundamentals of Fintech Data Analysis — Lab Explainer

![Table of contents screen for Fundamentals of Fintech Data Analysis](assets/og_series.jpg)

> Where does fintech company data come from, how is it refined, what does it predict, and how is it protected?

This series rebuilds the lecture manuscript 「Fundamentals of Fintech Data Analysis」 sessions 1–13 as **research-lab explainer pages for non-specialist readers**. Midterm (session 8) and final (session 15) review summaries and quizzes are inserted, for **15 sessions in total**. The Doctor, the Assistant (Haru), the Fruit Fly Researcher, and AbaBot host. In the Showdowns, Intern Sia and Moa serve as judges, and family members X1, X2, and X3, not yet revealed, sit in the audience.

All experiments, showdowns, and dashboards were computed by copying **real public financial data from [fintech-data](https://github.com/fintech-data)** into this repository's `data/` folder.

- **View now:** https://adminmrobo.github.io/fintech_data_analysis/index.en.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick one from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visiting a Korean page, if your browser language is supported, you're moved to that language edition. If you come in via a translated URL, it opens as is.
- Append `?lang=en` (and so on) to the URL to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Opening screen — 3D view of the FinData Group Yeouido headquarters tower

The Yeouido headquarters of the fictional fintech company **FinData Group** is a twin tower. The west wing holds floors 1–7 (Part 1), the high floors of the east wing hold floors 9–14 (Part 2) and a 15th-floor observation deck, and the **8th-floor skybridge lounge** connecting the two wings hosts the midterm check. Each session is one department, and each department is one floor.

| Floor | Department | Page |
|---|---|---|
| 15F (east wing) | Observation deck · final check | 15 Final summary and quiz (Sessions 9–14) |
| 14F | Information Security and Data Governance Center | 14 Data security and quality management |
| 13F | Robo-advisor business unit | 13 Designing data-driven fintech services |
| 12F | Data Visualization Studio | 12 Fintech data visualization |
| 11F | Market Data Lab | 11 Deep learning models and time series data analysis |
| 10F | Credit Risk Modeling Lab | 10 Regression (2) — logistic, decision trees, feature engineering |
| 9F | Insurance Pricing Team | 09 Regression (1) |
| 8F (Skybridge) | Midterm Check Lounge | 08 Midterm summary and quiz (Sessions 1–7) |
| 7F | Model Validation Lab | 07 Evaluating data analysis models |
| 6F | Customer Churn Analysis Team | 06 Data analysis practice — KNN, SVM, splitting, standardization |
| 5F | Data Preparation Center | 05 Classification (1) — Colab and preprocessing |
| 4F | Analysis Tools Support Desk | 04 Understanding data analysis concepts |
| 3F | Data Planning Office | 03 Preparing for data analysis — collection planning |
| 2F | Data Collection Team | 02 Fintech data collection techniques |
| 1F | Fintech Strategy Planning Office | 01 Understanding the fintech industry and fintech data |
| L | Lobby · information desk | Contents |

All 16 cover images are 16-bit pixel art. The 3D view is drawn with three.js (jsDelivr CDN). If it fails to load, you can still navigate with the signboard on the right. Company and branch settings are fictional, for illustration only.

## Structure and showdowns

| Page | Practice data | Showdowns | Results |
|---|---|---|---|
| [01](01_fintech_industry.en.html) | 10,127 bank customers | Behavior, 1 column vs demographics, 16 columns (AUC) | Fruit Fly |
| [02](02_data_collection.en.html) | 1,338 insurance · 1,353 phishing sites | Checked 600 cases vs 947 label errors (recall) | Fruit Fly |
| [03](03_collection_plan.en.html) | Loan data dictionary, 78 columns · stock prices | Monthly collection vs daily collection (error) | AbaBot |
| [04](04_analysis_concepts.en.html) | Bank customers | k=15 chosen by test score vs k=1 with 99.8% training score | Fruit Fly |
| [05](05_preprocessing.en.html) | Bank customers | Keep the Unknown category vs delete rows | Draw |
| [06](06_knn_svm.en.html) | Bank customers | Standardized SVM vs raw SVM (recall) | Fruit Fly |
| [07](07_model_evaluation.en.html) | 63,326 travel insurance records | Logistic regression vs "no claims for everyone" | Conditional |
| [08](08_midterm_review.en.html) | — | Midterm check: 35 textbook questions · 7 calculation problems | — |
| [09](09_regression.en.html) | 1,000 shopping mall customers · insurance | Linear vs KNN regression (extrapolation MAE) | Fruit Fly |
| [10](10_logistic_tree.en.html) | Bank customers · insurance · 6,819 bankrupt firms | 3 base features vs 6 engineered features (R²) | AbaBot |
| [11](11_deep_learning_timeseries.en.html) | Stock prices 2013–2019 | "Tomorrow = today" vs AR(10) (MAE) | Fruit Fly |
| [12](12_visualization.en.html) | Insurance · stock prices · international indicators | Median vs mean (MAE / RMSE) | Conditional |
| [13](13_robo_advisor.en.html) | Stock prices 2013–2019 | Buy and hold vs moving-average crossover (Amazon / Bitcoin) | Conditional |
| [14](14_security_quality.en.html) | Insurance · full raw data | Lightly grouped de-identification vs heavily grouped (number at risk) | AbaBot |
| [15](15_final_review.en.html) | — | Final check: 30 textbook questions · 6 calculation problems | — |

Showdown results: Fruit Fly 6 · AbaBot 3 · Conditional 3 · Draw 1. Split out so no one comes away thinking "just doubting always wins."

## Structure of each session page

3D headquarters tower → cover → hero → **For first-time readers — this page in 3 lines** → lab members → why this topic → steps ①②③ → **Dashboard at a glance** → showdown → summary → outro → knowledge index → ontology and bibliography package → footer.

In each step: one takeaway · why we use this method · **when the Assistant, who struggles with math notation, asks for you** (school math unit → table of formula pieces → try it with numbers) · in everyday terms | in data analysis · step dialogue · experiment · worked solution and limitations · using it at work · collapsed Python code · checkup quiz (step ③ includes one **AI judgment** question).

All screens have white backgrounds, and each page opens without external files (only fonts and 3D are loaded from a CDN).

## Practice notebooks and instructor guide

- **Per-session Colab notebooks** `notebooks/` — 13 total (01–07, 09–14). They recompute the experiment and showdown numbers on each page with the same data and the same seed (42), and the saved outputs are included. Each page's three-line summary box and code box has an "Open in Colab" link.
  Example: [Open notebook 01 in Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Instructor teaching guide** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — the run order for a 100-minute class, the 3-line summary of each session, the key points for each step, showdown setup, board lines, and where we differ from the raw data.

## Hands-on data analysis (standalone content)

Separate from the lecture sessions, this series lets you **run the fintech-data practice code yourself and read the results**.

| Part | Page | Code and data | Image prompt |
|---|---|---|---|
| #01 · Loading six public financial data code sets | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.en.html) | [`hands_on/01/`](hands_on/01/) — copies Revolution through Revolution6 under code names A–F; original, executed notebooks, data | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 is run by lab members split into two teams (Fruit Fly team: Fruit Fly Researcher, Sia, Haru, X2 / AbaBot team: AbaBot, Moa, X1, X3) through team presentations, individual presentations, visualization showdowns, and consultations, with the Doctor as referee. Each round has what the code does · data summary · run results · an AI judgment corner · a checkup quiz.

## Review feedback

- **Teaching-method skill review (principle-first teaching):** 13 AI judgment questions, how to read notation (Σ, e, φ, σ, R², etc.), added hand-calculation examples — `src/pages/_teaching.py`
- **Persona audit (persona-review):** fixed code example errors, fixed dashboard label overlaps, added runnable Colab notebooks and an instructor guide, and changed mobile (width 700px or less) and data-saver mode so the 3D tower loads only when the button is pressed

## Where we wrote differently from the raw data (main items)

| Session | Raw data | This series |
|---|---|---|
| 5·6·9·10 | Fish, wine, and sea bass practice data | The same process on fintech-data bank customer, insurance, and marketing data |
| 11 | yfinance PayPal stock prices (vary by run time) | Added Korean stock prices 2013–2019 from the repository + "tomorrow = today" baseline comparison |
| 7 | Insurance claim case "accuracy 77% → 97%" | On the same data, "no claims for everyone" scores 98.5%, so it is explained using recall and AUC |
| 7 | Bank churn ratio 99:1 | Actual 84:16 (8,500 : 1,627) |
| 3·4·5 | A question whose answer key differed from the explanation | Fixed in the Session 8 midterm check |
| Session number | Manuscript Sessions 8–13 | Sessions 9–14 of this series (midterm check inserted at Session 8) |

Details are in the "Where this differs from the source data" section of each page's footer. The finance sessions (11 and 13) and stock experiments are **for educational purposes only and are not investment advice.**

## Files

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Rebuild

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Adding cover images

Save the images from Genspark in the `incoming/` folder at the repository root with the names `cover_00.png` through `cover_15.png`, then:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Sources

- Ahn Sangsun (2024). Fundamentals of Fintech Data Analysis, lecture manuscripts for Sessions 1–13, v1.0–1.1 (NCS Fintech Data Analysis 2001010802_19v2).
- Practice data: fintech-data, Revolution through Revolution6, https://github.com/fintech-data

---

Written by Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · CEO, M-Robo Inc.

The names, settings, and artwork of the characters (the Doctor · the Assistant (Haru) · the Fruit Fly Researcher · AbaBot · Sia · Moa · X1–X3) are copyright Ahn Sangsun (individual) and may not be used without permission. Images: character pack (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer character pack).

---

<a id="zh"></a>

# 金融科技数据分析基础 — 研究室解读

![金融科技数据分析基础目录画面](assets/og_series.jpg)

> 金融科技公司的数据从哪里来，如何被整理，预测什么，又如何被保护？

本系列是将讲义「金融科技数据分析基础」第1~13课重新制作为**面向非专业读者的实验室解说页面**。在第8课(期中)和第15课(期末)插入总结与测验，**共15课**。博士 · 助手(Haru) · 果蝇研究员 · 算盘宝负责讲解，对决中实习生西娅·茉雅担任裁判，尚未公开的成员 X1·X2·X3 坐在观众席。

所有实验·对决·仪表板，都是将 **[fintech-data](https://github.com/fintech-data)的真实公开金融数据**复制到本仓库 `data/` 后计算的。

- **直接访问:** https://adminmrobo.github.io/fintech_data_analysis/index.zh.html

## 语言

本系列提供韩语原版及6种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为支持的语言，则会切换到该语言版本。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接访问 |
|---|---|---|
| 한국어 | `index.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 首页 — FinData 集团汝矣岛总部大楼 (3D)

虚构的金融科技企业 **FinData 集团(FinData Group)** 汝矣岛总部是**双子塔**。西楼有1~7层(第一部分)，东楼上层有9~14层(第二部分)和15层瞭望台，连接两栋楼的**第8层天桥休息室**进行期中检查。一门课对应一个部门，一个部门对应一层楼。

| 楼层 | 部门 | 页面 |
|---|---|---|
| 15F (东楼) | 瞭望台 · 期末检查 | 15 期末总结与测验 (第9~14课) |
| 14F | 信息保护·数据治理中心 | 14 数据安全与质量管理 |
| 13F | 智能投顾事业部 | 13 数据驱动的金融科技服务策划 |
| 12F | 数据可视化工作室 | 12 金融科技数据可视化 |
| 11F | 市场数据实验室 | 11 深度学习模型与时间序列数据分析 |
| 10F | 信用风险建模室 | 10 回归模型(2) — 逻辑回归·决策树·特征工程 |
| 9F | 保险定价团队 | 09 回归模型(1) |
| 8F (天桥) | 期中检查休息室 | 08 期中总结与测验 (第1~7课) |
| 7F | 模型验证室 | 07 数据分析模型的评估 |
| 6F | 客户流失分析团队 | 06 数据分析实践 — KNN·SVM·划分·标准化 |
| 5F | 数据预处理中心 | 05 分类模型(1) — Colab与预处理 |
| 4F | 分析工具支持室 | 04 数据分析概念的理解 |
| 3F | 数据策划室 | 03 数据分析的准备 — 收集计划 |
| 2F | 数据收集团队 | 02 金融科技数据收集技术 |
| 1F | 金融科技战略策划室 | 01 金融科技行业的理解与金融科技数据 |
| L | 大厅 · 服务台 | 目录 |

封面 16 张均为 16 位像素画。3D 使用 three.js(jsdelivr CDN)绘制。若无法加载，仅通过右侧指示牌也可以移动。公司·分公司设置为说明用虚构设定。

## 构成与对决

| 页面 | 实践数据 | 对决 | 结果 |
|---|---|---|---|
| [01](01_fintech_industry.zh.html) | 银行客户 10,127人 | 行为1列 vs 人口统计16列 (AUC) | 果蝇 |
| [02](02_data_collection.zh.html) | 保险1,338人 · 钓鱼1,353个 | 检查的600条 vs 标签错误947条 (召回率) | 果蝇 |
| [03](03_collection_plan.zh.html) | 贷款数据字典78列 · 股价 | 每月1次收集 vs 每天收集 (误差) | 算盘宝 |
| [04](04_analysis_concepts.zh.html) | 银行客户 | 按测试分数选出的 k=15 vs 训练分数99.8%的 k=1 | 果蝇 |
| [05](05_preprocessing.zh.html) | 银行客户 | 保留Unknown类别 vs 删除行 | 平局 |
| [06](06_knn_svm.zh.html) | 银行客户 | 标准化SVM vs 原样SVM (召回率) | 果蝇 |
| [07](07_model_evaluation.zh.html) | 旅行保险 63,326条 | 逻辑回归 vs “全部无理赔” | 有条件 |
| [08](08_midterm_review.zh.html) | — | 期中检查：教材35题 · 计算7题 | — |
| [09](09_regression.zh.html) | 购物网站1,000人 · 保险 | 线性 vs KNN回归 (外推MAE) | 果蝇 |
| [10](10_logistic_tree.zh.html) | 银行客户 · 保险 · 破产6,819家公司 | 基础特征3个 vs 构造特征6个 (R²) | 算盘宝 |
| [11](11_deep_learning_timeseries.zh.html) | 股价 2013~2019 | “明天 = 今天” vs AR(10) (MAE) | 果蝇 |
| [12](12_visualization.zh.html) | 保险 · 股价 · 国际指标 | 中位数 vs 平均值 (MAE / RMSE) | 有条件 |
| [13](13_robo_advisor.zh.html) | 股价 2013~2019 | 买入持有 vs 均线交叉 (亚马逊 / 比特币) | 有条件 |
| [14](14_security_quality.zh.html) | 保险 · 原始数据全部 | 细分去标识 vs 粗分去标识 (风险人数) | 算盘宝 |
| [15](15_final_review.zh.html) | — | 期末检查：教材30题 · 计算6题 | — |

对决结果为果蝇6 · 算盘宝3 · 有条件3 · 平局1，为避免“只要怀疑就赢”的误解而进行了区分。

## 各课次页面的结构

3D总部大楼 → 封面 → 英雄区 → **致初次来访者 — 本页用3行说明** → 实验室成员 → 为什么是这个主题 → 步骤①②③ → **一览仪表板** → 对决 → 总结 → 结语 → 知识索引 → 本体·文献包 → 页脚。

每个步骤包括：本步骤要带走的一件事 · 为什么用这种方法 · **助手(Haru)替不擅长数学公式的读者提问**(学校数学单元 → 公式片段表 → 用数字算一遍) · 用日常来比喻 | 在数据分析中 · 步骤对话 · 实验 · 解法与局限 · 工作中如何使用 · 折叠的Python代码 · 随堂测验(步骤③包含 **AI判断** 题1道)。

所有页面背景均为白色，各页面无需外部文件即可打开(仅字体·3D 使用 CDN)。

## 实践笔记本与讲师指南

- **各课次 Colab 笔记本** `notebooks/` — 共13个(01~07, 09~14)。用相同数据和相同种子(42)重新计算页面中的实验·对决数字，并保存了运行结果。各页面的3行摘要框与代码框中都有「在 Colab 中打开」链接。
  例：[在 Colab 中打开 01 笔记本](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **讲师授课指南** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 以100分钟为基准的授课流程、各课3行摘要·各步骤核心·对决设置·板书语句·与原始数据不同之处。

## 实际动手的数据分析篇 (独立内容)

与讲座课次分开，是**亲自运行 fintech-data 实践代码并阅读结果**的系列。

| 篇 | 页面 | 代码·数据 | 图像说明 |
|---|---|---|---|
| #01 · 导入6个公开金融数据代码 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.zh.html) | [`hands_on/01/`](hands_on/01/) — 以代码 A~F 名称复制 Revolution~Revolution6，原始·运行版笔记本·数据 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 中，实验室成员分为两个小组(果蝇小组：果蝇研究员·西娅·Haru·X2 / 算盘宝小组：算盘宝·茉雅·X1·X3)，以小组发表·个人发表·可视化对决·咨询的方式进行，博士担任裁判。每一轮都有代码做了什么 · 数据摘要 · 运行结果 · AI判断区 · 随堂测验。

## 审阅反映

- **教学法技能(先原理的教学法)审阅：** AI判断题13道、符号阅读方法(Σ·e·φ·σ·R² 等)、补充手算示例 — `src/pages/_teaching.py`
- **角色审计(persona-review)：** 修正代码示例错误、修正仪表板标签重叠、新增可运行的 Colab 笔记本·讲师指南、在手机(宽度700px以下)·省流模式下改为仅在点击按钮时加载3D大楼

## 与原始数据不同之处 (主要项目)

| 课次 | 原始数据 | 本系列 |
|---|---|---|
| 5·6·9·10 | 鱼·葡萄酒·鲈鱼实践数据 | 用 fintech-data 银行客户·保险·营销数据走同一过程 |
| 11 | yfinance PayPal 股价(每次运行结果不同) | 仓库内股价 2013~2019 + 新增“明天 = 今天”基准比较 |
| 7 | 保险理赔案例 “准确率 77% → 97%” | 同一数据中“全部无理赔”即为98.5%，因此用召回率·AUC说明 |
| 7 | 银行流失比例 99:1 | 实际为 84:16 (8,500 : 1,627) |
| 3·4·5 | 练习题答案标示与解说不一致的题目 | 在第8课期中检查中已更正 |
| 课次编号 | 讲义第8~13课 | 本系列第9~14课 (第8课插入期中检查) |

详细内容请见各页页脚的“与原始数据不同之处”。金融相关课次(11·13)和股价实验**仅用于教学，不构成投资建议。**

## 文件

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 重新构建

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 放入封面图画

将从 Genspark 获得的图画保存到仓库根目录的 `incoming/` 文件夹，命名为 `cover_00.png` ~ `cover_15.png`，然后：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出处

- 安尚善 (2024). 金融科技数据分析基础 第1~13课讲义 v1.0~1.1 (NCS 金融科技数据分析 2001010802_19v2).
- 实践数据: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

作者 · 安尚善 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo 公司 CEO

角色(博士 · 助手(Haru) · 果蝇研究员 · 算盘宝 · 西娅 · 茉雅 · X1~X3)的名称·设定·图画著作权归安尚善(个人)所有，未经许可不得使用。图画：角色包 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 角色包)。

---

<a id="ja"></a>

# フィンテックデータ分析基礎 — 研究室解説

![フィンテックデータ分析の基礎 目次の画面](assets/og_series.jpg)

> フィンテック企業のデータはどこから来て、どう磨かれ、何を当て、どう守られるのか？

講義原稿『フィンテックデータ分析の基礎』1〜13回目を、**非専門の読者向けの研究室解説ページ**として作り直したシリーズです。8回目（中間）と15回目（期末）に要約とクイズを挟み、**全15回**です。博士・助手（ハル）・ショウジョウバエ研究員・算盤ボットが進行し、対決ではインターンのシアとモアが審判を、まだ公開されていない仲間X1・X2・X3が観客席を担当します。

すべての実験・対決・ダッシュボードは、**[fintech-data](https://github.com/fintech-data)の実際の公開金融データ**を、このリポジトリの`data/`にコピーして計算しています。

- **すぐ見る：** https://adminmrobo.github.io/fintech_data_analysis/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語ですぐ開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 最初の画面 — ピンデータグループ 汝矣島本社タワー（3D）

架空のフィンテック企業**ピンデータグループ（FinData Group）**の汝矣島本社は**双子のタワー**です。西館に1〜7階（第1部）、東館の高層部に9〜14階（第2部）と15階の展望台があり、二つの棟を結ぶ**8階のスカイブリッジラウンジ**で中間点検を行います。一つの回が一つの部署、一つの部署が一つのフロアです。

| 階 | 部署 | ページ |
|---|---|---|
| 15F（東館） | 展望台・期末点検 | 15 期末のまとめとクイズ（9〜14回目） |
| 14F | 情報保護・データガバナンスセンター | 14 データセキュリティと品質管理 |
| 13F | ロボアドバイザー事業部 | 13 データ基盤のフィンテックサービス企画 |
| 12F | データ可視化スタジオ | 12 フィンテックデータの可視化 |
| 11F | マーケットデータラボ | 11 深層学習モデルと時系列データ分析 |
| 10F | 信用リスクモデリング室 | 10 回帰モデル(2) — ロジスティック・決定木・特徴量エンジニアリング |
| 9F | 保険価格算定チーム | 09 回帰モデル(1) |
| 8F（スカイブリッジ） | 中間点検ラウンジ | 08 中間のまとめとクイズ（1〜7回目） |
| 7F | モデル検証室 | 07 データ分析モデルの評価 |
| 6F | 顧客離脱分析チーム | 06 データ分析実習 — KNN・SVM・分割・標準化 |
| 5F | データ前処理センター | 05 分類モデル(1) — Colabと前処理 |
| 4F | 分析ツール支援室 | 04 データ分析の概念の理解 |
| 3F | データ企画室 | 03 データ分析の準備 — 収集計画 |
| 2F | データ収集チーム | 02 フィンテックデータの収集技術 |
| 1F | フィンテック戦略企画室 | 01 フィンテック産業の理解とフィンテックデータ |
| L | ロビー・案内デスク | 目次 |

表紙の16枚はすべて16ビットのドット絵です。3Dはthree.js（jsdelivr CDN）で描画します。読み込めない場合は、右側の案内板だけで移動できます。会社・支社の設定は説明用の架空の設定です。

## 構成と対決

| ページ | 実習データ | 対決 | 結果 |
|---|---|---|---|
| [01](01_fintech_industry.ja.html) | 銀行の顧客10,127人 | 行動1列 vs 人口統計16列（AUC） | ショウジョウバエ |
| [02](02_data_collection.ja.html) | 保険1,338人 · フィッシング1,353件 | 点検した600件 vs ラベル誤り947件（再現率） | ショウジョウバエ |
| [03](03_collection_plan.ja.html) | ローンデータ辞書78列 · 株価 | 月1回の収集 vs 毎日の収集（誤差） | アバボット |
| [04](04_analysis_concepts.ja.html) | 銀行の顧客 | テストの点数で選んだk=15 vs 学習の点数99.8%のk=1 | ショウジョウバエ |
| [05](05_preprocessing.ja.html) | 銀行の顧客 | Unknownのカテゴリを残す vs 行を削除 | 引き分け |
| [06](06_knn_svm.ja.html) | 銀行の顧客 | 標準化したSVM vs そのままのSVM（再現率） | ショウジョウバエ |
| [07](07_model_evaluation.ja.html) | 旅行者保険63,326件 | ロジスティック vs「全員請求なし」 | 条件付き |
| [08](08_midterm_review.ja.html) | — | 中間点検：教材35問 · 計算7問 | — |
| [09](09_regression.ja.html) | ショッピングモール1,000人 · 保険 | 線形 vs KNN回帰（外挿MAE） | ショウジョウバエ |
| [10](10_logistic_tree.ja.html) | 銀行の顧客 · 保険 · 倒産6,819社 | 基本特徴量3個 vs 作った特徴量6個（R²） | アバボット |
| [11](11_deep_learning_timeseries.ja.html) | 株価 2013〜2019 | 「明日 = 今日」 vs AR(10)（MAE） | ショウジョウバエ |
| [12](12_visualization.ja.html) | 保険 · 株価 · 国際指標 | 中央値 vs 平均（MAE / RMSE） | 条件付き |
| [13](13_robo_advisor.ja.html) | 株価 2013〜2019 | 買って保有 vs 移動平均のクロス（Amazon / ビットコイン） | 条件付き |
| [14](14_security_quality.ja.html) | 保険 · 元データ全体 | まとめが少ない非識別化 vs 大きくまとめた非識別化（危険人数） | アバボット |
| [15](15_final_review.ja.html) | — | 期末点検：教材30問 · 計算6問 | — |

対決の結果は ショウジョウバエ6 · 算盤ボット3 · 条件付き3 · 引き分け1 で、「疑うだけなら勝つ」という誤解が生まれないよう分けました。

## 各回ページの構成

3D本社タワー → 表紙 → ヒーロー → **初めての方へ — このページを3行で** → 研究室のメンバー → なぜこのテーマか → 段階 ①②③ → **一目で見るダッシュボード** → 対決 → まとめ → アウトロ → 知識索引 → オントロジー・書誌パッケージ → フッター。

段階ごとに：この段階で持ち帰る一つのこと · なぜこの方法を使うのか · **数式が苦手な助手が代わりに質問します**（学校の数学の単元 → 式の部品の表 → 数字で一度やってみる） · 日常でいえば | データ分析では · 段階の会話 · 実験 · 解き方と限界 · 業務で使うとき · 折りたたんだPythonコード · 確認クイズ（段階③には**AIの判断**問題1問）。

画面はすべて白背景で、各ページは外部ファイルなしで開きます（フォントと3Dだけ CDN）。

## 実習ノートブックと講師用ガイド

- **回ごとのColabノートブック** `notebooks/` — 13個（01〜07、09〜14）。ページの実験・対決の数字を同じデータ・同じシード（42）で計算し直せ、実行結果まで保存されています。各ページの3行要約ボックスとコードボックスに「Colabで開く」リンクがあります。
  例：[01 ノートブックをColabで開く](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **講師用の進行ガイド** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100分基準の進行順、回ごとの3行要約・段階ごとの要点・対決の設定・板書の文・元データと違う箇所。

## 実際にやってみるデータ分析編（独立コンテンツ）

講義の回とは別に、fintech-data の実習コードを**自分で動かし、結果を読む**シリーズです。

| 編 | ページ | コード・データ | 画像の指示文 |
|---|---|---|---|
| #01 · 公開金融データのコード6個を読み込む | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ja.html) | [`hands_on/01/`](hands_on/01/) — Revolution〜Revolution6をコードA〜Fの名前でコピー、原本・実行版ノートブック・データ | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01は、研究室のメンバーが二つのチーム（ショウジョウバエチーム：ショウジョウバエ研究員・シア・ハル・X2 ／ 算盤ボットチーム：算盤ボット・モア・X1・X3）に分かれ、グループ発表・個人発表・可視化対決・相談で進め、博士が審判を務めます。ラウンドごとに、コードがすること・データの要約・実行結果・AI判断コーナー・確認クイズがあります。

## レビュー反映

- **教育法スキル（原理先行の教育法）レビュー：** AI判断問題13問、記号の読み方（Σ・e・φ・σ・R²など）、手計算の例の補強 — `src/pages/_teaching.py`
- **ペルソナ監査（persona-review）：** コード例の誤りを修正、ダッシュボードのラベルの重なりを修正、実行可能なColabノートブック・講師用ガイドを追加、スマートフォン（幅700px以下）・データ節約モードでは3Dタワーをボタンを押したときだけ読み込むよう変更

## 元データと違えて書いた箇所（主な項目）

| 回 | 元データ | このシリーズ |
|---|---|---|
| 5·6·9·10 | 魚・ワイン・スズキの実習データ | fintech-dataの銀行顧客・保険・マーケティングデータで同じ過程 |
| 11 | yfinanceのPayPal株価（実行時点ごとに変わる） | リポジトリ内の株価 2013〜2019 + 「明日 = 今日」を基準比較に追加 |
| 7 | 保険請求の事例「正解率 77% → 97%」 | 同じデータで「全員請求なし」が98.5%のため、再現率・AUCで説明 |
| 7 | 銀行の離脱比率 99:1 | 実際は 84:16（8,500 : 1,627） |
| 3·4·5 | 問題演習の正解表示が解説と異なる問題 | 8回目の中間点検で修正 |
| 回番号 | 原稿 8〜13回目 | このシリーズ 9〜14回目（8回目に中間点検） |

詳細は各ページのフッターの「元データと違えて書いた箇所」にあります。金融の回（11・13）と株価の実験は**教育用であり、投資助言ではありません。**

## ファイル

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 再ビルドする

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 表紙の絵を入れる

Gensparkで受け取った絵をリポジトリのルートにある`incoming/`フォルダに`cover_00.png`〜`cover_15.png`の名前で入れて：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出典

- 安相善（2024）．フィンテックデータ分析の基礎 1〜13回目の講義原稿 v1.0〜1.1（NCSフィンテックデータ分析 2001010802_19v2）．
- 実習データ：fintech-data、Revolution〜Revolution6、https://github.com/fintech-data

---

文・安相善（[www.ahnboat.xyz](https://www.ahnboat.xyz)）・(株)M-Robo 代表

キャラクター（博士・助手（ハル）・ショウジョウバエ研究員・算盤ボット・シア・モア・X1〜X3）の名前・設定・絵の著作権は安相善（個人）にあり、許可なく使用できません。絵：キャラクターパック（fruitfly-lab-expressions @ 86d04ac、ahnboat_lab_explainer キャラクターパック）。

---

<a id="uz"></a>

# Fintech maʼlumot tahlili asoslari — tadqiqot laboratoriyasi sharhi

![Fintech ma'lumot tahlili asoslari mundarija ekrani](assets/og_series.jpg)

> Fintech kompaniyasining ma'lumoti qayerdan keladi, qanday tozalanadi, nimani bashorat qiladi va qanday himoyalanadi?

Bu seriya "Fintech ma'lumot tahlili asoslari" 1–13-dars matni asosida **noekspertlar uchun tadqiqot laboratoriyasi sharhi sahifalari** sifatida qayta yaratilgan. 8-dars (oraliq) va 15-dars (yakuniy) da xulosa va test qo'shilgan, shuning uchun jami **15 dars**. Doktor · yordamchi (Haru) · meva pashshasi tadqiqotchisi · AbaBot olib boradi; bellashuvda stajyor Sia va Moa hakam, hali ochilmagan oila a'zolari X1, X2, X3 tomoshabin o'rnida.

Barcha tajriba, bellashuv va boshqaruv paneli **[fintech-data](https://github.com/fintech-data) dagi haqiqiy ochiq moliyaviy ma'lumot** bilan hisoblangan va bu repozitoriyning `data/` papkasiga nusxalangan.

- **Bu yerdan koʻring:** https://adminmrobo.github.io/fintech_data_analysis/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi nusxada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bu yerdan koʻring |
|---|---|---|
| 한국어 | `index.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Birinchi ekran — FinData Group Yeouido bosh ofis minorasi (3D)

Xayoliy fintech kompaniyasi **FinData Group (FinData Group)** Yeouido bosh ofisi **egizak minoralar**dan iborat. Gʻarbiy minorada 1–7-qavatlar (1-qism), sharqiy minoraning yuqori qismida 9–14-qavatlar (2-qism) va 15-qavatdagi kuzatuv maydoni bor; ikki binoni bogʻlovchi **8-qavatdagi osma koridor lounge**da oraliq nazorat oʻtkaziladi. Bir dars — bitta boʻlim, bitta boʻlim — bitta qavat.

| Qavat | Boʻlim | Sahifa |
|---|---|---|
| 15-qavat (sharqiy minora) | Kuzatuv maydoni · yakuniy takrorlash | 15 Yakuniy xulosa va test (9–14-darslar) |
| 14F | Axborot xavfsizligi va ma’lumot boshqaruvi markazi | 14 Ma'lumot xavfsizligi va sifatini boshqarish |
| 13F | Robo-maslahatchi bo‘limi | 13 Ma'lumotga asoslangan fintech xizmatini rejalashtirish |
| 12F | Ma'lumot vizualizatsiyasi studiyasi | 12 Fintech ma'lumotlarini vizualizatsiya qilish |
| 11F | Bozor ma’lumotlari laboratoriyasi | 11 Chuqur oʻqitish modellari va vaqt qatorlari tahlili |
| 10F | Kredit riskini modellashtirish xonasi | 10 Regressiya modellari (2) — logistik, qaror daraxti, xususiyat muhandisligi |
| 9F | Sugʻurta narxlash jamoasi | 09 Regressiya modellari (1) |
| 8-qavat (osma koridor) | Oraliq nazorat lounge'i | 08 Oraliq xulosa va test (1–7-darslar) |
| 7F | Model tekshiruv xonasi | 07 Ma'lumot tahlili modellarini baholash |
| 6F | Mijoz ketishini tahlil qilish jamoasi | 06 Ma'lumot tahlili amaliyoti — KNN·SVM·bo'lish·standartlashtirish |
| 5F | Ma'lumotni oldindan ishlash markazi | 05 Tasniflash modellari (1) — Colab va qayta ishlash |
| 4F | Tahlil vositalari xizmati | 04 Ma'lumot tahlili tushunchalarini tushunish |
| 3F | Ma'lumotlar rejalashtirish xonasi | 03 Ma'lumot tahlilига tayyorgarlik — yigʻish rejasi |
| 2F | Ma'lumot yigʻish jamoasi | 02 Fintech ma'lumotlarini yigʻish texnologiyasi |
| 1F | Fintech strategik rejalashtirish xonasi | 01 Fintech sanoatini tushunish va fintech ma'lumoti |
| L | Lobbi · axborot stoli | Mundarija |

Muqovaning 16 ta rasmi barchasi 16 bitli piksel sanʼatida. 3D tasvirni three.js (jsdelivr CDN) chizadi. Yuklanmasa, oʻng tomondagi yoʻriqnoma bilan ham yurish mumkin. Kompaniya va filial sozlamalari tushuntirish uchun oʻylab topilgan.

## Tuzilma va bellashuv

| Sahifa | Amaliy ma'lumot | Bellashuv | Natija |
|---|---|---|---|
| [01](01_fintech_industry.uz.html) | Bank mijozlari 10 127 kishi | Xatti-harakat 1 ustun va demografiya 16 ustun (AUC) | Pashsha |
| [02](02_data_collection.uz.html) | Sug'urta 1 338 kishi · fishing 1 353 ta | Tekshirilgan 600 ta va yorliq xatosi 947 ta (qamrov) | Pashsha |
| [03](03_collection_plan.uz.html) | Kredit ma'lumoti lugʻati 78 ustun · aksiya narxi | Oyiga 1 marta yigʻish va har kuni yigʻish (xato) | AbaBot |
| [04](04_analysis_concepts.uz.html) | Bank mijozi | Test ballari bo'yicha tanlangan k=15 va o'quv ballari 99.8% bo'lgan k=1 | Pashsha |
| [05](05_preprocessing.uz.html) | Bank mijozi | Unknown toifasini saqlash va qatorlarni o'chirish | Durrang |
| [06](06_knn_svm.uz.html) | Bank mijozi | Standartlashtirilgan SVM va standartlashtirilmagan SVM (qamrov) | Pashsha |
| [07](07_model_evaluation.uz.html) | Sayohat sug'urtasi 63 326 ta | Logistik va "hech kim da'vo qilmaydi" taqqoslash | Shartli |
| [08](08_midterm_review.uz.html) | — | Oraliq nazorat: darslik 35 savol · hisob 7 masala | — |
| [09](09_regression.uz.html) | Onlayn do'kon 1 000 kishi · sug'urta | Chiziqli va KNN regressiya (ekstrapolyatsiya MAE) | Pashsha |
| [10](10_logistic_tree.uz.html) | Bank mijozlari · sug'urta · bankrotlik 6 819 ta kompaniya | Asosiy 3 xususiyat va yaratilgan 6 xususiyat (R²) | AbaBot |
| [11](11_deep_learning_timeseries.uz.html) | Aksiya narxi 2013–2019 | "Ertaga = bugun" va AR(10) (MAE) | Pashsha |
| [12](12_visualization.uz.html) | Sugʻurta · aksiya narxi · xalqaro koʻrsatkichlar | Mediana va oʻrtacha (MAE / RMSE) | Shartli |
| [13](13_robo_advisor.uz.html) | Aksiya narxi 2013–2019 | Ushlab turish va harakatlanuvchi oʻrtacha kesishmasi (Amazon / Bitcoin) | Shartli |
| [14](14_security_quality.uz.html) | Sugʻurta · barcha asl ma'lumotlar | Kam guruhlangan va koʻp guruhlangan shaxssizlantirish (xavfli shaxslar soni) | AbaBot |
| [15](15_final_review.uz.html) | — | Yakuniy nazorat: darslik 30 savol · hisob 6 masala | — |

Bellashuv natijasi: meva pashshasi 6 · AbaBot 3 · shartli 3 · durang 1 — "faqat shubhalansangiz yutasiz" degan tushuncha paydo bo'lmasligi uchun ajratilgan.

## Har bir dars sahifasining tuzilmasi

3D bosh ofis minorasi → muqova → kirish → **Yangi kelganlarga — bu sahifani 3 qatorda** → laboratoriya a'zolari → nega bu mavzu → bosqichlar ①②③ → **bir qarashda boshqaruv paneli** → bellashuv → xulosa → xayrlashuv → bilimlar indeksi → ontologiya·bibliografiya toʻplami → pastki qism.

Har bir bosqichda: bu bosqichdan bitta narsa · nega bu usul · **matematik formulalardan qiynaladigan yordamchi nima deb soʻraydi** (maktab matematikasi → formula boʻlaklari jadvali → raqamlar bilan bir marta hisoblash) · kundalik hayotda | ma'lumot tahlilida · bosqich suhbati · tajriba · yechim va cheklovlar · ishda qoʻllash · yopiq Python kodi · tekshiruv testi (③ bosqichida **AI hukmi** savoli bor).

Barcha ekranlar oq fonda, har bir sahifa tashqi fayllarsiz ochiladi (faqat shrift va 3D CDN orqali).

## Amaliy noutbuklar va oʻqituvchi qoʻllanmasi

- **Darsma-dars Colab daftarlari** `notebooks/` — 13 ta (01–07, 09–14). Sahifadagi tajriba va bellashuv raqamlari bir xil ma'lumot va bir xil seed (42) bilan qayta hisoblanadi, ijro natijalari ham saqlangan. Har bir sahifadagi 3 qatorli xulosa va kod qutisida "Colab'da ochish" havolasi bor.
  Masalan: [01 noutbuk Colabda ochish](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Oʻqituvchi uchun dars rejasi** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100 daqiqalik tartib, har bir dars uchun 3 qatorli xulosa, bosqich asosiy jumlalari, bellashuv sozlamasi, taxtaga yoziladigan jumlalar, asl ma'lumotdan farq qilgan joylar.

## Haqiqiy ma'lumot tahlili amaliyoti (mustaqil kontent)

Dars boʻlimlaridan alohida, fintech-data amaliy kodlarini **oʻzingiz ishga tushirib, natijasini oʻqish** seriyasi.

| Qism | Sahifa | Kod · ma'lumot | Rasm koʻrsatmasi |
|---|---|---|---|
| #01 · Ochiq moliyaviy ma'lumot kodlarini yuklash (6 ta) | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.uz.html) | [`hands_on/01/`](hands_on/01/) — Revolution–Revolution6 ni A–F kod nomlari bilan nusxalash, asl nusxa, ishga tushirilgan noutbuk va ma'lumot | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 laboratoriya a'zolari ikki jamoaga boʻlinib (Pashsha jamoasi: Meva pashshasi tadqiqotchisi · Sia · Haru · X2 / AbaBot jamoasi: AbaBot · Moa · X1 · X3) guruh taqdimoti, yakka taqdimot, vizualizatsiya bellashuvi va maslahat bilan oʻtadi, Doktor hakamlik qiladi. Har bir raundda kod nima qilishi · ma'lumot xulosasi · ishga tushirish natijasi · AI hukmi burchagi · tekshiruv testi bor.

## Sharhlar natijasi

- **Oʻqitish usuli (avval tamoyil) sharhi:** AI hukmi savollari 13 ta, belgilarni oʻqish (Σ·e·φ·σ·R² va boshqalar), qoʻl hisobi misollari kuchaytirildi — `src/pages/_teaching.py`
- **Persona auditi (persona-review):** kod misollaridagi xatolar tuzatildi, boshqaruv panelidagi yorliqlar ustma-ust tushishi tuzatildi, ishlaydigan Colab noutbuk va oʻqituvchi qoʻllanmasi qoʻshildi, mobil (kengligi 700px va pastda) va ma'lumot tejash rejimida 3D minora faqat tugma bosilganda yuklanadi

## Asl ma'lumotdan farq qilgan joylar (asosiy bandlar)

| Dars | Asl ma'lumot | Bu seriya |
|---|---|---|
| 5·6·9·10 | Baliq·sharob·bass amaliy ma'lumoti | fintech-data bank mijozlari·sugʻurta·marketing ma'lumoti bilan xuddi shu jarayon |
| 11 | yfinance PayPal aksiya narxi (har ishga tushirishda oʻzgaradi) | Repodagi 2013–2019 yillar aksiyasi + "ertaga = bugun" asosidagi taqqoslash qo'shildi |
| 7 | Sug'urta da'vosi misoli "aniqlik 77% → 97%" | Bir xil ma'lumotda "hech kim da'vo qilmaydi" 98.5% bo'lgani uchun eslatma va AUC bilan tushuntirildi |
| 7 | Bank ketish nisbati 99:1 | Haqiqiy 84:16 (8 500 : 1 627) |
| 3·4·5 | Test savoli javob belgisi izohdan farq qiladigan savol | 8-darsdagi oraliq nazoratda tuzatildi |
| Dars raqami | Matn 8–13-darslar | Bu seriya 9–14-darslar (8-darsga oraliq nazorat) |

Batafsil ma'lumot har bir sahifa pastidagi "asl ma'lumotdan farqli joylar"da. Moliyaviy darslar (11 va 13) va aksiya tajribalari **o'quv maqsadida, investitsiya bo'yicha maslahat emas.**

## Fayllar

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Qayta yigʻish

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Muqova rasmini qoʻshish

Genspark'dan olingan rasmlarni repozitoriy ildizidagi `incoming/` papkasiga `cover_00.png` ~ `cover_15.png` nomlari bilan joylang va:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Manba

- Ahn Sangsun (2024). Fintech ma'lumot tahlili asoslari, 1–13-dars matni v1.0–1.1 (NCS Fintech ma'lumot tahlili 2001010802_19v2).
- Amaliy ma'lumot: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Matn · Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo kompaniyasi rahbari

Qahramonlar (Doktor · yordamchi (Haru) · Meva pashshasi tadqiqotchisi · AbaBot · Sia · Moa · X1–X3) nomlari, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga (shaxsan) tegishli, ruxsatsiz ishlatib boʻlmaydi. Rasmlar: qahramon paketi (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer qahramon paketi).

---

<a id="ru"></a>

# Основы анализа финтех-данных — комментарии лаборатории

![Оглавление серии Основы анализа финтех-данных](assets/og_series.jpg)

> Откуда берутся данные финтех-компании, как их очищают, что они предсказывают и как их защищают?

Эта серия переписывает конспект «Основы анализа финтех-данных», раунды 1–13, в **лабораторный разбор для читателей без технического образования**. Вставлены итоговые резюме и тесты на раунде 8 (промежуточный) и раунде 15 (итоговый) — **всего 15 раундов**. Ведут Доктор, ассистент (Хару), Исследователь-дрозофила и АбаБот; в поединках стажёры Сия и Моа судят, а ещё не раскрытые сотрудники X1, X2 и X3 сидят в зале.

Все эксперименты, поединки и панели посчитаны на **реальных открытых финансовых данных [fintech-data](https://github.com/fintech-data)**, скопированных в папку `data/` этого репозитория.

- **Открыть сразу:** https://adminmrobo.github.io/fintech_data_analysis/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Как выбрать: в меню вверху страницы — поле выбора языка 🌐, или нижний правый баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте в конец адреса, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Первый экран — головной офис группы FinData в Ёидо (3D)

Головной офис вымышленной финтех-компании **FinData Group** в Ёидо — **башни-близнецы**. В западном корпусе этажи 1–7 (часть 1), в восточном корпусе высокие этажи 9–14 (часть 2) и смотровая площадка на 15 этаже, а на 8 этаже, в **скайбридж-лаундже**, соединяющем корпуса, проходит промежуточная проверка. Один раунд — один отдел, один отдел — один этаж.

| Этаж | Отдел | Стр. |
|---|---|---|
| 15F (восточный корпус) | Смотровая площадка · итоговая проверка | 15 Итоговое резюме и тест (раунды 9–14) |
| 14F | Центр информационной безопасности и управления данными | 14 Безопасность и управление качеством данных |
| 13F | Подразделение робо-советников | 13 Проектирование финтех-сервисов на основе данных |
| 12F | Студия визуализации данных | 12 Визуализация финтех-данных |
| 11F | Лаборатория рыночных данных | 11 Модели глубокого обучения и анализ временных рядов |
| 10F | Лаборатория моделирования кредитного риска | 10 Модели регрессии (2) — логистическая, деревья решений, инжиниринг признаков |
| 9F | Отдел ценообразования страхования | 09 Модели регрессии (1) |
| 8F (скайбридж) | Зал промежуточной проверки | 08 Промежуточное резюме и тест (раунды 1–7) |
| 7F | Зал проверки моделей | 07 Оценка моделей анализа данных |
| 6F | Отдел анализа оттока клиентов | 06 Практика анализа данных — KNN, SVM, разбиение, стандартизация |
| 5F | Центр предобработки данных | 05 Модели классификации (1) — Colab и предобработка |
| 4F | Отдел поддержки аналитических инструментов | 04 Понятия анализа данных |
| 3F | Отдел планирования данных | 03 Подготовка к анализу — план сбора |
| 2F | Команда сбора данных | 02 Технологии сбора финтех-данных |
| 1F | Отдел стратегического планирования финтеха | 01 Понимание финтех-индустрии и финтех-данных |
| L | Холл · стойка информации | Оглавление |

Все 16 обложек — пиксель-арт 16-бит. 3D рисуется через three.js (CDN jsdelivr). Если его не удалось загрузить, переходить можно и по указателю справа. Настройки компании и филиалов — вымышленные, для пояснения.

## Состав и поединки

| Стр. | Учебные данные | Поединки | Результаты |
|---|---|---|---|
| [01](01_fintech_industry.ru.html) | 10 127 клиентов банка | Поведение 1 столбец против демографии 16 столбцов (AUC) | Дрозофила |
| [02](02_data_collection.ru.html) | Страхование 1 338 человек · фишинг 1 353 записи | Проверено 600 записей против 947 ошибок меток (полнота) | Дрозофила |
| [03](03_collection_plan.ru.html) | 78 столбцов данных о кредитах · цены акций | Сбор раз в месяц против ежедневного (погрешность) | АбаБот |
| [04](04_analysis_concepts.ru.html) | Клиенты банка | k=15 по баллу на контроле против 99,8% на обучении при k=1 | Дрозофила |
| [05](05_preprocessing.ru.html) | Клиенты банка | Сохранить категорию Unknown против удаления строк | Ничья |
| [06](06_knn_svm.ru.html) | Клиенты банка | SVM со стандартизацией против без неё (полнота) | Дрозофила |
| [07](07_model_evaluation.ru.html) | 63 326 случаев страхования путешествий | Логистическая регрессия против «никто не обращается» | Условно |
| [08](08_midterm_review.ru.html) | — | Промежуточная проверка: 35 вопросов из учебника · 7 расчётных задач | — |
| [09](09_regression.ru.html) | 1 000 клиентов магазина · страхование | Линейная против KNN-регрессии (экстраполяция MAE) | Дрозофила |
| [10](10_logistic_tree.ru.html) | Клиенты банка · страхование · дефолт 6 819 компаний | 3 базовых признака против 6 созданных (R²) | АбаБот |
| [11](11_deep_learning_timeseries.ru.html) | Цены акций 2013–2019 | «Завтра = сегодня» против AR(10) (MAE) | Дрозофила |
| [12](12_visualization.ru.html) | Страхование · цены акций · международные показатели | Медиана против среднего (MAE / RMSE) | Условно |
| [13](13_robo_advisor.ru.html) | Цены акций 2013–2019 | Купить и держать против пересечения скользящих средних (Amazon / биткоин) | Условно |
| [14](14_security_quality.ru.html) | Страхование · полный исходный набор | Слабое обезличивание против сильного (количество людей под риском) | АбаБот |
| [15](15_final_review.ru.html) | — | Итоговая проверка: 30 вопросов из учебника · 6 расчётных задач | — |

Итоги поединков: дрозофила 6 · АбаБот 3 · условно 3 · ничья 1. Чтобы не возникало вывода «достаточно сомневаться, чтобы выиграть», результаты разделены по критериям.

## Структура страниц раундов

3D-головной офис → обложка → герой → **Для тех, кто пришёл впервые — эта страница в 3 строках** → команда лаборатории → почему эта тема → этапы ①②③ → **Панель одним взглядом** → поединок → итоги → заключение → индекс знаний → пакет онтологии и библиографии → нижний колонтитул.

На каждом этапе: главная мысль этапа · почему выбран этот метод · **ассистент, который не любит математические формулы, задаёт вопросы за вас** (школьный раздел математики → таблица частей формулы → разобрать на числах) · в быту это · в анализе данных · беседа этапа · эксперимент · разбор и ограничения · как применить на работе · свёрнутый код на Python · вопросы для проверки (на этапе ③ — один вопрос **Суждение ИИ**).

Все экраны на белом фоне, каждая страница открывается без внешних файлов (CDN только для шрифтов и 3D).

## Практические ноутбуки и руководство для преподавателя

- **Ноутбуки Colab по раундам** `notebooks/` — 13 шт. (01–07, 09–14). Они пересчитывают цифры экспериментов и поединков на страницах на тех же данных и с тем же seed (42), сохранённые результаты выполнения тоже есть. В поле «3 строки» и в блоках кода на каждой странице есть ссылка «Открыть в Colab».
  Пример: [Открыть ноутбук 01 в Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Руководство для ведущего** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — порядок проведения на 100 минут, 3 строки и ключевые этапы по раундам, настройки поединков, фразы для доски, что записано иначе, чем в исходных данных.

## Практика анализа данных своими руками (отдельный материал)

Отдельная серия, не связанная с раундами курса: вы **сами запускаете** код практики fintech-data и **читаете результат**.

| Часть | Страница | Код · данные | Описание изображения |
|---|---|---|---|
| #01 · Загрузка 6 открытых финансовых наборов данных | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ru.html) | [`hands_on/01/`](hands_on/01/) — скопировать Revolution–Revolution6 под именами код A–F, оригиналы, исполняемый ноутбук, данные | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 проходит так: сотрудники лаборатории делятся на две команды (команда дрозофилы: Исследователь-дрозофила · Сия · Хару · X2 / команда АбаБота: АбаБот · Моа · X1 · X3), проводят групповые и индивидуальные выступления, визуальный поединок и консультации, а Доктор судит. В каждом раунде есть: что делает код · сводка данных · результат выполнения · угол суждения ИИ · вопросы для проверки.

## Учтённые замечания

- **Проверка по методике обучения (сначала принцип):** 13 вопросов «Суждение ИИ», разбор чтения обозначений (Σ, e, φ, σ, R² и т. д.), добавлены расчёты вручную — `src/pages/_teaching.py`
- **Аудит персонажей (persona-review):** исправлены ошибки в примерах кода, исправлено наложение подписей на панелях, добавлены работающие ноутбуки Colab и руководство для преподавателя; на телефоне (ширина ≤ 700px) и в режиме экономии трафика 3D-башня загружается только по нажатию кнопки

## Где записано иначе, чем в исходных данных (основное)

| Раунд | Исходные данные | Эта серия |
|---|---|---|
| 5·6·9·10 | Учебные данные с рыбой, вином и окунем | Тот же ход работы на данных fintech-data: банк, страхование, маркетинг |
| 11 | Цены PayPal через yfinance (меняются при каждом запуске) | Цены 2013–2019 из репозитория + добавлено сравнение с «завтра = сегодня» |
| 7 | Пример страховых выплат «точность 77% → 97%» | На тех же данных «никто не обращается» даёт 98,5%, поэтому объяснено через полноту и AUC |
| 7 | Доля ухода клиентов банка 99:1 | Фактически 84:16 (8 500 : 1 627) |
| 3·4·5 | Вопрос, где отмеченный правильный ответ в тесте не совпадает с разбором | Исправлено на промежуточной проверке раунда 8 |
| Номер раунда | Раунды 8–13 конспекта | Раунды 9–14 этой серии (промежуточная проверка на раунде 8) |

Подробности — в блоке «Где записано иначе, чем в исходных данных» внизу каждой страницы. Финансовые раунды (11 и 13) и эксперименты с ценами акций **носят учебный характер и не являются инвестиционной консультацией.**

## Файлы

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Пересобрать

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Добавить изображения обложек

Поместите изображения, полученные от Genspark, в папку `incoming/` в корне репозитория под именами `cover_00.png` … `cover_15.png`, затем:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Источник

- Ан Сансон (2024). Основы анализа финтех-данных, конспекты лекций раундов 1–13, v1.0–1.1 (NCS финтех-анализ данных 2001010802_19v2).
- Учебные данные: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Текст · Ан Сансон ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · генеральный директор M-Robo

Имена, образы и рисунки персонажей (Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · Сия · Моа · X1–X3) принадлежат Ан Сансону (лицу) и не могут использоваться без разрешения. Изображения: набор персонажей (fruitfly-lab-expressions @ 86d04ac, набор персонажей ahnboat_lab_explainer).

---

<a id="vi"></a>

# Cơ sở phân tích dữ liệu fintech — Giải thích phòng nghiên cứu

![Màn hình mục lục Cơ sở phân tích dữ liệu fintech](assets/og_series.jpg)

> Dữ liệu của công ty fintech đến từ đâu, được làm sạch thế nào, dự đoán điều gì và được bảo vệ ra sao?

Chuỗi này dựng lại bản thảo bài giảng 「Cơ sở phân tích dữ liệu fintech」 bài 1~13 thành **trang giải thích phòng nghiên cứu cho người không chuyên**. Có kiểm tra giữa kỳ (bài 8) và tổng kết cuối kỳ (bài 15) xen kẽ, nên **tổng cộng 15 bài**. Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt; trong các đối đầu, thực tập sinh Sia và Moa làm trọng tài, còn các thành viên X1·X2·X3 chưa công bố ngồi ghế khán giả.

Mọi thí nghiệm, đối đầu và bảng điều khiển đều được tính từ **dữ liệu tài chính công khai thật của [fintech-data](https://github.com/fintech-data)**, đã sao chép vào thư mục `data/` của kho này.

- **Xem ngay:** https://adminmrobo.github.io/fintech_data_analysis/index.vi.html

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Màn hình đầu — tòa tháp trụ sở Yeouido của FinData Group (3D)

Trụ sở Yeouido của công ty fintech giả định **FinData Group** là **tòa tháp đôi**. Tòa Tây có tầng 1~7 (Phần 1), cánh Đông có tầng 9~14 (Phần 2) và đài quan sát tầng 15, còn **sảnh cầu nối tầng 8** nối hai cánh là nơi kiểm tra giữa kỳ. Mỗi bài tương ứng một phòng ban, mỗi phòng ban một tầng.

| Tầng | Phòng ban | Trang |
|---|---|---|
| 15F (cánh Đông) | Đài quan sát · kiểm tra cuối kỳ | 15 Tổng kết cuối kỳ và câu đố (bài 9~14) |
| 14F | Trung tâm bảo mật thông tin·quản trị dữ liệu | 14 Bảo mật và quản lý chất lượng dữ liệu |
| 13F | Bộ phận robo-advisor | 13 Lập kế hoạch dịch vụ fintech dựa trên dữ liệu |
| 12F | Studio trực quan hóa dữ liệu | 12 Trực quan hóa dữ liệu fintech |
| 11F | Phòng dữ liệu thị trường | 11 Mô hình học sâu và phân tích dữ liệu chuỗi thời gian |
| 10F | Phòng mô hình hóa rủi ro tín dụng | 10 Mô hình hồi quy (2) — logistic·cây quyết định·kỹ thuật đặc trưng |
| 9F | Đội định giá bảo hiểm | 09 Mô hình hồi quy (1) |
| 8F (sảnh cầu nối) | Sảnh kiểm tra giữa kỳ | 08 Tổng kết giữa kỳ và câu đố (bài 1~7) |
| 7F | Phòng kiểm định mô hình | 07 Đánh giá mô hình phân tích dữ liệu |
| 6F | Nhóm phân tích rời bỏ khách hàng | 06 Thực hành phân tích dữ liệu — KNN·SVM·chia tập·chuẩn hóa |
| 5F | Trung tâm tiền xử lý dữ liệu | 05 Mô hình phân loại (1) — Colab và tiền xử lý |
| 4F | Phòng hỗ trợ công cụ phân tích | 04 Hiểu khái niệm phân tích dữ liệu |
| 3F | Phòng kế hoạch dữ liệu | 03 Chuẩn bị phân tích dữ liệu — kế hoạch thu thập |
| 2F | Nhóm thu thập dữ liệu | 02 Kỹ thuật thu thập dữ liệu fintech |
| 1F | Phòng Chiến lược Fintech | 01 Hiểu ngành fintech và dữ liệu fintech |
| L | Sảnh · bàn hướng dẫn | Mục lục |

16 ảnh bìa đều là pixel art 16-bit. Phần 3D được vẽ bằng three.js (CDN jsdelivr). Nếu không tải được, vẫn có thể di chuyển bằng bảng chỉ dẫn bên phải. Thiết lập công ty·chi nhánh chỉ là thiết lập minh họa giả định.

## Cấu trúc và đối đầu

| Trang | Dữ liệu thực hành | Đối đầu | Kết quả |
|---|---|---|---|
| [01](01_fintech_industry.vi.html) | Ngân hàng 10.127 khách | Hành vi 1 cột vs nhân khẩu 16 cột (AUC) | Ruồi giấm |
| [02](02_data_collection.vi.html) | Bảo hiểm 1.338 người · phishing 1.353 website | 600 hồ sơ kiểm tra vs 947 lỗi nhãn (độ nhạy) | Ruồi giấm |
| [03](03_collection_plan.vi.html) | Từ điển khoản vay 78 cột · giá cổ phiếu | Thu thập hằng tháng vs hằng ngày (sai số) | AbaBot |
| [04](04_analysis_concepts.vi.html) | Khách ngân hàng | k=15 chọn theo điểm kiểm tra vs k=1 điểm học 99,8% | Ruồi giấm |
| [05](05_preprocessing.vi.html) | Khách ngân hàng | Giữ danh mục Unknown vs xóa hàng | Hòa |
| [06](06_knn_svm.vi.html) | Khách ngân hàng | SVM có chuẩn hóa vs SVM thô (độ nhạy) | Ruồi giấm |
| [07](07_model_evaluation.vi.html) | Bảo hiểm du lịch 63.326 hồ sơ | Logistic vs "tất cả đều không yêu cầu" | Có điều kiện |
| [08](08_midterm_review.vi.html) | — | Kiểm tra giữa kỳ: 35 câu giáo án · 7 bài toán | — |
| [09](09_regression.vi.html) | Trung tâm thương mại 1.000 người · bảo hiểm | Hồi quy tuyến tính vs KNN (MAE ngoại suy) | Ruồi giấm |
| [10](10_logistic_tree.vi.html) | Khách ngân hàng · bảo hiểm · 6.819 công ty vỡ nợ | 3 đặc trưng gốc vs 6 đặc trưng tạo ra (R²) | AbaBot |
| [11](11_deep_learning_timeseries.vi.html) | Giá cổ phiếu 2013~2019 | "Ngày mai = hôm nay" vs AR(10) (MAE) | Ruồi giấm |
| [12](12_visualization.vi.html) | Bảo hiểm · giá cổ phiếu · chỉ số quốc tế | Trung vị vs trung bình (MAE / RMSE) | Có điều kiện |
| [13](13_robo_advisor.vi.html) | Giá cổ phiếu 2013~2019 | Giữ mua vs giao cắt trung bình động (Amazon / Bitcoin) | Có điều kiện |
| [14](14_security_quality.vi.html) | Bảo hiểm · toàn bộ dữ liệu gốc | Khử định danh ít gộp vs gộp mạnh (số người rủi ro) | AbaBot |
| [15](15_final_review.vi.html) | — | Kiểm tra cuối kỳ: 30 câu giáo án · 6 bài toán | — |

Kết quả đối đầu là Ruồi giấm 6 · AbaBot 3 · có điều kiện 3 · hòa 1, được tách ra để không tạo hiểu lầm rằng "chỉ cần nghi ngờ là thắng".

## Cấu trúc trang của từng bài

Tòa tháp 3D → bìa → phần mở đầu → **Dành cho người mới — trang này trong 3 dòng** → thành viên phòng nghiên cứu → vì sao chọn chủ đề này → các bước ①②③ → **Bảng điều khiển một lượt** → đối đầu → tổng kết → lời kết → chỉ mục tri thức → gói bản thể học·thư mục → chân trang.

Mỗi bước gồm: một điều cần mang theo · vì sao dùng phương pháp này · **Trợ lý không giỏi toán sẽ hỏi thay bạn về công thức** (đơn vị toán ở trường → bảng các mảnh công thức → thử một lần bằng số) · Quy đổi sang đời thường | Trong phân tích dữ liệu · hội thoại trong bước · thí nghiệm · cách giải và giới hạn · khi dùng trong công việc · mã Python gấp lại · câu đố kiểm tra (bước ③ có 1 câu **phán đoán của AI**).

Màn hình đều nền trắng, mỗi trang mở được mà không cần tệp ngoài (chỉ phông chữ và 3D dùng CDN).

## Sổ tay thực hành và hướng dẫn cho giảng viên

- **Sổ Colab theo từng bài** `notebooks/` — 13 sổ (01~07, 09~14). Tính lại các số liệu của thí nghiệm và đối đầu trong trang với cùng dữ liệu và cùng seed (42), có lưu cả kết quả chạy. Hộp 3 dòng tóm tắt và hộp mã của mỗi trang đều có liên kết 「Mở trong Colab」.
  Ví dụ: [Mở sổ 01 trong Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Hướng dẫn tiến hành cho giảng viên** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — thứ tự tiến hành theo 100 phút, tóm tắt 3 dòng từng bài, ý cốt lõi từng bước, thiết lập đối đầu, câu ghi bảng, chỗ khác dữ liệu gốc.

## Phần thực hành phân tích dữ liệu thật (nội dung độc lập)

Tách biệt với các bài học, đây là chuỗi **tự chạy mã thực hành fintech-data và đọc kết quả**.

| Phần | Trang | Mã·dữ liệu | Chỉ dẫn hình ảnh |
|---|---|---|---|
| #01 · Nạp 6 bộ mã dữ liệu tài chính công khai | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.vi.html) | [`hands_on/01/`](hands_on/01/) — sao chép Revolution~Revolution6 theo tên mã A~F, bản gốc·sổ đã chạy·dữ liệu | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 được tiến hành bằng cách chia thành hai đội (đội Ruồi giấm: Nhà nghiên cứu Ruồi giấm·Sia·Haru·X2 / đội AbaBot: AbaBot·Moa·X1·X3): báo cáo nhóm, báo cáo cá nhân, đối đầu trực quan hóa, tư vấn; Tiến sĩ làm trọng tài. Mỗi vòng có việc mã làm gì · tóm tắt dữ liệu · kết quả chạy · góc phán đoán của AI · câu đố kiểm tra.

## Phản hồi đã áp dụng

- **Rà soát kỹ năng sư phạm (nguyên tắc trước, sư phạm sau):** 13 câu phán đoán của AI, cách đọc ký hiệu (Σ·e·φ·σ·R² v.v.), bổ sung ví dụ tính tay — `src/pages/_teaching.py`
- **Kiểm toán persona (persona-review):** sửa lỗi ví dụ mã, sửa nhãn bảng điều khiển bị chồng lên nhau, thêm sổ Colab chạy được và hướng dẫn giảng viên, trên điện thoại (rộng ≤700px) hoặc chế độ tiết kiệm dữ liệu chỉ tải tòa tháp 3D khi bấm nút

## Chỗ viết khác dữ liệu gốc (các mục chính)

| Bài | Dữ liệu gốc | Chuỗi này |
|---|---|---|
| 5·6·9·10 | Dữ liệu thực hành cá·rượu vang·cá vược | Dữ liệu ngân hàng·bảo hiểm·tiếp thị của fintech-data theo cùng quy trình |
| 11 | Giá PayPal qua yfinance (thay đổi theo thời điểm chạy) | Giá cổ phiếu 2013~2019 trong kho + thêm so sánh với "ngày mai = hôm nay" |
| 7 | Ví dụ yêu cầu bảo hiểm "chính xác 77% → 97%" | Trên cùng dữ liệu, "không ai yêu cầu" đạt 98,5% nên giải thích bằng độ nhạy·AUC |
| 7 | Tỷ lệ rời bỏ ngân hàng 99:1 | Thực tế 84:16 (8,500 : 1,627) |
| 3·4·5 | Câu trong phần làm bài có đáp án đánh dấu khác lời giải | Đã sửa ở kiểm tra giữa kỳ bài 8 |
| Số bài | Bản thảo bài 8~13 | Bài 9~14 của chuỗi này (kiểm tra giữa kỳ ở bài 8) |

Chi tiết có trong mục "Chỗ viết khác dữ liệu gốc" ở chân trang từng trang. Các bài tài chính (11·13) và thí nghiệm giá cổ phiếu **chỉ mang tính giáo dục và không phải tư vấn đầu tư.**

## Tệp

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Build lại

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Đưa ảnh bìa vào

Đặt các ảnh nhận từ Genspark vào thư mục `incoming/` ở gốc kho với tên `cover_00.png` ~ `cover_15.png`, rồi:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Nguồn

- Ahn Sangsun (2024). Bản thảo bài giảng Cơ sở phân tích dữ liệu fintech bài 1~13 v1.0~1.1 (NCS Phân tích dữ liệu fintech 2001010802_19v2).
- Dữ liệu thực hành: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

Viết bởi Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · Giám đốc M-Robo

Tên, thiết lập và bản quyền hình vẽ của nhân vật (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Sia · Moa · X1~X3) thuộc về Ahn Sangsun (cá nhân), không được dùng khi chưa có sự đồng ý. Hình: bộ nhân vật (fruitfly-lab-expressions @ 86d04ac, bộ nhân vật ahnboat_lab_explainer).

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Fintech maʼlumot tahlili asoslari — tadqiqot laboratoriyasi sharhi

![Fintech ma'lumot tahlili asoslari mundarija ekrani](assets/og_series.jpg)

> Fintech kompaniyasining ma'lumoti qayerdan keladi, qanday tozalanadi, nimani bashorat qiladi va qanday himoyalanadi?

Bu seriya "Fintech ma'lumot tahlili asoslari" 1–13-dars matni asosida **noekspertlar uchun tadqiqot laboratoriyasi sharhi sahifalari** sifatida qayta yaratilgan. 8-dars (oraliq) va 15-dars (yakuniy) da xulosa va test qo'shilgan, shuning uchun jami **15 dars**. Doktor · yordamchi (Haru) · meva pashshasi tadqiqotchisi · AbaBot olib boradi; bellashuvda stajyor Sia va Moa hakam, hali ochilmagan oila a'zolari X1, X2, X3 tomoshabin o'rnida.

Barcha tajriba, bellashuv va boshqaruv paneli **[fintech-data](https://github.com/fintech-data) dagi haqiqiy ochiq moliyaviy ma'lumot** bilan hisoblangan va bu repozitoriyning `data/` papkasiga nusxalangan.

- **Bu yerdan koʻring:** https://adminmrobo.github.io/fintech_data_analysis/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi nusxada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bu yerdan koʻring |
|---|---|---|
| 한국어 | `index.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Birinchi ekran — FinData Group Yeouido bosh ofis minorasi (3D)

Xayoliy fintech kompaniyasi **FinData Group (FinData Group)** Yeouido bosh ofisi **egizak minoralar**dan iborat. Gʻarbiy minorada 1–7-qavatlar (1-qism), sharqiy minoraning yuqori qismida 9–14-qavatlar (2-qism) va 15-qavatdagi kuzatuv maydoni bor; ikki binoni bogʻlovchi **8-qavatdagi osma koridor lounge**da oraliq nazorat oʻtkaziladi. Bir dars — bitta boʻlim, bitta boʻlim — bitta qavat.

| Qavat | Boʻlim | Sahifa |
|---|---|---|
| 15-qavat (sharqiy minora) | Kuzatuv maydoni · yakuniy takrorlash | 15 Yakuniy xulosa va test (9–14-darslar) |
| 14F | Axborot xavfsizligi va ma’lumot boshqaruvi markazi | 14 Ma'lumot xavfsizligi va sifatini boshqarish |
| 13F | Robo-maslahatchi bo‘limi | 13 Ma'lumotga asoslangan fintech xizmatini rejalashtirish |
| 12F | Ma'lumot vizualizatsiyasi studiyasi | 12 Fintech ma'lumotlarini vizualizatsiya qilish |
| 11F | Bozor ma’lumotlari laboratoriyasi | 11 Chuqur oʻqitish modellari va vaqt qatorlari tahlili |
| 10F | Kredit riskini modellashtirish xonasi | 10 Regressiya modellari (2) — logistik, qaror daraxti, xususiyat muhandisligi |
| 9F | Sugʻurta narxlash jamoasi | 09 Regressiya modellari (1) |
| 8-qavat (osma koridor) | Oraliq nazorat lounge'i | 08 Oraliq xulosa va test (1–7-darslar) |
| 7F | Model tekshiruv xonasi | 07 Ma'lumot tahlili modellarini baholash |
| 6F | Mijoz ketishini tahlil qilish jamoasi | 06 Ma'lumot tahlili amaliyoti — KNN·SVM·bo'lish·standartlashtirish |
| 5F | Ma'lumotni oldindan ishlash markazi | 05 Tasniflash modellari (1) — Colab va qayta ishlash |
| 4F | Tahlil vositalari xizmati | 04 Ma'lumot tahlili tushunchalarini tushunish |
| 3F | Ma'lumotlar rejalashtirish xonasi | 03 Ma'lumot tahlilига tayyorgarlik — yigʻish rejasi |
| 2F | Ma'lumot yigʻish jamoasi | 02 Fintech ma'lumotlarini yigʻish texnologiyasi |
| 1F | Fintech strategik rejalashtirish xonasi | 01 Fintech sanoatini tushunish va fintech ma'lumoti |
| L | Lobbi · axborot stoli | Mundarija |

Muqovaning 16 ta rasmi barchasi 16 bitli piksel sanʼatida. 3D tasvirni three.js (jsdelivr CDN) chizadi. Yuklanmasa, oʻng tomondagi yoʻriqnoma bilan ham yurish mumkin. Kompaniya va filial sozlamalari tushuntirish uchun oʻylab topilgan.

## Tuzilma va bellashuv

| Sahifa | Amaliy ma'lumot | Bellashuv | Natija |
|---|---|---|---|
| [01](01_fintech_industry.uz.html) | Bank mijozlari 10 127 kishi | Xatti-harakat 1 ustun va demografiya 16 ustun (AUC) | Pashsha |
| [02](02_data_collection.uz.html) | Sug'urta 1 338 kishi · fishing 1 353 ta | Tekshirilgan 600 ta va yorliq xatosi 947 ta (qamrov) | Pashsha |
| [03](03_collection_plan.uz.html) | Kredit ma'lumoti lugʻati 78 ustun · aksiya narxi | Oyiga 1 marta yigʻish va har kuni yigʻish (xato) | AbaBot |
| [04](04_analysis_concepts.uz.html) | Bank mijozi | Test ballari bo'yicha tanlangan k=15 va o'quv ballari 99.8% bo'lgan k=1 | Pashsha |
| [05](05_preprocessing.uz.html) | Bank mijozi | Unknown toifasini saqlash va qatorlarni o'chirish | Durrang |
| [06](06_knn_svm.uz.html) | Bank mijozi | Standartlashtirilgan SVM va standartlashtirilmagan SVM (qamrov) | Pashsha |
| [07](07_model_evaluation.uz.html) | Sayohat sug'urtasi 63 326 ta | Logistik va "hech kim da'vo qilmaydi" taqqoslash | Shartli |
| [08](08_midterm_review.uz.html) | — | Oraliq nazorat: darslik 35 savol · hisob 7 masala | — |
| [09](09_regression.uz.html) | Onlayn do'kon 1 000 kishi · sug'urta | Chiziqli va KNN regressiya (ekstrapolyatsiya MAE) | Pashsha |
| [10](10_logistic_tree.uz.html) | Bank mijozlari · sug'urta · bankrotlik 6 819 ta kompaniya | Asosiy 3 xususiyat va yaratilgan 6 xususiyat (R²) | AbaBot |
| [11](11_deep_learning_timeseries.uz.html) | Aksiya narxi 2013–2019 | "Ertaga = bugun" va AR(10) (MAE) | Pashsha |
| [12](12_visualization.uz.html) | Sugʻurta · aksiya narxi · xalqaro koʻrsatkichlar | Mediana va oʻrtacha (MAE / RMSE) | Shartli |
| [13](13_robo_advisor.uz.html) | Aksiya narxi 2013–2019 | Ushlab turish va harakatlanuvchi oʻrtacha kesishmasi (Amazon / Bitcoin) | Shartli |
| [14](14_security_quality.uz.html) | Sugʻurta · barcha asl ma'lumotlar | Kam guruhlangan va koʻp guruhlangan shaxssizlantirish (xavfli shaxslar soni) | AbaBot |
| [15](15_final_review.uz.html) | — | Yakuniy nazorat: darslik 30 savol · hisob 6 masala | — |

Bellashuv natijasi: meva pashshasi 6 · AbaBot 3 · shartli 3 · durang 1 — "faqat shubhalansangiz yutasiz" degan tushuncha paydo bo'lmasligi uchun ajratilgan.

## Har bir dars sahifasining tuzilmasi

3D bosh ofis minorasi → muqova → kirish → **Yangi kelganlarga — bu sahifani 3 qatorda** → laboratoriya a'zolari → nega bu mavzu → bosqichlar ①②③ → **bir qarashda boshqaruv paneli** → bellashuv → xulosa → xayrlashuv → bilimlar indeksi → ontologiya·bibliografiya toʻplami → pastki qism.

Har bir bosqichda: bu bosqichdan bitta narsa · nega bu usul · **matematik formulalardan qiynaladigan yordamchi nima deb soʻraydi** (maktab matematikasi → formula boʻlaklari jadvali → raqamlar bilan bir marta hisoblash) · kundalik hayotda | ma'lumot tahlilida · bosqich suhbati · tajriba · yechim va cheklovlar · ishda qoʻllash · yopiq Python kodi · tekshiruv testi (③ bosqichida **AI hukmi** savoli bor).

Barcha ekranlar oq fonda, har bir sahifa tashqi fayllarsiz ochiladi (faqat shrift va 3D CDN orqali).

## Amaliy noutbuklar va oʻqituvchi qoʻllanmasi

- **Darsma-dars Colab daftarlari** `notebooks/` — 13 ta (01–07, 09–14). Sahifadagi tajriba va bellashuv raqamlari bir xil ma'lumot va bir xil seed (42) bilan qayta hisoblanadi, ijro natijalari ham saqlangan. Har bir sahifadagi 3 qatorli xulosa va kod qutisida "Colab'da ochish" havolasi bor.
  Masalan: [01 noutbuk Colabda ochish](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Oʻqituvchi uchun dars rejasi** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100 daqiqalik tartib, har bir dars uchun 3 qatorli xulosa, bosqich asosiy jumlalari, bellashuv sozlamasi, taxtaga yoziladigan jumlalar, asl ma'lumotdan farq qilgan joylar.

## Haqiqiy ma'lumot tahlili amaliyoti (mustaqil kontent)

Dars boʻlimlaridan alohida, fintech-data amaliy kodlarini **oʻzingiz ishga tushirib, natijasini oʻqish** seriyasi.

| Qism | Sahifa | Kod · ma'lumot | Rasm koʻrsatmasi |
|---|---|---|---|
| #01 · Ochiq moliyaviy ma'lumot kodlarini yuklash (6 ta) | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.uz.html) | [`hands_on/01/`](hands_on/01/) — Revolution–Revolution6 ni A–F kod nomlari bilan nusxalash, asl nusxa, ishga tushirilgan noutbuk va ma'lumot | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 laboratoriya a'zolari ikki jamoaga boʻlinib (Pashsha jamoasi: Meva pashshasi tadqiqotchisi · Sia · Haru · X2 / AbaBot jamoasi: AbaBot · Moa · X1 · X3) guruh taqdimoti, yakka taqdimot, vizualizatsiya bellashuvi va maslahat bilan oʻtadi, Doktor hakamlik qiladi. Har bir raundda kod nima qilishi · ma'lumot xulosasi · ishga tushirish natijasi · AI hukmi burchagi · tekshiruv testi bor.

## Sharhlar natijasi

- **Oʻqitish usuli (avval tamoyil) sharhi:** AI hukmi savollari 13 ta, belgilarni oʻqish (Σ·e·φ·σ·R² va boshqalar), qoʻl hisobi misollari kuchaytirildi — `src/pages/_teaching.py`
- **Persona auditi (persona-review):** kod misollaridagi xatolar tuzatildi, boshqaruv panelidagi yorliqlar ustma-ust tushishi tuzatildi, ishlaydigan Colab noutbuk va oʻqituvchi qoʻllanmasi qoʻshildi, mobil (kengligi 700px va pastda) va ma'lumot tejash rejimida 3D minora faqat tugma bosilganda yuklanadi

## Asl ma'lumotdan farq qilgan joylar (asosiy bandlar)

| Dars | Asl ma'lumot | Bu seriya |
|---|---|---|
| 5·6·9·10 | Baliq·sharob·bass amaliy ma'lumoti | fintech-data bank mijozlari·sugʻurta·marketing ma'lumoti bilan xuddi shu jarayon |
| 11 | yfinance PayPal aksiya narxi (har ishga tushirishda oʻzgaradi) | Repodagi 2013–2019 yillar aksiyasi + "ertaga = bugun" asosidagi taqqoslash qo'shildi |
| 7 | Sug'urta da'vosi misoli "aniqlik 77% → 97%" | Bir xil ma'lumotda "hech kim da'vo qilmaydi" 98.5% bo'lgani uchun eslatma va AUC bilan tushuntirildi |
| 7 | Bank ketish nisbati 99:1 | Haqiqiy 84:16 (8 500 : 1 627) |
| 3·4·5 | Test savoli javob belgisi izohdan farq qiladigan savol | 8-darsdagi oraliq nazoratda tuzatildi |
| Dars raqami | Matn 8–13-darslar | Bu seriya 9–14-darslar (8-darsga oraliq nazorat) |

Batafsil ma'lumot har bir sahifa pastidagi "asl ma'lumotdan farqli joylar"da. Moliyaviy darslar (11 va 13) va aksiya tajribalari **o'quv maqsadida, investitsiya bo'yicha maslahat emas.**

## Fayllar

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Qayta yigʻish

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Muqova rasmini qoʻshish

Genspark'dan olingan rasmlarni repozitoriy ildizidagi `incoming/` papkasiga `cover_00.png` ~ `cover_15.png` nomlari bilan joylang va:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Manba

- Ahn Sangsun (2024). Fintech ma'lumot tahlili asoslari, 1–13-dars matni v1.0–1.1 (NCS Fintech ma'lumot tahlili 2001010802_19v2).
- Amaliy ma'lumot: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Matn · Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo kompaniyasi rahbari

Qahramonlar (Doktor · yordamchi (Haru) · Meva pashshasi tadqiqotchisi · AbaBot · Sia · Moa · X1–X3) nomlari, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga (shaxsan) tegishli, ruxsatsiz ishlatib boʻlmaydi. Rasmlar: qahramon paketi (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer qahramon paketi).

---

<a id="en"></a>

# Fundamentals of Fintech Data Analysis — Lab Explainer

![Table of contents screen for Fundamentals of Fintech Data Analysis](assets/og_series.jpg)

> Where does fintech company data come from, how is it refined, what does it predict, and how is it protected?

This series rebuilds the lecture manuscript 「Fundamentals of Fintech Data Analysis」 sessions 1–13 as **research-lab explainer pages for non-specialist readers**. Midterm (session 8) and final (session 15) review summaries and quizzes are inserted, for **15 sessions in total**. The Doctor, the Assistant (Haru), the Fruit Fly Researcher, and AbaBot host. In the Showdowns, Intern Sia and Moa serve as judges, and family members X1, X2, and X3, not yet revealed, sit in the audience.

All experiments, showdowns, and dashboards were computed by copying **real public financial data from [fintech-data](https://github.com/fintech-data)** into this repository's `data/` folder.

- **View now:** https://adminmrobo.github.io/fintech_data_analysis/index.en.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick one from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visiting a Korean page, if your browser language is supported, you're moved to that language edition. If you come in via a translated URL, it opens as is.
- Append `?lang=en` (and so on) to the URL to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Opening screen — 3D view of the FinData Group Yeouido headquarters tower

The Yeouido headquarters of the fictional fintech company **FinData Group** is a twin tower. The west wing holds floors 1–7 (Part 1), the high floors of the east wing hold floors 9–14 (Part 2) and a 15th-floor observation deck, and the **8th-floor skybridge lounge** connecting the two wings hosts the midterm check. Each session is one department, and each department is one floor.

| Floor | Department | Page |
|---|---|---|
| 15F (east wing) | Observation deck · final check | 15 Final summary and quiz (Sessions 9–14) |
| 14F | Information Security and Data Governance Center | 14 Data security and quality management |
| 13F | Robo-advisor business unit | 13 Designing data-driven fintech services |
| 12F | Data Visualization Studio | 12 Fintech data visualization |
| 11F | Market Data Lab | 11 Deep learning models and time series data analysis |
| 10F | Credit Risk Modeling Lab | 10 Regression (2) — logistic, decision trees, feature engineering |
| 9F | Insurance Pricing Team | 09 Regression (1) |
| 8F (Skybridge) | Midterm Check Lounge | 08 Midterm summary and quiz (Sessions 1–7) |
| 7F | Model Validation Lab | 07 Evaluating data analysis models |
| 6F | Customer Churn Analysis Team | 06 Data analysis practice — KNN, SVM, splitting, standardization |
| 5F | Data Preparation Center | 05 Classification (1) — Colab and preprocessing |
| 4F | Analysis Tools Support Desk | 04 Understanding data analysis concepts |
| 3F | Data Planning Office | 03 Preparing for data analysis — collection planning |
| 2F | Data Collection Team | 02 Fintech data collection techniques |
| 1F | Fintech Strategy Planning Office | 01 Understanding the fintech industry and fintech data |
| L | Lobby · information desk | Contents |

All 16 cover images are 16-bit pixel art. The 3D view is drawn with three.js (jsDelivr CDN). If it fails to load, you can still navigate with the signboard on the right. Company and branch settings are fictional, for illustration only.

## Structure and showdowns

| Page | Practice data | Showdowns | Results |
|---|---|---|---|
| [01](01_fintech_industry.en.html) | 10,127 bank customers | Behavior, 1 column vs demographics, 16 columns (AUC) | Fruit Fly |
| [02](02_data_collection.en.html) | 1,338 insurance · 1,353 phishing sites | Checked 600 cases vs 947 label errors (recall) | Fruit Fly |
| [03](03_collection_plan.en.html) | Loan data dictionary, 78 columns · stock prices | Monthly collection vs daily collection (error) | AbaBot |
| [04](04_analysis_concepts.en.html) | Bank customers | k=15 chosen by test score vs k=1 with 99.8% training score | Fruit Fly |
| [05](05_preprocessing.en.html) | Bank customers | Keep the Unknown category vs delete rows | Draw |
| [06](06_knn_svm.en.html) | Bank customers | Standardized SVM vs raw SVM (recall) | Fruit Fly |
| [07](07_model_evaluation.en.html) | 63,326 travel insurance records | Logistic regression vs "no claims for everyone" | Conditional |
| [08](08_midterm_review.en.html) | — | Midterm check: 35 textbook questions · 7 calculation problems | — |
| [09](09_regression.en.html) | 1,000 shopping mall customers · insurance | Linear vs KNN regression (extrapolation MAE) | Fruit Fly |
| [10](10_logistic_tree.en.html) | Bank customers · insurance · 6,819 bankrupt firms | 3 base features vs 6 engineered features (R²) | AbaBot |
| [11](11_deep_learning_timeseries.en.html) | Stock prices 2013–2019 | "Tomorrow = today" vs AR(10) (MAE) | Fruit Fly |
| [12](12_visualization.en.html) | Insurance · stock prices · international indicators | Median vs mean (MAE / RMSE) | Conditional |
| [13](13_robo_advisor.en.html) | Stock prices 2013–2019 | Buy and hold vs moving-average crossover (Amazon / Bitcoin) | Conditional |
| [14](14_security_quality.en.html) | Insurance · full raw data | Lightly grouped de-identification vs heavily grouped (number at risk) | AbaBot |
| [15](15_final_review.en.html) | — | Final check: 30 textbook questions · 6 calculation problems | — |

Showdown results: Fruit Fly 6 · AbaBot 3 · Conditional 3 · Draw 1. Split out so no one comes away thinking "just doubting always wins."

## Structure of each session page

3D headquarters tower → cover → hero → **For first-time readers — this page in 3 lines** → lab members → why this topic → steps ①②③ → **Dashboard at a glance** → showdown → summary → outro → knowledge index → ontology and bibliography package → footer.

In each step: one takeaway · why we use this method · **when the Assistant, who struggles with math notation, asks for you** (school math unit → table of formula pieces → try it with numbers) · in everyday terms | in data analysis · step dialogue · experiment · worked solution and limitations · using it at work · collapsed Python code · checkup quiz (step ③ includes one **AI judgment** question).

All screens have white backgrounds, and each page opens without external files (only fonts and 3D are loaded from a CDN).

## Practice notebooks and instructor guide

- **Per-session Colab notebooks** `notebooks/` — 13 total (01–07, 09–14). They recompute the experiment and showdown numbers on each page with the same data and the same seed (42), and the saved outputs are included. Each page's three-line summary box and code box has an "Open in Colab" link.
  Example: [Open notebook 01 in Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Instructor teaching guide** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — the run order for a 100-minute class, the 3-line summary of each session, the key points for each step, showdown setup, board lines, and where we differ from the raw data.

## Hands-on data analysis (standalone content)

Separate from the lecture sessions, this series lets you **run the fintech-data practice code yourself and read the results**.

| Part | Page | Code and data | Image prompt |
|---|---|---|---|
| #01 · Loading six public financial data code sets | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.en.html) | [`hands_on/01/`](hands_on/01/) — copies Revolution through Revolution6 under code names A–F; original, executed notebooks, data | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 is run by lab members split into two teams (Fruit Fly team: Fruit Fly Researcher, Sia, Haru, X2 / AbaBot team: AbaBot, Moa, X1, X3) through team presentations, individual presentations, visualization showdowns, and consultations, with the Doctor as referee. Each round has what the code does · data summary · run results · an AI judgment corner · a checkup quiz.

## Review feedback

- **Teaching-method skill review (principle-first teaching):** 13 AI judgment questions, how to read notation (Σ, e, φ, σ, R², etc.), added hand-calculation examples — `src/pages/_teaching.py`
- **Persona audit (persona-review):** fixed code example errors, fixed dashboard label overlaps, added runnable Colab notebooks and an instructor guide, and changed mobile (width 700px or less) and data-saver mode so the 3D tower loads only when the button is pressed

## Where we wrote differently from the raw data (main items)

| Session | Raw data | This series |
|---|---|---|
| 5·6·9·10 | Fish, wine, and sea bass practice data | The same process on fintech-data bank customer, insurance, and marketing data |
| 11 | yfinance PayPal stock prices (vary by run time) | Added Korean stock prices 2013–2019 from the repository + "tomorrow = today" baseline comparison |
| 7 | Insurance claim case "accuracy 77% → 97%" | On the same data, "no claims for everyone" scores 98.5%, so it is explained using recall and AUC |
| 7 | Bank churn ratio 99:1 | Actual 84:16 (8,500 : 1,627) |
| 3·4·5 | A question whose answer key differed from the explanation | Fixed in the Session 8 midterm check |
| Session number | Manuscript Sessions 8–13 | Sessions 9–14 of this series (midterm check inserted at Session 8) |

Details are in the "Where this differs from the source data" section of each page's footer. The finance sessions (11 and 13) and stock experiments are **for educational purposes only and are not investment advice.**

## Files

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Rebuild

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Adding cover images

Save the images from Genspark in the `incoming/` folder at the repository root with the names `cover_00.png` through `cover_15.png`, then:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Sources

- Ahn Sangsun (2024). Fundamentals of Fintech Data Analysis, lecture manuscripts for Sessions 1–13, v1.0–1.1 (NCS Fintech Data Analysis 2001010802_19v2).
- Practice data: fintech-data, Revolution through Revolution6, https://github.com/fintech-data

---

Written by Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · CEO, M-Robo Inc.

The names, settings, and artwork of the characters (the Doctor · the Assistant (Haru) · the Fruit Fly Researcher · AbaBot · Sia · Moa · X1–X3) are copyright Ahn Sangsun (individual) and may not be used without permission. Images: character pack (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer character pack).

---

<a id="zh"></a>

# 金融科技数据分析基础 — 研究室解读

![金融科技数据分析基础目录画面](assets/og_series.jpg)

> 金融科技公司的数据从哪里来，如何被整理，预测什么，又如何被保护？

本系列是将讲义「金融科技数据分析基础」第1~13课重新制作为**面向非专业读者的实验室解说页面**。在第8课(期中)和第15课(期末)插入总结与测验，**共15课**。博士 · 助手(Haru) · 果蝇研究员 · 算盘宝负责讲解，对决中实习生西娅·茉雅担任裁判，尚未公开的成员 X1·X2·X3 坐在观众席。

所有实验·对决·仪表板，都是将 **[fintech-data](https://github.com/fintech-data)的真实公开金融数据**复制到本仓库 `data/` 后计算的。

- **直接访问:** https://adminmrobo.github.io/fintech_data_analysis/index.zh.html

## 语言

本系列提供韩语原版及6种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为支持的语言，则会切换到该语言版本。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接访问 |
|---|---|---|
| 한국어 | `index.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 首页 — FinData 集团汝矣岛总部大楼 (3D)

虚构的金融科技企业 **FinData 集团(FinData Group)** 汝矣岛总部是**双子塔**。西楼有1~7层(第一部分)，东楼上层有9~14层(第二部分)和15层瞭望台，连接两栋楼的**第8层天桥休息室**进行期中检查。一门课对应一个部门，一个部门对应一层楼。

| 楼层 | 部门 | 页面 |
|---|---|---|
| 15F (东楼) | 瞭望台 · 期末检查 | 15 期末总结与测验 (第9~14课) |
| 14F | 信息保护·数据治理中心 | 14 数据安全与质量管理 |
| 13F | 智能投顾事业部 | 13 数据驱动的金融科技服务策划 |
| 12F | 数据可视化工作室 | 12 金融科技数据可视化 |
| 11F | 市场数据实验室 | 11 深度学习模型与时间序列数据分析 |
| 10F | 信用风险建模室 | 10 回归模型(2) — 逻辑回归·决策树·特征工程 |
| 9F | 保险定价团队 | 09 回归模型(1) |
| 8F (天桥) | 期中检查休息室 | 08 期中总结与测验 (第1~7课) |
| 7F | 模型验证室 | 07 数据分析模型的评估 |
| 6F | 客户流失分析团队 | 06 数据分析实践 — KNN·SVM·划分·标准化 |
| 5F | 数据预处理中心 | 05 分类模型(1) — Colab与预处理 |
| 4F | 分析工具支持室 | 04 数据分析概念的理解 |
| 3F | 数据策划室 | 03 数据分析的准备 — 收集计划 |
| 2F | 数据收集团队 | 02 金融科技数据收集技术 |
| 1F | 金融科技战略策划室 | 01 金融科技行业的理解与金融科技数据 |
| L | 大厅 · 服务台 | 目录 |

封面 16 张均为 16 位像素画。3D 使用 three.js(jsdelivr CDN)绘制。若无法加载，仅通过右侧指示牌也可以移动。公司·分公司设置为说明用虚构设定。

## 构成与对决

| 页面 | 实践数据 | 对决 | 结果 |
|---|---|---|---|
| [01](01_fintech_industry.zh.html) | 银行客户 10,127人 | 行为1列 vs 人口统计16列 (AUC) | 果蝇 |
| [02](02_data_collection.zh.html) | 保险1,338人 · 钓鱼1,353个 | 检查的600条 vs 标签错误947条 (召回率) | 果蝇 |
| [03](03_collection_plan.zh.html) | 贷款数据字典78列 · 股价 | 每月1次收集 vs 每天收集 (误差) | 算盘宝 |
| [04](04_analysis_concepts.zh.html) | 银行客户 | 按测试分数选出的 k=15 vs 训练分数99.8%的 k=1 | 果蝇 |
| [05](05_preprocessing.zh.html) | 银行客户 | 保留Unknown类别 vs 删除行 | 平局 |
| [06](06_knn_svm.zh.html) | 银行客户 | 标准化SVM vs 原样SVM (召回率) | 果蝇 |
| [07](07_model_evaluation.zh.html) | 旅行保险 63,326条 | 逻辑回归 vs “全部无理赔” | 有条件 |
| [08](08_midterm_review.zh.html) | — | 期中检查：教材35题 · 计算7题 | — |
| [09](09_regression.zh.html) | 购物网站1,000人 · 保险 | 线性 vs KNN回归 (外推MAE) | 果蝇 |
| [10](10_logistic_tree.zh.html) | 银行客户 · 保险 · 破产6,819家公司 | 基础特征3个 vs 构造特征6个 (R²) | 算盘宝 |
| [11](11_deep_learning_timeseries.zh.html) | 股价 2013~2019 | “明天 = 今天” vs AR(10) (MAE) | 果蝇 |
| [12](12_visualization.zh.html) | 保险 · 股价 · 国际指标 | 中位数 vs 平均值 (MAE / RMSE) | 有条件 |
| [13](13_robo_advisor.zh.html) | 股价 2013~2019 | 买入持有 vs 均线交叉 (亚马逊 / 比特币) | 有条件 |
| [14](14_security_quality.zh.html) | 保险 · 原始数据全部 | 细分去标识 vs 粗分去标识 (风险人数) | 算盘宝 |
| [15](15_final_review.zh.html) | — | 期末检查：教材30题 · 计算6题 | — |

对决结果为果蝇6 · 算盘宝3 · 有条件3 · 平局1，为避免“只要怀疑就赢”的误解而进行了区分。

## 各课次页面的结构

3D总部大楼 → 封面 → 英雄区 → **致初次来访者 — 本页用3行说明** → 实验室成员 → 为什么是这个主题 → 步骤①②③ → **一览仪表板** → 对决 → 总结 → 结语 → 知识索引 → 本体·文献包 → 页脚。

每个步骤包括：本步骤要带走的一件事 · 为什么用这种方法 · **助手(Haru)替不擅长数学公式的读者提问**(学校数学单元 → 公式片段表 → 用数字算一遍) · 用日常来比喻 | 在数据分析中 · 步骤对话 · 实验 · 解法与局限 · 工作中如何使用 · 折叠的Python代码 · 随堂测验(步骤③包含 **AI判断** 题1道)。

所有页面背景均为白色，各页面无需外部文件即可打开(仅字体·3D 使用 CDN)。

## 实践笔记本与讲师指南

- **各课次 Colab 笔记本** `notebooks/` — 共13个(01~07, 09~14)。用相同数据和相同种子(42)重新计算页面中的实验·对决数字，并保存了运行结果。各页面的3行摘要框与代码框中都有「在 Colab 中打开」链接。
  例：[在 Colab 中打开 01 笔记本](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **讲师授课指南** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 以100分钟为基准的授课流程、各课3行摘要·各步骤核心·对决设置·板书语句·与原始数据不同之处。

## 实际动手的数据分析篇 (独立内容)

与讲座课次分开，是**亲自运行 fintech-data 实践代码并阅读结果**的系列。

| 篇 | 页面 | 代码·数据 | 图像说明 |
|---|---|---|---|
| #01 · 导入6个公开金融数据代码 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.zh.html) | [`hands_on/01/`](hands_on/01/) — 以代码 A~F 名称复制 Revolution~Revolution6，原始·运行版笔记本·数据 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 中，实验室成员分为两个小组(果蝇小组：果蝇研究员·西娅·Haru·X2 / 算盘宝小组：算盘宝·茉雅·X1·X3)，以小组发表·个人发表·可视化对决·咨询的方式进行，博士担任裁判。每一轮都有代码做了什么 · 数据摘要 · 运行结果 · AI判断区 · 随堂测验。

## 审阅反映

- **教学法技能(先原理的教学法)审阅：** AI判断题13道、符号阅读方法(Σ·e·φ·σ·R² 等)、补充手算示例 — `src/pages/_teaching.py`
- **角色审计(persona-review)：** 修正代码示例错误、修正仪表板标签重叠、新增可运行的 Colab 笔记本·讲师指南、在手机(宽度700px以下)·省流模式下改为仅在点击按钮时加载3D大楼

## 与原始数据不同之处 (主要项目)

| 课次 | 原始数据 | 本系列 |
|---|---|---|
| 5·6·9·10 | 鱼·葡萄酒·鲈鱼实践数据 | 用 fintech-data 银行客户·保险·营销数据走同一过程 |
| 11 | yfinance PayPal 股价(每次运行结果不同) | 仓库内股价 2013~2019 + 新增“明天 = 今天”基准比较 |
| 7 | 保险理赔案例 “准确率 77% → 97%” | 同一数据中“全部无理赔”即为98.5%，因此用召回率·AUC说明 |
| 7 | 银行流失比例 99:1 | 实际为 84:16 (8,500 : 1,627) |
| 3·4·5 | 练习题答案标示与解说不一致的题目 | 在第8课期中检查中已更正 |
| 课次编号 | 讲义第8~13课 | 本系列第9~14课 (第8课插入期中检查) |

详细内容请见各页页脚的“与原始数据不同之处”。金融相关课次(11·13)和股价实验**仅用于教学，不构成投资建议。**

## 文件

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 重新构建

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 放入封面图画

将从 Genspark 获得的图画保存到仓库根目录的 `incoming/` 文件夹，命名为 `cover_00.png` ~ `cover_15.png`，然后：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出处

- 安尚善 (2024). 金融科技数据分析基础 第1~13课讲义 v1.0~1.1 (NCS 金融科技数据分析 2001010802_19v2).
- 实践数据: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

作者 · 安尚善 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo 公司 CEO

角色(博士 · 助手(Haru) · 果蝇研究员 · 算盘宝 · 西娅 · 茉雅 · X1~X3)的名称·设定·图画著作权归安尚善(个人)所有，未经许可不得使用。图画：角色包 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 角色包)。

---

<a id="ja"></a>

# フィンテックデータ分析基礎 — 研究室解説

![フィンテックデータ分析の基礎 目次の画面](assets/og_series.jpg)

> フィンテック企業のデータはどこから来て、どう磨かれ、何を当て、どう守られるのか？

講義原稿『フィンテックデータ分析の基礎』1〜13回目を、**非専門の読者向けの研究室解説ページ**として作り直したシリーズです。8回目（中間）と15回目（期末）に要約とクイズを挟み、**全15回**です。博士・助手（ハル）・ショウジョウバエ研究員・算盤ボットが進行し、対決ではインターンのシアとモアが審判を、まだ公開されていない仲間X1・X2・X3が観客席を担当します。

すべての実験・対決・ダッシュボードは、**[fintech-data](https://github.com/fintech-data)の実際の公開金融データ**を、このリポジトリの`data/`にコピーして計算しています。

- **すぐ見る：** https://adminmrobo.github.io/fintech_data_analysis/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語ですぐ開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 最初の画面 — ピンデータグループ 汝矣島本社タワー（3D）

架空のフィンテック企業**ピンデータグループ（FinData Group）**の汝矣島本社は**双子のタワー**です。西館に1〜7階（第1部）、東館の高層部に9〜14階（第2部）と15階の展望台があり、二つの棟を結ぶ**8階のスカイブリッジラウンジ**で中間点検を行います。一つの回が一つの部署、一つの部署が一つのフロアです。

| 階 | 部署 | ページ |
|---|---|---|
| 15F（東館） | 展望台・期末点検 | 15 期末のまとめとクイズ（9〜14回目） |
| 14F | 情報保護・データガバナンスセンター | 14 データセキュリティと品質管理 |
| 13F | ロボアドバイザー事業部 | 13 データ基盤のフィンテックサービス企画 |
| 12F | データ可視化スタジオ | 12 フィンテックデータの可視化 |
| 11F | マーケットデータラボ | 11 深層学習モデルと時系列データ分析 |
| 10F | 信用リスクモデリング室 | 10 回帰モデル(2) — ロジスティック・決定木・特徴量エンジニアリング |
| 9F | 保険価格算定チーム | 09 回帰モデル(1) |
| 8F（スカイブリッジ） | 中間点検ラウンジ | 08 中間のまとめとクイズ（1〜7回目） |
| 7F | モデル検証室 | 07 データ分析モデルの評価 |
| 6F | 顧客離脱分析チーム | 06 データ分析実習 — KNN・SVM・分割・標準化 |
| 5F | データ前処理センター | 05 分類モデル(1) — Colabと前処理 |
| 4F | 分析ツール支援室 | 04 データ分析の概念の理解 |
| 3F | データ企画室 | 03 データ分析の準備 — 収集計画 |
| 2F | データ収集チーム | 02 フィンテックデータの収集技術 |
| 1F | フィンテック戦略企画室 | 01 フィンテック産業の理解とフィンテックデータ |
| L | ロビー・案内デスク | 目次 |

表紙の16枚はすべて16ビットのドット絵です。3Dはthree.js（jsdelivr CDN）で描画します。読み込めない場合は、右側の案内板だけで移動できます。会社・支社の設定は説明用の架空の設定です。

## 構成と対決

| ページ | 実習データ | 対決 | 結果 |
|---|---|---|---|
| [01](01_fintech_industry.ja.html) | 銀行の顧客10,127人 | 行動1列 vs 人口統計16列（AUC） | ショウジョウバエ |
| [02](02_data_collection.ja.html) | 保険1,338人 · フィッシング1,353件 | 点検した600件 vs ラベル誤り947件（再現率） | ショウジョウバエ |
| [03](03_collection_plan.ja.html) | ローンデータ辞書78列 · 株価 | 月1回の収集 vs 毎日の収集（誤差） | アバボット |
| [04](04_analysis_concepts.ja.html) | 銀行の顧客 | テストの点数で選んだk=15 vs 学習の点数99.8%のk=1 | ショウジョウバエ |
| [05](05_preprocessing.ja.html) | 銀行の顧客 | Unknownのカテゴリを残す vs 行を削除 | 引き分け |
| [06](06_knn_svm.ja.html) | 銀行の顧客 | 標準化したSVM vs そのままのSVM（再現率） | ショウジョウバエ |
| [07](07_model_evaluation.ja.html) | 旅行者保険63,326件 | ロジスティック vs「全員請求なし」 | 条件付き |
| [08](08_midterm_review.ja.html) | — | 中間点検：教材35問 · 計算7問 | — |
| [09](09_regression.ja.html) | ショッピングモール1,000人 · 保険 | 線形 vs KNN回帰（外挿MAE） | ショウジョウバエ |
| [10](10_logistic_tree.ja.html) | 銀行の顧客 · 保険 · 倒産6,819社 | 基本特徴量3個 vs 作った特徴量6個（R²） | アバボット |
| [11](11_deep_learning_timeseries.ja.html) | 株価 2013〜2019 | 「明日 = 今日」 vs AR(10)（MAE） | ショウジョウバエ |
| [12](12_visualization.ja.html) | 保険 · 株価 · 国際指標 | 中央値 vs 平均（MAE / RMSE） | 条件付き |
| [13](13_robo_advisor.ja.html) | 株価 2013〜2019 | 買って保有 vs 移動平均のクロス（Amazon / ビットコイン） | 条件付き |
| [14](14_security_quality.ja.html) | 保険 · 元データ全体 | まとめが少ない非識別化 vs 大きくまとめた非識別化（危険人数） | アバボット |
| [15](15_final_review.ja.html) | — | 期末点検：教材30問 · 計算6問 | — |

対決の結果は ショウジョウバエ6 · 算盤ボット3 · 条件付き3 · 引き分け1 で、「疑うだけなら勝つ」という誤解が生まれないよう分けました。

## 各回ページの構成

3D本社タワー → 表紙 → ヒーロー → **初めての方へ — このページを3行で** → 研究室のメンバー → なぜこのテーマか → 段階 ①②③ → **一目で見るダッシュボード** → 対決 → まとめ → アウトロ → 知識索引 → オントロジー・書誌パッケージ → フッター。

段階ごとに：この段階で持ち帰る一つのこと · なぜこの方法を使うのか · **数式が苦手な助手が代わりに質問します**（学校の数学の単元 → 式の部品の表 → 数字で一度やってみる） · 日常でいえば | データ分析では · 段階の会話 · 実験 · 解き方と限界 · 業務で使うとき · 折りたたんだPythonコード · 確認クイズ（段階③には**AIの判断**問題1問）。

画面はすべて白背景で、各ページは外部ファイルなしで開きます（フォントと3Dだけ CDN）。

## 実習ノートブックと講師用ガイド

- **回ごとのColabノートブック** `notebooks/` — 13個（01〜07、09〜14）。ページの実験・対決の数字を同じデータ・同じシード（42）で計算し直せ、実行結果まで保存されています。各ページの3行要約ボックスとコードボックスに「Colabで開く」リンクがあります。
  例：[01 ノートブックをColabで開く](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **講師用の進行ガイド** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100分基準の進行順、回ごとの3行要約・段階ごとの要点・対決の設定・板書の文・元データと違う箇所。

## 実際にやってみるデータ分析編（独立コンテンツ）

講義の回とは別に、fintech-data の実習コードを**自分で動かし、結果を読む**シリーズです。

| 編 | ページ | コード・データ | 画像の指示文 |
|---|---|---|---|
| #01 · 公開金融データのコード6個を読み込む | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ja.html) | [`hands_on/01/`](hands_on/01/) — Revolution〜Revolution6をコードA〜Fの名前でコピー、原本・実行版ノートブック・データ | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01は、研究室のメンバーが二つのチーム（ショウジョウバエチーム：ショウジョウバエ研究員・シア・ハル・X2 ／ 算盤ボットチーム：算盤ボット・モア・X1・X3）に分かれ、グループ発表・個人発表・可視化対決・相談で進め、博士が審判を務めます。ラウンドごとに、コードがすること・データの要約・実行結果・AI判断コーナー・確認クイズがあります。

## レビュー反映

- **教育法スキル（原理先行の教育法）レビュー：** AI判断問題13問、記号の読み方（Σ・e・φ・σ・R²など）、手計算の例の補強 — `src/pages/_teaching.py`
- **ペルソナ監査（persona-review）：** コード例の誤りを修正、ダッシュボードのラベルの重なりを修正、実行可能なColabノートブック・講師用ガイドを追加、スマートフォン（幅700px以下）・データ節約モードでは3Dタワーをボタンを押したときだけ読み込むよう変更

## 元データと違えて書いた箇所（主な項目）

| 回 | 元データ | このシリーズ |
|---|---|---|
| 5·6·9·10 | 魚・ワイン・スズキの実習データ | fintech-dataの銀行顧客・保険・マーケティングデータで同じ過程 |
| 11 | yfinanceのPayPal株価（実行時点ごとに変わる） | リポジトリ内の株価 2013〜2019 + 「明日 = 今日」を基準比較に追加 |
| 7 | 保険請求の事例「正解率 77% → 97%」 | 同じデータで「全員請求なし」が98.5%のため、再現率・AUCで説明 |
| 7 | 銀行の離脱比率 99:1 | 実際は 84:16（8,500 : 1,627） |
| 3·4·5 | 問題演習の正解表示が解説と異なる問題 | 8回目の中間点検で修正 |
| 回番号 | 原稿 8〜13回目 | このシリーズ 9〜14回目（8回目に中間点検） |

詳細は各ページのフッターの「元データと違えて書いた箇所」にあります。金融の回（11・13）と株価の実験は**教育用であり、投資助言ではありません。**

## ファイル

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 再ビルドする

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 表紙の絵を入れる

Gensparkで受け取った絵をリポジトリのルートにある`incoming/`フォルダに`cover_00.png`〜`cover_15.png`の名前で入れて：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出典

- 安相善（2024）．フィンテックデータ分析の基礎 1〜13回目の講義原稿 v1.0〜1.1（NCSフィンテックデータ分析 2001010802_19v2）．
- 実習データ：fintech-data、Revolution〜Revolution6、https://github.com/fintech-data

---

文・安相善（[www.ahnboat.xyz](https://www.ahnboat.xyz)）・(株)M-Robo 代表

キャラクター（博士・助手（ハル）・ショウジョウバエ研究員・算盤ボット・シア・モア・X1〜X3）の名前・設定・絵の著作権は安相善（個人）にあり、許可なく使用できません。絵：キャラクターパック（fruitfly-lab-expressions @ 86d04ac、ahnboat_lab_explainer キャラクターパック）。

---

<a id="uz"></a>

# Fintech maʼlumot tahlili asoslari — tadqiqot laboratoriyasi sharhi

![Fintech ma'lumot tahlili asoslari mundarija ekrani](assets/og_series.jpg)

> Fintech kompaniyasining ma'lumoti qayerdan keladi, qanday tozalanadi, nimani bashorat qiladi va qanday himoyalanadi?

Bu seriya "Fintech ma'lumot tahlili asoslari" 1–13-dars matni asosida **noekspertlar uchun tadqiqot laboratoriyasi sharhi sahifalari** sifatida qayta yaratilgan. 8-dars (oraliq) va 15-dars (yakuniy) da xulosa va test qo'shilgan, shuning uchun jami **15 dars**. Doktor · yordamchi (Haru) · meva pashshasi tadqiqotchisi · AbaBot olib boradi; bellashuvda stajyor Sia va Moa hakam, hali ochilmagan oila a'zolari X1, X2, X3 tomoshabin o'rnida.

Barcha tajriba, bellashuv va boshqaruv paneli **[fintech-data](https://github.com/fintech-data) dagi haqiqiy ochiq moliyaviy ma'lumot** bilan hisoblangan va bu repozitoriyning `data/` papkasiga nusxalangan.

- **Bu yerdan koʻring:** https://adminmrobo.github.io/fintech_data_analysis/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi nusxada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bu yerdan koʻring |
|---|---|---|
| 한국어 | `index.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Birinchi ekran — FinData Group Yeouido bosh ofis minorasi (3D)

Xayoliy fintech kompaniyasi **FinData Group (FinData Group)** Yeouido bosh ofisi **egizak minoralar**dan iborat. Gʻarbiy minorada 1–7-qavatlar (1-qism), sharqiy minoraning yuqori qismida 9–14-qavatlar (2-qism) va 15-qavatdagi kuzatuv maydoni bor; ikki binoni bogʻlovchi **8-qavatdagi osma koridor lounge**da oraliq nazorat oʻtkaziladi. Bir dars — bitta boʻlim, bitta boʻlim — bitta qavat.

| Qavat | Boʻlim | Sahifa |
|---|---|---|
| 15-qavat (sharqiy minora) | Kuzatuv maydoni · yakuniy takrorlash | 15 Yakuniy xulosa va test (9–14-darslar) |
| 14F | Axborot xavfsizligi va ma’lumot boshqaruvi markazi | 14 Ma'lumot xavfsizligi va sifatini boshqarish |
| 13F | Robo-maslahatchi bo‘limi | 13 Ma'lumotga asoslangan fintech xizmatini rejalashtirish |
| 12F | Ma'lumot vizualizatsiyasi studiyasi | 12 Fintech ma'lumotlarini vizualizatsiya qilish |
| 11F | Bozor ma’lumotlari laboratoriyasi | 11 Chuqur oʻqitish modellari va vaqt qatorlari tahlili |
| 10F | Kredit riskini modellashtirish xonasi | 10 Regressiya modellari (2) — logistik, qaror daraxti, xususiyat muhandisligi |
| 9F | Sugʻurta narxlash jamoasi | 09 Regressiya modellari (1) |
| 8-qavat (osma koridor) | Oraliq nazorat lounge'i | 08 Oraliq xulosa va test (1–7-darslar) |
| 7F | Model tekshiruv xonasi | 07 Ma'lumot tahlili modellarini baholash |
| 6F | Mijoz ketishini tahlil qilish jamoasi | 06 Ma'lumot tahlili amaliyoti — KNN·SVM·bo'lish·standartlashtirish |
| 5F | Ma'lumotni oldindan ishlash markazi | 05 Tasniflash modellari (1) — Colab va qayta ishlash |
| 4F | Tahlil vositalari xizmati | 04 Ma'lumot tahlili tushunchalarini tushunish |
| 3F | Ma'lumotlar rejalashtirish xonasi | 03 Ma'lumot tahlilига tayyorgarlik — yigʻish rejasi |
| 2F | Ma'lumot yigʻish jamoasi | 02 Fintech ma'lumotlarini yigʻish texnologiyasi |
| 1F | Fintech strategik rejalashtirish xonasi | 01 Fintech sanoatini tushunish va fintech ma'lumoti |
| L | Lobbi · axborot stoli | Mundarija |

Muqovaning 16 ta rasmi barchasi 16 bitli piksel sanʼatida. 3D tasvirni three.js (jsdelivr CDN) chizadi. Yuklanmasa, oʻng tomondagi yoʻriqnoma bilan ham yurish mumkin. Kompaniya va filial sozlamalari tushuntirish uchun oʻylab topilgan.

## Tuzilma va bellashuv

| Sahifa | Amaliy ma'lumot | Bellashuv | Natija |
|---|---|---|---|
| [01](01_fintech_industry.uz.html) | Bank mijozlari 10 127 kishi | Xatti-harakat 1 ustun va demografiya 16 ustun (AUC) | Pashsha |
| [02](02_data_collection.uz.html) | Sug'urta 1 338 kishi · fishing 1 353 ta | Tekshirilgan 600 ta va yorliq xatosi 947 ta (qamrov) | Pashsha |
| [03](03_collection_plan.uz.html) | Kredit ma'lumoti lugʻati 78 ustun · aksiya narxi | Oyiga 1 marta yigʻish va har kuni yigʻish (xato) | AbaBot |
| [04](04_analysis_concepts.uz.html) | Bank mijozi | Test ballari bo'yicha tanlangan k=15 va o'quv ballari 99.8% bo'lgan k=1 | Pashsha |
| [05](05_preprocessing.uz.html) | Bank mijozi | Unknown toifasini saqlash va qatorlarni o'chirish | Durrang |
| [06](06_knn_svm.uz.html) | Bank mijozi | Standartlashtirilgan SVM va standartlashtirilmagan SVM (qamrov) | Pashsha |
| [07](07_model_evaluation.uz.html) | Sayohat sug'urtasi 63 326 ta | Logistik va "hech kim da'vo qilmaydi" taqqoslash | Shartli |
| [08](08_midterm_review.uz.html) | — | Oraliq nazorat: darslik 35 savol · hisob 7 masala | — |
| [09](09_regression.uz.html) | Onlayn do'kon 1 000 kishi · sug'urta | Chiziqli va KNN regressiya (ekstrapolyatsiya MAE) | Pashsha |
| [10](10_logistic_tree.uz.html) | Bank mijozlari · sug'urta · bankrotlik 6 819 ta kompaniya | Asosiy 3 xususiyat va yaratilgan 6 xususiyat (R²) | AbaBot |
| [11](11_deep_learning_timeseries.uz.html) | Aksiya narxi 2013–2019 | "Ertaga = bugun" va AR(10) (MAE) | Pashsha |
| [12](12_visualization.uz.html) | Sugʻurta · aksiya narxi · xalqaro koʻrsatkichlar | Mediana va oʻrtacha (MAE / RMSE) | Shartli |
| [13](13_robo_advisor.uz.html) | Aksiya narxi 2013–2019 | Ushlab turish va harakatlanuvchi oʻrtacha kesishmasi (Amazon / Bitcoin) | Shartli |
| [14](14_security_quality.uz.html) | Sugʻurta · barcha asl ma'lumotlar | Kam guruhlangan va koʻp guruhlangan shaxssizlantirish (xavfli shaxslar soni) | AbaBot |
| [15](15_final_review.uz.html) | — | Yakuniy nazorat: darslik 30 savol · hisob 6 masala | — |

Bellashuv natijasi: meva pashshasi 6 · AbaBot 3 · shartli 3 · durang 1 — "faqat shubhalansangiz yutasiz" degan tushuncha paydo bo'lmasligi uchun ajratilgan.

## Har bir dars sahifasining tuzilmasi

3D bosh ofis minorasi → muqova → kirish → **Yangi kelganlarga — bu sahifani 3 qatorda** → laboratoriya a'zolari → nega bu mavzu → bosqichlar ①②③ → **bir qarashda boshqaruv paneli** → bellashuv → xulosa → xayrlashuv → bilimlar indeksi → ontologiya·bibliografiya toʻplami → pastki qism.

Har bir bosqichda: bu bosqichdan bitta narsa · nega bu usul · **matematik formulalardan qiynaladigan yordamchi nima deb soʻraydi** (maktab matematikasi → formula boʻlaklari jadvali → raqamlar bilan bir marta hisoblash) · kundalik hayotda | ma'lumot tahlilida · bosqich suhbati · tajriba · yechim va cheklovlar · ishda qoʻllash · yopiq Python kodi · tekshiruv testi (③ bosqichida **AI hukmi** savoli bor).

Barcha ekranlar oq fonda, har bir sahifa tashqi fayllarsiz ochiladi (faqat shrift va 3D CDN orqali).

## Amaliy noutbuklar va oʻqituvchi qoʻllanmasi

- **Darsma-dars Colab daftarlari** `notebooks/` — 13 ta (01–07, 09–14). Sahifadagi tajriba va bellashuv raqamlari bir xil ma'lumot va bir xil seed (42) bilan qayta hisoblanadi, ijro natijalari ham saqlangan. Har bir sahifadagi 3 qatorli xulosa va kod qutisida "Colab'da ochish" havolasi bor.
  Masalan: [01 noutbuk Colabda ochish](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Oʻqituvchi uchun dars rejasi** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100 daqiqalik tartib, har bir dars uchun 3 qatorli xulosa, bosqich asosiy jumlalari, bellashuv sozlamasi, taxtaga yoziladigan jumlalar, asl ma'lumotdan farq qilgan joylar.

## Haqiqiy ma'lumot tahlili amaliyoti (mustaqil kontent)

Dars boʻlimlaridan alohida, fintech-data amaliy kodlarini **oʻzingiz ishga tushirib, natijasini oʻqish** seriyasi.

| Qism | Sahifa | Kod · ma'lumot | Rasm koʻrsatmasi |
|---|---|---|---|
| #01 · Ochiq moliyaviy ma'lumot kodlarini yuklash (6 ta) | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.uz.html) | [`hands_on/01/`](hands_on/01/) — Revolution–Revolution6 ni A–F kod nomlari bilan nusxalash, asl nusxa, ishga tushirilgan noutbuk va ma'lumot | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 laboratoriya a'zolari ikki jamoaga boʻlinib (Pashsha jamoasi: Meva pashshasi tadqiqotchisi · Sia · Haru · X2 / AbaBot jamoasi: AbaBot · Moa · X1 · X3) guruh taqdimoti, yakka taqdimot, vizualizatsiya bellashuvi va maslahat bilan oʻtadi, Doktor hakamlik qiladi. Har bir raundda kod nima qilishi · ma'lumot xulosasi · ishga tushirish natijasi · AI hukmi burchagi · tekshiruv testi bor.

## Sharhlar natijasi

- **Oʻqitish usuli (avval tamoyil) sharhi:** AI hukmi savollari 13 ta, belgilarni oʻqish (Σ·e·φ·σ·R² va boshqalar), qoʻl hisobi misollari kuchaytirildi — `src/pages/_teaching.py`
- **Persona auditi (persona-review):** kod misollaridagi xatolar tuzatildi, boshqaruv panelidagi yorliqlar ustma-ust tushishi tuzatildi, ishlaydigan Colab noutbuk va oʻqituvchi qoʻllanmasi qoʻshildi, mobil (kengligi 700px va pastda) va ma'lumot tejash rejimida 3D minora faqat tugma bosilganda yuklanadi

## Asl ma'lumotdan farq qilgan joylar (asosiy bandlar)

| Dars | Asl ma'lumot | Bu seriya |
|---|---|---|
| 5·6·9·10 | Baliq·sharob·bass amaliy ma'lumoti | fintech-data bank mijozlari·sugʻurta·marketing ma'lumoti bilan xuddi shu jarayon |
| 11 | yfinance PayPal aksiya narxi (har ishga tushirishda oʻzgaradi) | Repodagi 2013–2019 yillar aksiyasi + "ertaga = bugun" asosidagi taqqoslash qo'shildi |
| 7 | Sug'urta da'vosi misoli "aniqlik 77% → 97%" | Bir xil ma'lumotda "hech kim da'vo qilmaydi" 98.5% bo'lgani uchun eslatma va AUC bilan tushuntirildi |
| 7 | Bank ketish nisbati 99:1 | Haqiqiy 84:16 (8 500 : 1 627) |
| 3·4·5 | Test savoli javob belgisi izohdan farq qiladigan savol | 8-darsdagi oraliq nazoratda tuzatildi |
| Dars raqami | Matn 8–13-darslar | Bu seriya 9–14-darslar (8-darsga oraliq nazorat) |

Batafsil ma'lumot har bir sahifa pastidagi "asl ma'lumotdan farqli joylar"da. Moliyaviy darslar (11 va 13) va aksiya tajribalari **o'quv maqsadida, investitsiya bo'yicha maslahat emas.**

## Fayllar

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Qayta yigʻish

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Muqova rasmini qoʻshish

Genspark'dan olingan rasmlarni repozitoriy ildizidagi `incoming/` papkasiga `cover_00.png` ~ `cover_15.png` nomlari bilan joylang va:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Manba

- Ahn Sangsun (2024). Fintech ma'lumot tahlili asoslari, 1–13-dars matni v1.0–1.1 (NCS Fintech ma'lumot tahlili 2001010802_19v2).
- Amaliy ma'lumot: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Matn · Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo kompaniyasi rahbari

Qahramonlar (Doktor · yordamchi (Haru) · Meva pashshasi tadqiqotchisi · AbaBot · Sia · Moa · X1–X3) nomlari, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga (shaxsan) tegishli, ruxsatsiz ishlatib boʻlmaydi. Rasmlar: qahramon paketi (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer qahramon paketi).

---

<a id="ru"></a>

# Основы анализа финтех-данных — комментарии лаборатории

![Оглавление серии Основы анализа финтех-данных](assets/og_series.jpg)

> Откуда берутся данные финтех-компании, как их очищают, что они предсказывают и как их защищают?

Эта серия переписывает конспект «Основы анализа финтех-данных», раунды 1–13, в **лабораторный разбор для читателей без технического образования**. Вставлены итоговые резюме и тесты на раунде 8 (промежуточный) и раунде 15 (итоговый) — **всего 15 раундов**. Ведут Доктор, ассистент (Хару), Исследователь-дрозофила и АбаБот; в поединках стажёры Сия и Моа судят, а ещё не раскрытые сотрудники X1, X2 и X3 сидят в зале.

Все эксперименты, поединки и панели посчитаны на **реальных открытых финансовых данных [fintech-data](https://github.com/fintech-data)**, скопированных в папку `data/` этого репозитория.

- **Открыть сразу:** https://adminmrobo.github.io/fintech_data_analysis/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Как выбрать: в меню вверху страницы — поле выбора языка 🌐, или нижний правый баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте в конец адреса, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Первый экран — головной офис группы FinData в Ёидо (3D)

Головной офис вымышленной финтех-компании **FinData Group** в Ёидо — **башни-близнецы**. В западном корпусе этажи 1–7 (часть 1), в восточном корпусе высокие этажи 9–14 (часть 2) и смотровая площадка на 15 этаже, а на 8 этаже, в **скайбридж-лаундже**, соединяющем корпуса, проходит промежуточная проверка. Один раунд — один отдел, один отдел — один этаж.

| Этаж | Отдел | Стр. |
|---|---|---|
| 15F (восточный корпус) | Смотровая площадка · итоговая проверка | 15 Итоговое резюме и тест (раунды 9–14) |
| 14F | Центр информационной безопасности и управления данными | 14 Безопасность и управление качеством данных |
| 13F | Подразделение робо-советников | 13 Проектирование финтех-сервисов на основе данных |
| 12F | Студия визуализации данных | 12 Визуализация финтех-данных |
| 11F | Лаборатория рыночных данных | 11 Модели глубокого обучения и анализ временных рядов |
| 10F | Лаборатория моделирования кредитного риска | 10 Модели регрессии (2) — логистическая, деревья решений, инжиниринг признаков |
| 9F | Отдел ценообразования страхования | 09 Модели регрессии (1) |
| 8F (скайбридж) | Зал промежуточной проверки | 08 Промежуточное резюме и тест (раунды 1–7) |
| 7F | Зал проверки моделей | 07 Оценка моделей анализа данных |
| 6F | Отдел анализа оттока клиентов | 06 Практика анализа данных — KNN, SVM, разбиение, стандартизация |
| 5F | Центр предобработки данных | 05 Модели классификации (1) — Colab и предобработка |
| 4F | Отдел поддержки аналитических инструментов | 04 Понятия анализа данных |
| 3F | Отдел планирования данных | 03 Подготовка к анализу — план сбора |
| 2F | Команда сбора данных | 02 Технологии сбора финтех-данных |
| 1F | Отдел стратегического планирования финтеха | 01 Понимание финтех-индустрии и финтех-данных |
| L | Холл · стойка информации | Оглавление |

Все 16 обложек — пиксель-арт 16-бит. 3D рисуется через three.js (CDN jsdelivr). Если его не удалось загрузить, переходить можно и по указателю справа. Настройки компании и филиалов — вымышленные, для пояснения.

## Состав и поединки

| Стр. | Учебные данные | Поединки | Результаты |
|---|---|---|---|
| [01](01_fintech_industry.ru.html) | 10 127 клиентов банка | Поведение 1 столбец против демографии 16 столбцов (AUC) | Дрозофила |
| [02](02_data_collection.ru.html) | Страхование 1 338 человек · фишинг 1 353 записи | Проверено 600 записей против 947 ошибок меток (полнота) | Дрозофила |
| [03](03_collection_plan.ru.html) | 78 столбцов данных о кредитах · цены акций | Сбор раз в месяц против ежедневного (погрешность) | АбаБот |
| [04](04_analysis_concepts.ru.html) | Клиенты банка | k=15 по баллу на контроле против 99,8% на обучении при k=1 | Дрозофила |
| [05](05_preprocessing.ru.html) | Клиенты банка | Сохранить категорию Unknown против удаления строк | Ничья |
| [06](06_knn_svm.ru.html) | Клиенты банка | SVM со стандартизацией против без неё (полнота) | Дрозофила |
| [07](07_model_evaluation.ru.html) | 63 326 случаев страхования путешествий | Логистическая регрессия против «никто не обращается» | Условно |
| [08](08_midterm_review.ru.html) | — | Промежуточная проверка: 35 вопросов из учебника · 7 расчётных задач | — |
| [09](09_regression.ru.html) | 1 000 клиентов магазина · страхование | Линейная против KNN-регрессии (экстраполяция MAE) | Дрозофила |
| [10](10_logistic_tree.ru.html) | Клиенты банка · страхование · дефолт 6 819 компаний | 3 базовых признака против 6 созданных (R²) | АбаБот |
| [11](11_deep_learning_timeseries.ru.html) | Цены акций 2013–2019 | «Завтра = сегодня» против AR(10) (MAE) | Дрозофила |
| [12](12_visualization.ru.html) | Страхование · цены акций · международные показатели | Медиана против среднего (MAE / RMSE) | Условно |
| [13](13_robo_advisor.ru.html) | Цены акций 2013–2019 | Купить и держать против пересечения скользящих средних (Amazon / биткоин) | Условно |
| [14](14_security_quality.ru.html) | Страхование · полный исходный набор | Слабое обезличивание против сильного (количество людей под риском) | АбаБот |
| [15](15_final_review.ru.html) | — | Итоговая проверка: 30 вопросов из учебника · 6 расчётных задач | — |

Итоги поединков: дрозофила 6 · АбаБот 3 · условно 3 · ничья 1. Чтобы не возникало вывода «достаточно сомневаться, чтобы выиграть», результаты разделены по критериям.

## Структура страниц раундов

3D-головной офис → обложка → герой → **Для тех, кто пришёл впервые — эта страница в 3 строках** → команда лаборатории → почему эта тема → этапы ①②③ → **Панель одним взглядом** → поединок → итоги → заключение → индекс знаний → пакет онтологии и библиографии → нижний колонтитул.

На каждом этапе: главная мысль этапа · почему выбран этот метод · **ассистент, который не любит математические формулы, задаёт вопросы за вас** (школьный раздел математики → таблица частей формулы → разобрать на числах) · в быту это · в анализе данных · беседа этапа · эксперимент · разбор и ограничения · как применить на работе · свёрнутый код на Python · вопросы для проверки (на этапе ③ — один вопрос **Суждение ИИ**).

Все экраны на белом фоне, каждая страница открывается без внешних файлов (CDN только для шрифтов и 3D).

## Практические ноутбуки и руководство для преподавателя

- **Ноутбуки Colab по раундам** `notebooks/` — 13 шт. (01–07, 09–14). Они пересчитывают цифры экспериментов и поединков на страницах на тех же данных и с тем же seed (42), сохранённые результаты выполнения тоже есть. В поле «3 строки» и в блоках кода на каждой странице есть ссылка «Открыть в Colab».
  Пример: [Открыть ноутбук 01 в Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Руководство для ведущего** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — порядок проведения на 100 минут, 3 строки и ключевые этапы по раундам, настройки поединков, фразы для доски, что записано иначе, чем в исходных данных.

## Практика анализа данных своими руками (отдельный материал)

Отдельная серия, не связанная с раундами курса: вы **сами запускаете** код практики fintech-data и **читаете результат**.

| Часть | Страница | Код · данные | Описание изображения |
|---|---|---|---|
| #01 · Загрузка 6 открытых финансовых наборов данных | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ru.html) | [`hands_on/01/`](hands_on/01/) — скопировать Revolution–Revolution6 под именами код A–F, оригиналы, исполняемый ноутбук, данные | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 проходит так: сотрудники лаборатории делятся на две команды (команда дрозофилы: Исследователь-дрозофила · Сия · Хару · X2 / команда АбаБота: АбаБот · Моа · X1 · X3), проводят групповые и индивидуальные выступления, визуальный поединок и консультации, а Доктор судит. В каждом раунде есть: что делает код · сводка данных · результат выполнения · угол суждения ИИ · вопросы для проверки.

## Учтённые замечания

- **Проверка по методике обучения (сначала принцип):** 13 вопросов «Суждение ИИ», разбор чтения обозначений (Σ, e, φ, σ, R² и т. д.), добавлены расчёты вручную — `src/pages/_teaching.py`
- **Аудит персонажей (persona-review):** исправлены ошибки в примерах кода, исправлено наложение подписей на панелях, добавлены работающие ноутбуки Colab и руководство для преподавателя; на телефоне (ширина ≤ 700px) и в режиме экономии трафика 3D-башня загружается только по нажатию кнопки

## Где записано иначе, чем в исходных данных (основное)

| Раунд | Исходные данные | Эта серия |
|---|---|---|
| 5·6·9·10 | Учебные данные с рыбой, вином и окунем | Тот же ход работы на данных fintech-data: банк, страхование, маркетинг |
| 11 | Цены PayPal через yfinance (меняются при каждом запуске) | Цены 2013–2019 из репозитория + добавлено сравнение с «завтра = сегодня» |
| 7 | Пример страховых выплат «точность 77% → 97%» | На тех же данных «никто не обращается» даёт 98,5%, поэтому объяснено через полноту и AUC |
| 7 | Доля ухода клиентов банка 99:1 | Фактически 84:16 (8 500 : 1 627) |
| 3·4·5 | Вопрос, где отмеченный правильный ответ в тесте не совпадает с разбором | Исправлено на промежуточной проверке раунда 8 |
| Номер раунда | Раунды 8–13 конспекта | Раунды 9–14 этой серии (промежуточная проверка на раунде 8) |

Подробности — в блоке «Где записано иначе, чем в исходных данных» внизу каждой страницы. Финансовые раунды (11 и 13) и эксперименты с ценами акций **носят учебный характер и не являются инвестиционной консультацией.**

## Файлы

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Пересобрать

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Добавить изображения обложек

Поместите изображения, полученные от Genspark, в папку `incoming/` в корне репозитория под именами `cover_00.png` … `cover_15.png`, затем:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Источник

- Ан Сансон (2024). Основы анализа финтех-данных, конспекты лекций раундов 1–13, v1.0–1.1 (NCS финтех-анализ данных 2001010802_19v2).
- Учебные данные: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Текст · Ан Сансон ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · генеральный директор M-Robo

Имена, образы и рисунки персонажей (Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · Сия · Моа · X1–X3) принадлежат Ан Сансону (лицу) и не могут использоваться без разрешения. Изображения: набор персонажей (fruitfly-lab-expressions @ 86d04ac, набор персонажей ahnboat_lab_explainer).

---

<a id="vi"></a>

# Cơ sở phân tích dữ liệu fintech — Giải thích phòng nghiên cứu

![Màn hình mục lục Cơ sở phân tích dữ liệu fintech](assets/og_series.jpg)

> Dữ liệu của công ty fintech đến từ đâu, được làm sạch thế nào, dự đoán điều gì và được bảo vệ ra sao?

Chuỗi này dựng lại bản thảo bài giảng 「Cơ sở phân tích dữ liệu fintech」 bài 1~13 thành **trang giải thích phòng nghiên cứu cho người không chuyên**. Có kiểm tra giữa kỳ (bài 8) và tổng kết cuối kỳ (bài 15) xen kẽ, nên **tổng cộng 15 bài**. Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt; trong các đối đầu, thực tập sinh Sia và Moa làm trọng tài, còn các thành viên X1·X2·X3 chưa công bố ngồi ghế khán giả.

Mọi thí nghiệm, đối đầu và bảng điều khiển đều được tính từ **dữ liệu tài chính công khai thật của [fintech-data](https://github.com/fintech-data)**, đã sao chép vào thư mục `data/` của kho này.

- **Xem ngay:** https://adminmrobo.github.io/fintech_data_analysis/index.vi.html

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Màn hình đầu — tòa tháp trụ sở Yeouido của FinData Group (3D)

Trụ sở Yeouido của công ty fintech giả định **FinData Group** là **tòa tháp đôi**. Tòa Tây có tầng 1~7 (Phần 1), cánh Đông có tầng 9~14 (Phần 2) và đài quan sát tầng 15, còn **sảnh cầu nối tầng 8** nối hai cánh là nơi kiểm tra giữa kỳ. Mỗi bài tương ứng một phòng ban, mỗi phòng ban một tầng.

| Tầng | Phòng ban | Trang |
|---|---|---|
| 15F (cánh Đông) | Đài quan sát · kiểm tra cuối kỳ | 15 Tổng kết cuối kỳ và câu đố (bài 9~14) |
| 14F | Trung tâm bảo mật thông tin·quản trị dữ liệu | 14 Bảo mật và quản lý chất lượng dữ liệu |
| 13F | Bộ phận robo-advisor | 13 Lập kế hoạch dịch vụ fintech dựa trên dữ liệu |
| 12F | Studio trực quan hóa dữ liệu | 12 Trực quan hóa dữ liệu fintech |
| 11F | Phòng dữ liệu thị trường | 11 Mô hình học sâu và phân tích dữ liệu chuỗi thời gian |
| 10F | Phòng mô hình hóa rủi ro tín dụng | 10 Mô hình hồi quy (2) — logistic·cây quyết định·kỹ thuật đặc trưng |
| 9F | Đội định giá bảo hiểm | 09 Mô hình hồi quy (1) |
| 8F (sảnh cầu nối) | Sảnh kiểm tra giữa kỳ | 08 Tổng kết giữa kỳ và câu đố (bài 1~7) |
| 7F | Phòng kiểm định mô hình | 07 Đánh giá mô hình phân tích dữ liệu |
| 6F | Nhóm phân tích rời bỏ khách hàng | 06 Thực hành phân tích dữ liệu — KNN·SVM·chia tập·chuẩn hóa |
| 5F | Trung tâm tiền xử lý dữ liệu | 05 Mô hình phân loại (1) — Colab và tiền xử lý |
| 4F | Phòng hỗ trợ công cụ phân tích | 04 Hiểu khái niệm phân tích dữ liệu |
| 3F | Phòng kế hoạch dữ liệu | 03 Chuẩn bị phân tích dữ liệu — kế hoạch thu thập |
| 2F | Nhóm thu thập dữ liệu | 02 Kỹ thuật thu thập dữ liệu fintech |
| 1F | Phòng Chiến lược Fintech | 01 Hiểu ngành fintech và dữ liệu fintech |
| L | Sảnh · bàn hướng dẫn | Mục lục |

16 ảnh bìa đều là pixel art 16-bit. Phần 3D được vẽ bằng three.js (CDN jsdelivr). Nếu không tải được, vẫn có thể di chuyển bằng bảng chỉ dẫn bên phải. Thiết lập công ty·chi nhánh chỉ là thiết lập minh họa giả định.

## Cấu trúc và đối đầu

| Trang | Dữ liệu thực hành | Đối đầu | Kết quả |
|---|---|---|---|
| [01](01_fintech_industry.vi.html) | Ngân hàng 10.127 khách | Hành vi 1 cột vs nhân khẩu 16 cột (AUC) | Ruồi giấm |
| [02](02_data_collection.vi.html) | Bảo hiểm 1.338 người · phishing 1.353 website | 600 hồ sơ kiểm tra vs 947 lỗi nhãn (độ nhạy) | Ruồi giấm |
| [03](03_collection_plan.vi.html) | Từ điển khoản vay 78 cột · giá cổ phiếu | Thu thập hằng tháng vs hằng ngày (sai số) | AbaBot |
| [04](04_analysis_concepts.vi.html) | Khách ngân hàng | k=15 chọn theo điểm kiểm tra vs k=1 điểm học 99,8% | Ruồi giấm |
| [05](05_preprocessing.vi.html) | Khách ngân hàng | Giữ danh mục Unknown vs xóa hàng | Hòa |
| [06](06_knn_svm.vi.html) | Khách ngân hàng | SVM có chuẩn hóa vs SVM thô (độ nhạy) | Ruồi giấm |
| [07](07_model_evaluation.vi.html) | Bảo hiểm du lịch 63.326 hồ sơ | Logistic vs "tất cả đều không yêu cầu" | Có điều kiện |
| [08](08_midterm_review.vi.html) | — | Kiểm tra giữa kỳ: 35 câu giáo án · 7 bài toán | — |
| [09](09_regression.vi.html) | Trung tâm thương mại 1.000 người · bảo hiểm | Hồi quy tuyến tính vs KNN (MAE ngoại suy) | Ruồi giấm |
| [10](10_logistic_tree.vi.html) | Khách ngân hàng · bảo hiểm · 6.819 công ty vỡ nợ | 3 đặc trưng gốc vs 6 đặc trưng tạo ra (R²) | AbaBot |
| [11](11_deep_learning_timeseries.vi.html) | Giá cổ phiếu 2013~2019 | "Ngày mai = hôm nay" vs AR(10) (MAE) | Ruồi giấm |
| [12](12_visualization.vi.html) | Bảo hiểm · giá cổ phiếu · chỉ số quốc tế | Trung vị vs trung bình (MAE / RMSE) | Có điều kiện |
| [13](13_robo_advisor.vi.html) | Giá cổ phiếu 2013~2019 | Giữ mua vs giao cắt trung bình động (Amazon / Bitcoin) | Có điều kiện |
| [14](14_security_quality.vi.html) | Bảo hiểm · toàn bộ dữ liệu gốc | Khử định danh ít gộp vs gộp mạnh (số người rủi ro) | AbaBot |
| [15](15_final_review.vi.html) | — | Kiểm tra cuối kỳ: 30 câu giáo án · 6 bài toán | — |

Kết quả đối đầu là Ruồi giấm 6 · AbaBot 3 · có điều kiện 3 · hòa 1, được tách ra để không tạo hiểu lầm rằng "chỉ cần nghi ngờ là thắng".

## Cấu trúc trang của từng bài

Tòa tháp 3D → bìa → phần mở đầu → **Dành cho người mới — trang này trong 3 dòng** → thành viên phòng nghiên cứu → vì sao chọn chủ đề này → các bước ①②③ → **Bảng điều khiển một lượt** → đối đầu → tổng kết → lời kết → chỉ mục tri thức → gói bản thể học·thư mục → chân trang.

Mỗi bước gồm: một điều cần mang theo · vì sao dùng phương pháp này · **Trợ lý không giỏi toán sẽ hỏi thay bạn về công thức** (đơn vị toán ở trường → bảng các mảnh công thức → thử một lần bằng số) · Quy đổi sang đời thường | Trong phân tích dữ liệu · hội thoại trong bước · thí nghiệm · cách giải và giới hạn · khi dùng trong công việc · mã Python gấp lại · câu đố kiểm tra (bước ③ có 1 câu **phán đoán của AI**).

Màn hình đều nền trắng, mỗi trang mở được mà không cần tệp ngoài (chỉ phông chữ và 3D dùng CDN).

## Sổ tay thực hành và hướng dẫn cho giảng viên

- **Sổ Colab theo từng bài** `notebooks/` — 13 sổ (01~07, 09~14). Tính lại các số liệu của thí nghiệm và đối đầu trong trang với cùng dữ liệu và cùng seed (42), có lưu cả kết quả chạy. Hộp 3 dòng tóm tắt và hộp mã của mỗi trang đều có liên kết 「Mở trong Colab」.
  Ví dụ: [Mở sổ 01 trong Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Hướng dẫn tiến hành cho giảng viên** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — thứ tự tiến hành theo 100 phút, tóm tắt 3 dòng từng bài, ý cốt lõi từng bước, thiết lập đối đầu, câu ghi bảng, chỗ khác dữ liệu gốc.

## Phần thực hành phân tích dữ liệu thật (nội dung độc lập)

Tách biệt với các bài học, đây là chuỗi **tự chạy mã thực hành fintech-data và đọc kết quả**.

| Phần | Trang | Mã·dữ liệu | Chỉ dẫn hình ảnh |
|---|---|---|---|
| #01 · Nạp 6 bộ mã dữ liệu tài chính công khai | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.vi.html) | [`hands_on/01/`](hands_on/01/) — sao chép Revolution~Revolution6 theo tên mã A~F, bản gốc·sổ đã chạy·dữ liệu | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 được tiến hành bằng cách chia thành hai đội (đội Ruồi giấm: Nhà nghiên cứu Ruồi giấm·Sia·Haru·X2 / đội AbaBot: AbaBot·Moa·X1·X3): báo cáo nhóm, báo cáo cá nhân, đối đầu trực quan hóa, tư vấn; Tiến sĩ làm trọng tài. Mỗi vòng có việc mã làm gì · tóm tắt dữ liệu · kết quả chạy · góc phán đoán của AI · câu đố kiểm tra.

## Phản hồi đã áp dụng

- **Rà soát kỹ năng sư phạm (nguyên tắc trước, sư phạm sau):** 13 câu phán đoán của AI, cách đọc ký hiệu (Σ·e·φ·σ·R² v.v.), bổ sung ví dụ tính tay — `src/pages/_teaching.py`
- **Kiểm toán persona (persona-review):** sửa lỗi ví dụ mã, sửa nhãn bảng điều khiển bị chồng lên nhau, thêm sổ Colab chạy được và hướng dẫn giảng viên, trên điện thoại (rộng ≤700px) hoặc chế độ tiết kiệm dữ liệu chỉ tải tòa tháp 3D khi bấm nút

## Chỗ viết khác dữ liệu gốc (các mục chính)

| Bài | Dữ liệu gốc | Chuỗi này |
|---|---|---|
| 5·6·9·10 | Dữ liệu thực hành cá·rượu vang·cá vược | Dữ liệu ngân hàng·bảo hiểm·tiếp thị của fintech-data theo cùng quy trình |
| 11 | Giá PayPal qua yfinance (thay đổi theo thời điểm chạy) | Giá cổ phiếu 2013~2019 trong kho + thêm so sánh với "ngày mai = hôm nay" |
| 7 | Ví dụ yêu cầu bảo hiểm "chính xác 77% → 97%" | Trên cùng dữ liệu, "không ai yêu cầu" đạt 98,5% nên giải thích bằng độ nhạy·AUC |
| 7 | Tỷ lệ rời bỏ ngân hàng 99:1 | Thực tế 84:16 (8,500 : 1,627) |
| 3·4·5 | Câu trong phần làm bài có đáp án đánh dấu khác lời giải | Đã sửa ở kiểm tra giữa kỳ bài 8 |
| Số bài | Bản thảo bài 8~13 | Bài 9~14 của chuỗi này (kiểm tra giữa kỳ ở bài 8) |

Chi tiết có trong mục "Chỗ viết khác dữ liệu gốc" ở chân trang từng trang. Các bài tài chính (11·13) và thí nghiệm giá cổ phiếu **chỉ mang tính giáo dục và không phải tư vấn đầu tư.**

## Tệp

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Build lại

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Đưa ảnh bìa vào

Đặt các ảnh nhận từ Genspark vào thư mục `incoming/` ở gốc kho với tên `cover_00.png` ~ `cover_15.png`, rồi:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Nguồn

- Ahn Sangsun (2024). Bản thảo bài giảng Cơ sở phân tích dữ liệu fintech bài 1~13 v1.0~1.1 (NCS Phân tích dữ liệu fintech 2001010802_19v2).
- Dữ liệu thực hành: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

Viết bởi Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · Giám đốc M-Robo

Tên, thiết lập và bản quyền hình vẽ của nhân vật (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Sia · Moa · X1~X3) thuộc về Ahn Sangsun (cá nhân), không được dùng khi chưa có sự đồng ý. Hình: bộ nhân vật (fruitfly-lab-expressions @ 86d04ac, bộ nhân vật ahnboat_lab_explainer).

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Основы анализа финтех-данных — комментарии лаборатории

![Оглавление серии Основы анализа финтех-данных](assets/og_series.jpg)

> Откуда берутся данные финтех-компании, как их очищают, что они предсказывают и как их защищают?

Эта серия переписывает конспект «Основы анализа финтех-данных», раунды 1–13, в **лабораторный разбор для читателей без технического образования**. Вставлены итоговые резюме и тесты на раунде 8 (промежуточный) и раунде 15 (итоговый) — **всего 15 раундов**. Ведут Доктор, ассистент (Хару), Исследователь-дрозофила и АбаБот; в поединках стажёры Сия и Моа судят, а ещё не раскрытые сотрудники X1, X2 и X3 сидят в зале.

Все эксперименты, поединки и панели посчитаны на **реальных открытых финансовых данных [fintech-data](https://github.com/fintech-data)**, скопированных в папку `data/` этого репозитория.

- **Открыть сразу:** https://adminmrobo.github.io/fintech_data_analysis/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Как выбрать: в меню вверху страницы — поле выбора языка 🌐, или нижний правый баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте в конец адреса, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Первый экран — головной офис группы FinData в Ёидо (3D)

Головной офис вымышленной финтех-компании **FinData Group** в Ёидо — **башни-близнецы**. В западном корпусе этажи 1–7 (часть 1), в восточном корпусе высокие этажи 9–14 (часть 2) и смотровая площадка на 15 этаже, а на 8 этаже, в **скайбридж-лаундже**, соединяющем корпуса, проходит промежуточная проверка. Один раунд — один отдел, один отдел — один этаж.

| Этаж | Отдел | Стр. |
|---|---|---|
| 15F (восточный корпус) | Смотровая площадка · итоговая проверка | 15 Итоговое резюме и тест (раунды 9–14) |
| 14F | Центр информационной безопасности и управления данными | 14 Безопасность и управление качеством данных |
| 13F | Подразделение робо-советников | 13 Проектирование финтех-сервисов на основе данных |
| 12F | Студия визуализации данных | 12 Визуализация финтех-данных |
| 11F | Лаборатория рыночных данных | 11 Модели глубокого обучения и анализ временных рядов |
| 10F | Лаборатория моделирования кредитного риска | 10 Модели регрессии (2) — логистическая, деревья решений, инжиниринг признаков |
| 9F | Отдел ценообразования страхования | 09 Модели регрессии (1) |
| 8F (скайбридж) | Зал промежуточной проверки | 08 Промежуточное резюме и тест (раунды 1–7) |
| 7F | Зал проверки моделей | 07 Оценка моделей анализа данных |
| 6F | Отдел анализа оттока клиентов | 06 Практика анализа данных — KNN, SVM, разбиение, стандартизация |
| 5F | Центр предобработки данных | 05 Модели классификации (1) — Colab и предобработка |
| 4F | Отдел поддержки аналитических инструментов | 04 Понятия анализа данных |
| 3F | Отдел планирования данных | 03 Подготовка к анализу — план сбора |
| 2F | Команда сбора данных | 02 Технологии сбора финтех-данных |
| 1F | Отдел стратегического планирования финтеха | 01 Понимание финтех-индустрии и финтех-данных |
| L | Холл · стойка информации | Оглавление |

Все 16 обложек — пиксель-арт 16-бит. 3D рисуется через three.js (CDN jsdelivr). Если его не удалось загрузить, переходить можно и по указателю справа. Настройки компании и филиалов — вымышленные, для пояснения.

## Состав и поединки

| Стр. | Учебные данные | Поединки | Результаты |
|---|---|---|---|
| [01](01_fintech_industry.ru.html) | 10 127 клиентов банка | Поведение 1 столбец против демографии 16 столбцов (AUC) | Дрозофила |
| [02](02_data_collection.ru.html) | Страхование 1 338 человек · фишинг 1 353 записи | Проверено 600 записей против 947 ошибок меток (полнота) | Дрозофила |
| [03](03_collection_plan.ru.html) | 78 столбцов данных о кредитах · цены акций | Сбор раз в месяц против ежедневного (погрешность) | АбаБот |
| [04](04_analysis_concepts.ru.html) | Клиенты банка | k=15 по баллу на контроле против 99,8% на обучении при k=1 | Дрозофила |
| [05](05_preprocessing.ru.html) | Клиенты банка | Сохранить категорию Unknown против удаления строк | Ничья |
| [06](06_knn_svm.ru.html) | Клиенты банка | SVM со стандартизацией против без неё (полнота) | Дрозофила |
| [07](07_model_evaluation.ru.html) | 63 326 случаев страхования путешествий | Логистическая регрессия против «никто не обращается» | Условно |
| [08](08_midterm_review.ru.html) | — | Промежуточная проверка: 35 вопросов из учебника · 7 расчётных задач | — |
| [09](09_regression.ru.html) | 1 000 клиентов магазина · страхование | Линейная против KNN-регрессии (экстраполяция MAE) | Дрозофила |
| [10](10_logistic_tree.ru.html) | Клиенты банка · страхование · дефолт 6 819 компаний | 3 базовых признака против 6 созданных (R²) | АбаБот |
| [11](11_deep_learning_timeseries.ru.html) | Цены акций 2013–2019 | «Завтра = сегодня» против AR(10) (MAE) | Дрозофила |
| [12](12_visualization.ru.html) | Страхование · цены акций · международные показатели | Медиана против среднего (MAE / RMSE) | Условно |
| [13](13_robo_advisor.ru.html) | Цены акций 2013–2019 | Купить и держать против пересечения скользящих средних (Amazon / биткоин) | Условно |
| [14](14_security_quality.ru.html) | Страхование · полный исходный набор | Слабое обезличивание против сильного (количество людей под риском) | АбаБот |
| [15](15_final_review.ru.html) | — | Итоговая проверка: 30 вопросов из учебника · 6 расчётных задач | — |

Итоги поединков: дрозофила 6 · АбаБот 3 · условно 3 · ничья 1. Чтобы не возникало вывода «достаточно сомневаться, чтобы выиграть», результаты разделены по критериям.

## Структура страниц раундов

3D-головной офис → обложка → герой → **Для тех, кто пришёл впервые — эта страница в 3 строках** → команда лаборатории → почему эта тема → этапы ①②③ → **Панель одним взглядом** → поединок → итоги → заключение → индекс знаний → пакет онтологии и библиографии → нижний колонтитул.

На каждом этапе: главная мысль этапа · почему выбран этот метод · **ассистент, который не любит математические формулы, задаёт вопросы за вас** (школьный раздел математики → таблица частей формулы → разобрать на числах) · в быту это · в анализе данных · беседа этапа · эксперимент · разбор и ограничения · как применить на работе · свёрнутый код на Python · вопросы для проверки (на этапе ③ — один вопрос **Суждение ИИ**).

Все экраны на белом фоне, каждая страница открывается без внешних файлов (CDN только для шрифтов и 3D).

## Практические ноутбуки и руководство для преподавателя

- **Ноутбуки Colab по раундам** `notebooks/` — 13 шт. (01–07, 09–14). Они пересчитывают цифры экспериментов и поединков на страницах на тех же данных и с тем же seed (42), сохранённые результаты выполнения тоже есть. В поле «3 строки» и в блоках кода на каждой странице есть ссылка «Открыть в Colab».
  Пример: [Открыть ноутбук 01 в Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Руководство для ведущего** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — порядок проведения на 100 минут, 3 строки и ключевые этапы по раундам, настройки поединков, фразы для доски, что записано иначе, чем в исходных данных.

## Практика анализа данных своими руками (отдельный материал)

Отдельная серия, не связанная с раундами курса: вы **сами запускаете** код практики fintech-data и **читаете результат**.

| Часть | Страница | Код · данные | Описание изображения |
|---|---|---|---|
| #01 · Загрузка 6 открытых финансовых наборов данных | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ru.html) | [`hands_on/01/`](hands_on/01/) — скопировать Revolution–Revolution6 под именами код A–F, оригиналы, исполняемый ноутбук, данные | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 проходит так: сотрудники лаборатории делятся на две команды (команда дрозофилы: Исследователь-дрозофила · Сия · Хару · X2 / команда АбаБота: АбаБот · Моа · X1 · X3), проводят групповые и индивидуальные выступления, визуальный поединок и консультации, а Доктор судит. В каждом раунде есть: что делает код · сводка данных · результат выполнения · угол суждения ИИ · вопросы для проверки.

## Учтённые замечания

- **Проверка по методике обучения (сначала принцип):** 13 вопросов «Суждение ИИ», разбор чтения обозначений (Σ, e, φ, σ, R² и т. д.), добавлены расчёты вручную — `src/pages/_teaching.py`
- **Аудит персонажей (persona-review):** исправлены ошибки в примерах кода, исправлено наложение подписей на панелях, добавлены работающие ноутбуки Colab и руководство для преподавателя; на телефоне (ширина ≤ 700px) и в режиме экономии трафика 3D-башня загружается только по нажатию кнопки

## Где записано иначе, чем в исходных данных (основное)

| Раунд | Исходные данные | Эта серия |
|---|---|---|
| 5·6·9·10 | Учебные данные с рыбой, вином и окунем | Тот же ход работы на данных fintech-data: банк, страхование, маркетинг |
| 11 | Цены PayPal через yfinance (меняются при каждом запуске) | Цены 2013–2019 из репозитория + добавлено сравнение с «завтра = сегодня» |
| 7 | Пример страховых выплат «точность 77% → 97%» | На тех же данных «никто не обращается» даёт 98,5%, поэтому объяснено через полноту и AUC |
| 7 | Доля ухода клиентов банка 99:1 | Фактически 84:16 (8 500 : 1 627) |
| 3·4·5 | Вопрос, где отмеченный правильный ответ в тесте не совпадает с разбором | Исправлено на промежуточной проверке раунда 8 |
| Номер раунда | Раунды 8–13 конспекта | Раунды 9–14 этой серии (промежуточная проверка на раунде 8) |

Подробности — в блоке «Где записано иначе, чем в исходных данных» внизу каждой страницы. Финансовые раунды (11 и 13) и эксперименты с ценами акций **носят учебный характер и не являются инвестиционной консультацией.**

## Файлы

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Пересобрать

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Добавить изображения обложек

Поместите изображения, полученные от Genspark, в папку `incoming/` в корне репозитория под именами `cover_00.png` … `cover_15.png`, затем:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Источник

- Ан Сансон (2024). Основы анализа финтех-данных, конспекты лекций раундов 1–13, v1.0–1.1 (NCS финтех-анализ данных 2001010802_19v2).
- Учебные данные: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Текст · Ан Сансон ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · генеральный директор M-Robo

Имена, образы и рисунки персонажей (Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · Сия · Моа · X1–X3) принадлежат Ан Сансону (лицу) и не могут использоваться без разрешения. Изображения: набор персонажей (fruitfly-lab-expressions @ 86d04ac, набор персонажей ahnboat_lab_explainer).

---

<a id="en"></a>

# Fundamentals of Fintech Data Analysis — Lab Explainer

![Table of contents screen for Fundamentals of Fintech Data Analysis](assets/og_series.jpg)

> Where does fintech company data come from, how is it refined, what does it predict, and how is it protected?

This series rebuilds the lecture manuscript 「Fundamentals of Fintech Data Analysis」 sessions 1–13 as **research-lab explainer pages for non-specialist readers**. Midterm (session 8) and final (session 15) review summaries and quizzes are inserted, for **15 sessions in total**. The Doctor, the Assistant (Haru), the Fruit Fly Researcher, and AbaBot host. In the Showdowns, Intern Sia and Moa serve as judges, and family members X1, X2, and X3, not yet revealed, sit in the audience.

All experiments, showdowns, and dashboards were computed by copying **real public financial data from [fintech-data](https://github.com/fintech-data)** into this repository's `data/` folder.

- **View now:** https://adminmrobo.github.io/fintech_data_analysis/index.en.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick one from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visiting a Korean page, if your browser language is supported, you're moved to that language edition. If you come in via a translated URL, it opens as is.
- Append `?lang=en` (and so on) to the URL to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Opening screen — 3D view of the FinData Group Yeouido headquarters tower

The Yeouido headquarters of the fictional fintech company **FinData Group** is a twin tower. The west wing holds floors 1–7 (Part 1), the high floors of the east wing hold floors 9–14 (Part 2) and a 15th-floor observation deck, and the **8th-floor skybridge lounge** connecting the two wings hosts the midterm check. Each session is one department, and each department is one floor.

| Floor | Department | Page |
|---|---|---|
| 15F (east wing) | Observation deck · final check | 15 Final summary and quiz (Sessions 9–14) |
| 14F | Information Security and Data Governance Center | 14 Data security and quality management |
| 13F | Robo-advisor business unit | 13 Designing data-driven fintech services |
| 12F | Data Visualization Studio | 12 Fintech data visualization |
| 11F | Market Data Lab | 11 Deep learning models and time series data analysis |
| 10F | Credit Risk Modeling Lab | 10 Regression (2) — logistic, decision trees, feature engineering |
| 9F | Insurance Pricing Team | 09 Regression (1) |
| 8F (Skybridge) | Midterm Check Lounge | 08 Midterm summary and quiz (Sessions 1–7) |
| 7F | Model Validation Lab | 07 Evaluating data analysis models |
| 6F | Customer Churn Analysis Team | 06 Data analysis practice — KNN, SVM, splitting, standardization |
| 5F | Data Preparation Center | 05 Classification (1) — Colab and preprocessing |
| 4F | Analysis Tools Support Desk | 04 Understanding data analysis concepts |
| 3F | Data Planning Office | 03 Preparing for data analysis — collection planning |
| 2F | Data Collection Team | 02 Fintech data collection techniques |
| 1F | Fintech Strategy Planning Office | 01 Understanding the fintech industry and fintech data |
| L | Lobby · information desk | Contents |

All 16 cover images are 16-bit pixel art. The 3D view is drawn with three.js (jsDelivr CDN). If it fails to load, you can still navigate with the signboard on the right. Company and branch settings are fictional, for illustration only.

## Structure and showdowns

| Page | Practice data | Showdowns | Results |
|---|---|---|---|
| [01](01_fintech_industry.en.html) | 10,127 bank customers | Behavior, 1 column vs demographics, 16 columns (AUC) | Fruit Fly |
| [02](02_data_collection.en.html) | 1,338 insurance · 1,353 phishing sites | Checked 600 cases vs 947 label errors (recall) | Fruit Fly |
| [03](03_collection_plan.en.html) | Loan data dictionary, 78 columns · stock prices | Monthly collection vs daily collection (error) | AbaBot |
| [04](04_analysis_concepts.en.html) | Bank customers | k=15 chosen by test score vs k=1 with 99.8% training score | Fruit Fly |
| [05](05_preprocessing.en.html) | Bank customers | Keep the Unknown category vs delete rows | Draw |
| [06](06_knn_svm.en.html) | Bank customers | Standardized SVM vs raw SVM (recall) | Fruit Fly |
| [07](07_model_evaluation.en.html) | 63,326 travel insurance records | Logistic regression vs "no claims for everyone" | Conditional |
| [08](08_midterm_review.en.html) | — | Midterm check: 35 textbook questions · 7 calculation problems | — |
| [09](09_regression.en.html) | 1,000 shopping mall customers · insurance | Linear vs KNN regression (extrapolation MAE) | Fruit Fly |
| [10](10_logistic_tree.en.html) | Bank customers · insurance · 6,819 bankrupt firms | 3 base features vs 6 engineered features (R²) | AbaBot |
| [11](11_deep_learning_timeseries.en.html) | Stock prices 2013–2019 | "Tomorrow = today" vs AR(10) (MAE) | Fruit Fly |
| [12](12_visualization.en.html) | Insurance · stock prices · international indicators | Median vs mean (MAE / RMSE) | Conditional |
| [13](13_robo_advisor.en.html) | Stock prices 2013–2019 | Buy and hold vs moving-average crossover (Amazon / Bitcoin) | Conditional |
| [14](14_security_quality.en.html) | Insurance · full raw data | Lightly grouped de-identification vs heavily grouped (number at risk) | AbaBot |
| [15](15_final_review.en.html) | — | Final check: 30 textbook questions · 6 calculation problems | — |

Showdown results: Fruit Fly 6 · AbaBot 3 · Conditional 3 · Draw 1. Split out so no one comes away thinking "just doubting always wins."

## Structure of each session page

3D headquarters tower → cover → hero → **For first-time readers — this page in 3 lines** → lab members → why this topic → steps ①②③ → **Dashboard at a glance** → showdown → summary → outro → knowledge index → ontology and bibliography package → footer.

In each step: one takeaway · why we use this method · **when the Assistant, who struggles with math notation, asks for you** (school math unit → table of formula pieces → try it with numbers) · in everyday terms | in data analysis · step dialogue · experiment · worked solution and limitations · using it at work · collapsed Python code · checkup quiz (step ③ includes one **AI judgment** question).

All screens have white backgrounds, and each page opens without external files (only fonts and 3D are loaded from a CDN).

## Practice notebooks and instructor guide

- **Per-session Colab notebooks** `notebooks/` — 13 total (01–07, 09–14). They recompute the experiment and showdown numbers on each page with the same data and the same seed (42), and the saved outputs are included. Each page's three-line summary box and code box has an "Open in Colab" link.
  Example: [Open notebook 01 in Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Instructor teaching guide** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — the run order for a 100-minute class, the 3-line summary of each session, the key points for each step, showdown setup, board lines, and where we differ from the raw data.

## Hands-on data analysis (standalone content)

Separate from the lecture sessions, this series lets you **run the fintech-data practice code yourself and read the results**.

| Part | Page | Code and data | Image prompt |
|---|---|---|---|
| #01 · Loading six public financial data code sets | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.en.html) | [`hands_on/01/`](hands_on/01/) — copies Revolution through Revolution6 under code names A–F; original, executed notebooks, data | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 is run by lab members split into two teams (Fruit Fly team: Fruit Fly Researcher, Sia, Haru, X2 / AbaBot team: AbaBot, Moa, X1, X3) through team presentations, individual presentations, visualization showdowns, and consultations, with the Doctor as referee. Each round has what the code does · data summary · run results · an AI judgment corner · a checkup quiz.

## Review feedback

- **Teaching-method skill review (principle-first teaching):** 13 AI judgment questions, how to read notation (Σ, e, φ, σ, R², etc.), added hand-calculation examples — `src/pages/_teaching.py`
- **Persona audit (persona-review):** fixed code example errors, fixed dashboard label overlaps, added runnable Colab notebooks and an instructor guide, and changed mobile (width 700px or less) and data-saver mode so the 3D tower loads only when the button is pressed

## Where we wrote differently from the raw data (main items)

| Session | Raw data | This series |
|---|---|---|
| 5·6·9·10 | Fish, wine, and sea bass practice data | The same process on fintech-data bank customer, insurance, and marketing data |
| 11 | yfinance PayPal stock prices (vary by run time) | Added Korean stock prices 2013–2019 from the repository + "tomorrow = today" baseline comparison |
| 7 | Insurance claim case "accuracy 77% → 97%" | On the same data, "no claims for everyone" scores 98.5%, so it is explained using recall and AUC |
| 7 | Bank churn ratio 99:1 | Actual 84:16 (8,500 : 1,627) |
| 3·4·5 | A question whose answer key differed from the explanation | Fixed in the Session 8 midterm check |
| Session number | Manuscript Sessions 8–13 | Sessions 9–14 of this series (midterm check inserted at Session 8) |

Details are in the "Where this differs from the source data" section of each page's footer. The finance sessions (11 and 13) and stock experiments are **for educational purposes only and are not investment advice.**

## Files

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Rebuild

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Adding cover images

Save the images from Genspark in the `incoming/` folder at the repository root with the names `cover_00.png` through `cover_15.png`, then:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Sources

- Ahn Sangsun (2024). Fundamentals of Fintech Data Analysis, lecture manuscripts for Sessions 1–13, v1.0–1.1 (NCS Fintech Data Analysis 2001010802_19v2).
- Practice data: fintech-data, Revolution through Revolution6, https://github.com/fintech-data

---

Written by Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · CEO, M-Robo Inc.

The names, settings, and artwork of the characters (the Doctor · the Assistant (Haru) · the Fruit Fly Researcher · AbaBot · Sia · Moa · X1–X3) are copyright Ahn Sangsun (individual) and may not be used without permission. Images: character pack (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer character pack).

---

<a id="zh"></a>

# 金融科技数据分析基础 — 研究室解读

![金融科技数据分析基础目录画面](assets/og_series.jpg)

> 金融科技公司的数据从哪里来，如何被整理，预测什么，又如何被保护？

本系列是将讲义「金融科技数据分析基础」第1~13课重新制作为**面向非专业读者的实验室解说页面**。在第8课(期中)和第15课(期末)插入总结与测验，**共15课**。博士 · 助手(Haru) · 果蝇研究员 · 算盘宝负责讲解，对决中实习生西娅·茉雅担任裁判，尚未公开的成员 X1·X2·X3 坐在观众席。

所有实验·对决·仪表板，都是将 **[fintech-data](https://github.com/fintech-data)的真实公开金融数据**复制到本仓库 `data/` 后计算的。

- **直接访问:** https://adminmrobo.github.io/fintech_data_analysis/index.zh.html

## 语言

本系列提供韩语原版及6种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为支持的语言，则会切换到该语言版本。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接访问 |
|---|---|---|
| 한국어 | `index.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 首页 — FinData 集团汝矣岛总部大楼 (3D)

虚构的金融科技企业 **FinData 集团(FinData Group)** 汝矣岛总部是**双子塔**。西楼有1~7层(第一部分)，东楼上层有9~14层(第二部分)和15层瞭望台，连接两栋楼的**第8层天桥休息室**进行期中检查。一门课对应一个部门，一个部门对应一层楼。

| 楼层 | 部门 | 页面 |
|---|---|---|
| 15F (东楼) | 瞭望台 · 期末检查 | 15 期末总结与测验 (第9~14课) |
| 14F | 信息保护·数据治理中心 | 14 数据安全与质量管理 |
| 13F | 智能投顾事业部 | 13 数据驱动的金融科技服务策划 |
| 12F | 数据可视化工作室 | 12 金融科技数据可视化 |
| 11F | 市场数据实验室 | 11 深度学习模型与时间序列数据分析 |
| 10F | 信用风险建模室 | 10 回归模型(2) — 逻辑回归·决策树·特征工程 |
| 9F | 保险定价团队 | 09 回归模型(1) |
| 8F (天桥) | 期中检查休息室 | 08 期中总结与测验 (第1~7课) |
| 7F | 模型验证室 | 07 数据分析模型的评估 |
| 6F | 客户流失分析团队 | 06 数据分析实践 — KNN·SVM·划分·标准化 |
| 5F | 数据预处理中心 | 05 分类模型(1) — Colab与预处理 |
| 4F | 分析工具支持室 | 04 数据分析概念的理解 |
| 3F | 数据策划室 | 03 数据分析的准备 — 收集计划 |
| 2F | 数据收集团队 | 02 金融科技数据收集技术 |
| 1F | 金融科技战略策划室 | 01 金融科技行业的理解与金融科技数据 |
| L | 大厅 · 服务台 | 目录 |

封面 16 张均为 16 位像素画。3D 使用 three.js(jsdelivr CDN)绘制。若无法加载，仅通过右侧指示牌也可以移动。公司·分公司设置为说明用虚构设定。

## 构成与对决

| 页面 | 实践数据 | 对决 | 结果 |
|---|---|---|---|
| [01](01_fintech_industry.zh.html) | 银行客户 10,127人 | 行为1列 vs 人口统计16列 (AUC) | 果蝇 |
| [02](02_data_collection.zh.html) | 保险1,338人 · 钓鱼1,353个 | 检查的600条 vs 标签错误947条 (召回率) | 果蝇 |
| [03](03_collection_plan.zh.html) | 贷款数据字典78列 · 股价 | 每月1次收集 vs 每天收集 (误差) | 算盘宝 |
| [04](04_analysis_concepts.zh.html) | 银行客户 | 按测试分数选出的 k=15 vs 训练分数99.8%的 k=1 | 果蝇 |
| [05](05_preprocessing.zh.html) | 银行客户 | 保留Unknown类别 vs 删除行 | 平局 |
| [06](06_knn_svm.zh.html) | 银行客户 | 标准化SVM vs 原样SVM (召回率) | 果蝇 |
| [07](07_model_evaluation.zh.html) | 旅行保险 63,326条 | 逻辑回归 vs “全部无理赔” | 有条件 |
| [08](08_midterm_review.zh.html) | — | 期中检查：教材35题 · 计算7题 | — |
| [09](09_regression.zh.html) | 购物网站1,000人 · 保险 | 线性 vs KNN回归 (外推MAE) | 果蝇 |
| [10](10_logistic_tree.zh.html) | 银行客户 · 保险 · 破产6,819家公司 | 基础特征3个 vs 构造特征6个 (R²) | 算盘宝 |
| [11](11_deep_learning_timeseries.zh.html) | 股价 2013~2019 | “明天 = 今天” vs AR(10) (MAE) | 果蝇 |
| [12](12_visualization.zh.html) | 保险 · 股价 · 国际指标 | 中位数 vs 平均值 (MAE / RMSE) | 有条件 |
| [13](13_robo_advisor.zh.html) | 股价 2013~2019 | 买入持有 vs 均线交叉 (亚马逊 / 比特币) | 有条件 |
| [14](14_security_quality.zh.html) | 保险 · 原始数据全部 | 细分去标识 vs 粗分去标识 (风险人数) | 算盘宝 |
| [15](15_final_review.zh.html) | — | 期末检查：教材30题 · 计算6题 | — |

对决结果为果蝇6 · 算盘宝3 · 有条件3 · 平局1，为避免“只要怀疑就赢”的误解而进行了区分。

## 各课次页面的结构

3D总部大楼 → 封面 → 英雄区 → **致初次来访者 — 本页用3行说明** → 实验室成员 → 为什么是这个主题 → 步骤①②③ → **一览仪表板** → 对决 → 总结 → 结语 → 知识索引 → 本体·文献包 → 页脚。

每个步骤包括：本步骤要带走的一件事 · 为什么用这种方法 · **助手(Haru)替不擅长数学公式的读者提问**(学校数学单元 → 公式片段表 → 用数字算一遍) · 用日常来比喻 | 在数据分析中 · 步骤对话 · 实验 · 解法与局限 · 工作中如何使用 · 折叠的Python代码 · 随堂测验(步骤③包含 **AI判断** 题1道)。

所有页面背景均为白色，各页面无需外部文件即可打开(仅字体·3D 使用 CDN)。

## 实践笔记本与讲师指南

- **各课次 Colab 笔记本** `notebooks/` — 共13个(01~07, 09~14)。用相同数据和相同种子(42)重新计算页面中的实验·对决数字，并保存了运行结果。各页面的3行摘要框与代码框中都有「在 Colab 中打开」链接。
  例：[在 Colab 中打开 01 笔记本](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **讲师授课指南** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 以100分钟为基准的授课流程、各课3行摘要·各步骤核心·对决设置·板书语句·与原始数据不同之处。

## 实际动手的数据分析篇 (独立内容)

与讲座课次分开，是**亲自运行 fintech-data 实践代码并阅读结果**的系列。

| 篇 | 页面 | 代码·数据 | 图像说明 |
|---|---|---|---|
| #01 · 导入6个公开金融数据代码 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.zh.html) | [`hands_on/01/`](hands_on/01/) — 以代码 A~F 名称复制 Revolution~Revolution6，原始·运行版笔记本·数据 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 中，实验室成员分为两个小组(果蝇小组：果蝇研究员·西娅·Haru·X2 / 算盘宝小组：算盘宝·茉雅·X1·X3)，以小组发表·个人发表·可视化对决·咨询的方式进行，博士担任裁判。每一轮都有代码做了什么 · 数据摘要 · 运行结果 · AI判断区 · 随堂测验。

## 审阅反映

- **教学法技能(先原理的教学法)审阅：** AI判断题13道、符号阅读方法(Σ·e·φ·σ·R² 等)、补充手算示例 — `src/pages/_teaching.py`
- **角色审计(persona-review)：** 修正代码示例错误、修正仪表板标签重叠、新增可运行的 Colab 笔记本·讲师指南、在手机(宽度700px以下)·省流模式下改为仅在点击按钮时加载3D大楼

## 与原始数据不同之处 (主要项目)

| 课次 | 原始数据 | 本系列 |
|---|---|---|
| 5·6·9·10 | 鱼·葡萄酒·鲈鱼实践数据 | 用 fintech-data 银行客户·保险·营销数据走同一过程 |
| 11 | yfinance PayPal 股价(每次运行结果不同) | 仓库内股价 2013~2019 + 新增“明天 = 今天”基准比较 |
| 7 | 保险理赔案例 “准确率 77% → 97%” | 同一数据中“全部无理赔”即为98.5%，因此用召回率·AUC说明 |
| 7 | 银行流失比例 99:1 | 实际为 84:16 (8,500 : 1,627) |
| 3·4·5 | 练习题答案标示与解说不一致的题目 | 在第8课期中检查中已更正 |
| 课次编号 | 讲义第8~13课 | 本系列第9~14课 (第8课插入期中检查) |

详细内容请见各页页脚的“与原始数据不同之处”。金融相关课次(11·13)和股价实验**仅用于教学，不构成投资建议。**

## 文件

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 重新构建

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 放入封面图画

将从 Genspark 获得的图画保存到仓库根目录的 `incoming/` 文件夹，命名为 `cover_00.png` ~ `cover_15.png`，然后：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出处

- 安尚善 (2024). 金融科技数据分析基础 第1~13课讲义 v1.0~1.1 (NCS 金融科技数据分析 2001010802_19v2).
- 实践数据: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

作者 · 安尚善 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo 公司 CEO

角色(博士 · 助手(Haru) · 果蝇研究员 · 算盘宝 · 西娅 · 茉雅 · X1~X3)的名称·设定·图画著作权归安尚善(个人)所有，未经许可不得使用。图画：角色包 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 角色包)。

---

<a id="ja"></a>

# フィンテックデータ分析基礎 — 研究室解説

![フィンテックデータ分析の基礎 目次の画面](assets/og_series.jpg)

> フィンテック企業のデータはどこから来て、どう磨かれ、何を当て、どう守られるのか？

講義原稿『フィンテックデータ分析の基礎』1〜13回目を、**非専門の読者向けの研究室解説ページ**として作り直したシリーズです。8回目（中間）と15回目（期末）に要約とクイズを挟み、**全15回**です。博士・助手（ハル）・ショウジョウバエ研究員・算盤ボットが進行し、対決ではインターンのシアとモアが審判を、まだ公開されていない仲間X1・X2・X3が観客席を担当します。

すべての実験・対決・ダッシュボードは、**[fintech-data](https://github.com/fintech-data)の実際の公開金融データ**を、このリポジトリの`data/`にコピーして計算しています。

- **すぐ見る：** https://adminmrobo.github.io/fintech_data_analysis/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語ですぐ開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 最初の画面 — ピンデータグループ 汝矣島本社タワー（3D）

架空のフィンテック企業**ピンデータグループ（FinData Group）**の汝矣島本社は**双子のタワー**です。西館に1〜7階（第1部）、東館の高層部に9〜14階（第2部）と15階の展望台があり、二つの棟を結ぶ**8階のスカイブリッジラウンジ**で中間点検を行います。一つの回が一つの部署、一つの部署が一つのフロアです。

| 階 | 部署 | ページ |
|---|---|---|
| 15F（東館） | 展望台・期末点検 | 15 期末のまとめとクイズ（9〜14回目） |
| 14F | 情報保護・データガバナンスセンター | 14 データセキュリティと品質管理 |
| 13F | ロボアドバイザー事業部 | 13 データ基盤のフィンテックサービス企画 |
| 12F | データ可視化スタジオ | 12 フィンテックデータの可視化 |
| 11F | マーケットデータラボ | 11 深層学習モデルと時系列データ分析 |
| 10F | 信用リスクモデリング室 | 10 回帰モデル(2) — ロジスティック・決定木・特徴量エンジニアリング |
| 9F | 保険価格算定チーム | 09 回帰モデル(1) |
| 8F（スカイブリッジ） | 中間点検ラウンジ | 08 中間のまとめとクイズ（1〜7回目） |
| 7F | モデル検証室 | 07 データ分析モデルの評価 |
| 6F | 顧客離脱分析チーム | 06 データ分析実習 — KNN・SVM・分割・標準化 |
| 5F | データ前処理センター | 05 分類モデル(1) — Colabと前処理 |
| 4F | 分析ツール支援室 | 04 データ分析の概念の理解 |
| 3F | データ企画室 | 03 データ分析の準備 — 収集計画 |
| 2F | データ収集チーム | 02 フィンテックデータの収集技術 |
| 1F | フィンテック戦略企画室 | 01 フィンテック産業の理解とフィンテックデータ |
| L | ロビー・案内デスク | 目次 |

表紙の16枚はすべて16ビットのドット絵です。3Dはthree.js（jsdelivr CDN）で描画します。読み込めない場合は、右側の案内板だけで移動できます。会社・支社の設定は説明用の架空の設定です。

## 構成と対決

| ページ | 実習データ | 対決 | 結果 |
|---|---|---|---|
| [01](01_fintech_industry.ja.html) | 銀行の顧客10,127人 | 行動1列 vs 人口統計16列（AUC） | ショウジョウバエ |
| [02](02_data_collection.ja.html) | 保険1,338人 · フィッシング1,353件 | 点検した600件 vs ラベル誤り947件（再現率） | ショウジョウバエ |
| [03](03_collection_plan.ja.html) | ローンデータ辞書78列 · 株価 | 月1回の収集 vs 毎日の収集（誤差） | アバボット |
| [04](04_analysis_concepts.ja.html) | 銀行の顧客 | テストの点数で選んだk=15 vs 学習の点数99.8%のk=1 | ショウジョウバエ |
| [05](05_preprocessing.ja.html) | 銀行の顧客 | Unknownのカテゴリを残す vs 行を削除 | 引き分け |
| [06](06_knn_svm.ja.html) | 銀行の顧客 | 標準化したSVM vs そのままのSVM（再現率） | ショウジョウバエ |
| [07](07_model_evaluation.ja.html) | 旅行者保険63,326件 | ロジスティック vs「全員請求なし」 | 条件付き |
| [08](08_midterm_review.ja.html) | — | 中間点検：教材35問 · 計算7問 | — |
| [09](09_regression.ja.html) | ショッピングモール1,000人 · 保険 | 線形 vs KNN回帰（外挿MAE） | ショウジョウバエ |
| [10](10_logistic_tree.ja.html) | 銀行の顧客 · 保険 · 倒産6,819社 | 基本特徴量3個 vs 作った特徴量6個（R²） | アバボット |
| [11](11_deep_learning_timeseries.ja.html) | 株価 2013〜2019 | 「明日 = 今日」 vs AR(10)（MAE） | ショウジョウバエ |
| [12](12_visualization.ja.html) | 保険 · 株価 · 国際指標 | 中央値 vs 平均（MAE / RMSE） | 条件付き |
| [13](13_robo_advisor.ja.html) | 株価 2013〜2019 | 買って保有 vs 移動平均のクロス（Amazon / ビットコイン） | 条件付き |
| [14](14_security_quality.ja.html) | 保険 · 元データ全体 | まとめが少ない非識別化 vs 大きくまとめた非識別化（危険人数） | アバボット |
| [15](15_final_review.ja.html) | — | 期末点検：教材30問 · 計算6問 | — |

対決の結果は ショウジョウバエ6 · 算盤ボット3 · 条件付き3 · 引き分け1 で、「疑うだけなら勝つ」という誤解が生まれないよう分けました。

## 各回ページの構成

3D本社タワー → 表紙 → ヒーロー → **初めての方へ — このページを3行で** → 研究室のメンバー → なぜこのテーマか → 段階 ①②③ → **一目で見るダッシュボード** → 対決 → まとめ → アウトロ → 知識索引 → オントロジー・書誌パッケージ → フッター。

段階ごとに：この段階で持ち帰る一つのこと · なぜこの方法を使うのか · **数式が苦手な助手が代わりに質問します**（学校の数学の単元 → 式の部品の表 → 数字で一度やってみる） · 日常でいえば | データ分析では · 段階の会話 · 実験 · 解き方と限界 · 業務で使うとき · 折りたたんだPythonコード · 確認クイズ（段階③には**AIの判断**問題1問）。

画面はすべて白背景で、各ページは外部ファイルなしで開きます（フォントと3Dだけ CDN）。

## 実習ノートブックと講師用ガイド

- **回ごとのColabノートブック** `notebooks/` — 13個（01〜07、09〜14）。ページの実験・対決の数字を同じデータ・同じシード（42）で計算し直せ、実行結果まで保存されています。各ページの3行要約ボックスとコードボックスに「Colabで開く」リンクがあります。
  例：[01 ノートブックをColabで開く](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **講師用の進行ガイド** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100分基準の進行順、回ごとの3行要約・段階ごとの要点・対決の設定・板書の文・元データと違う箇所。

## 実際にやってみるデータ分析編（独立コンテンツ）

講義の回とは別に、fintech-data の実習コードを**自分で動かし、結果を読む**シリーズです。

| 編 | ページ | コード・データ | 画像の指示文 |
|---|---|---|---|
| #01 · 公開金融データのコード6個を読み込む | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ja.html) | [`hands_on/01/`](hands_on/01/) — Revolution〜Revolution6をコードA〜Fの名前でコピー、原本・実行版ノートブック・データ | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01は、研究室のメンバーが二つのチーム（ショウジョウバエチーム：ショウジョウバエ研究員・シア・ハル・X2 ／ 算盤ボットチーム：算盤ボット・モア・X1・X3）に分かれ、グループ発表・個人発表・可視化対決・相談で進め、博士が審判を務めます。ラウンドごとに、コードがすること・データの要約・実行結果・AI判断コーナー・確認クイズがあります。

## レビュー反映

- **教育法スキル（原理先行の教育法）レビュー：** AI判断問題13問、記号の読み方（Σ・e・φ・σ・R²など）、手計算の例の補強 — `src/pages/_teaching.py`
- **ペルソナ監査（persona-review）：** コード例の誤りを修正、ダッシュボードのラベルの重なりを修正、実行可能なColabノートブック・講師用ガイドを追加、スマートフォン（幅700px以下）・データ節約モードでは3Dタワーをボタンを押したときだけ読み込むよう変更

## 元データと違えて書いた箇所（主な項目）

| 回 | 元データ | このシリーズ |
|---|---|---|
| 5·6·9·10 | 魚・ワイン・スズキの実習データ | fintech-dataの銀行顧客・保険・マーケティングデータで同じ過程 |
| 11 | yfinanceのPayPal株価（実行時点ごとに変わる） | リポジトリ内の株価 2013〜2019 + 「明日 = 今日」を基準比較に追加 |
| 7 | 保険請求の事例「正解率 77% → 97%」 | 同じデータで「全員請求なし」が98.5%のため、再現率・AUCで説明 |
| 7 | 銀行の離脱比率 99:1 | 実際は 84:16（8,500 : 1,627） |
| 3·4·5 | 問題演習の正解表示が解説と異なる問題 | 8回目の中間点検で修正 |
| 回番号 | 原稿 8〜13回目 | このシリーズ 9〜14回目（8回目に中間点検） |

詳細は各ページのフッターの「元データと違えて書いた箇所」にあります。金融の回（11・13）と株価の実験は**教育用であり、投資助言ではありません。**

## ファイル

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 再ビルドする

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 表紙の絵を入れる

Gensparkで受け取った絵をリポジトリのルートにある`incoming/`フォルダに`cover_00.png`〜`cover_15.png`の名前で入れて：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出典

- 安相善（2024）．フィンテックデータ分析の基礎 1〜13回目の講義原稿 v1.0〜1.1（NCSフィンテックデータ分析 2001010802_19v2）．
- 実習データ：fintech-data、Revolution〜Revolution6、https://github.com/fintech-data

---

文・安相善（[www.ahnboat.xyz](https://www.ahnboat.xyz)）・(株)M-Robo 代表

キャラクター（博士・助手（ハル）・ショウジョウバエ研究員・算盤ボット・シア・モア・X1〜X3）の名前・設定・絵の著作権は安相善（個人）にあり、許可なく使用できません。絵：キャラクターパック（fruitfly-lab-expressions @ 86d04ac、ahnboat_lab_explainer キャラクターパック）。

---

<a id="uz"></a>

# Fintech maʼlumot tahlili asoslari — tadqiqot laboratoriyasi sharhi

![Fintech ma'lumot tahlili asoslari mundarija ekrani](assets/og_series.jpg)

> Fintech kompaniyasining ma'lumoti qayerdan keladi, qanday tozalanadi, nimani bashorat qiladi va qanday himoyalanadi?

Bu seriya "Fintech ma'lumot tahlili asoslari" 1–13-dars matni asosida **noekspertlar uchun tadqiqot laboratoriyasi sharhi sahifalari** sifatida qayta yaratilgan. 8-dars (oraliq) va 15-dars (yakuniy) da xulosa va test qo'shilgan, shuning uchun jami **15 dars**. Doktor · yordamchi (Haru) · meva pashshasi tadqiqotchisi · AbaBot olib boradi; bellashuvda stajyor Sia va Moa hakam, hali ochilmagan oila a'zolari X1, X2, X3 tomoshabin o'rnida.

Barcha tajriba, bellashuv va boshqaruv paneli **[fintech-data](https://github.com/fintech-data) dagi haqiqiy ochiq moliyaviy ma'lumot** bilan hisoblangan va bu repozitoriyning `data/` papkasiga nusxalangan.

- **Bu yerdan koʻring:** https://adminmrobo.github.io/fintech_data_analysis/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi nusxada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bu yerdan koʻring |
|---|---|---|
| 한국어 | `index.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Birinchi ekran — FinData Group Yeouido bosh ofis minorasi (3D)

Xayoliy fintech kompaniyasi **FinData Group (FinData Group)** Yeouido bosh ofisi **egizak minoralar**dan iborat. Gʻarbiy minorada 1–7-qavatlar (1-qism), sharqiy minoraning yuqori qismida 9–14-qavatlar (2-qism) va 15-qavatdagi kuzatuv maydoni bor; ikki binoni bogʻlovchi **8-qavatdagi osma koridor lounge**da oraliq nazorat oʻtkaziladi. Bir dars — bitta boʻlim, bitta boʻlim — bitta qavat.

| Qavat | Boʻlim | Sahifa |
|---|---|---|
| 15-qavat (sharqiy minora) | Kuzatuv maydoni · yakuniy takrorlash | 15 Yakuniy xulosa va test (9–14-darslar) |
| 14F | Axborot xavfsizligi va ma’lumot boshqaruvi markazi | 14 Ma'lumot xavfsizligi va sifatini boshqarish |
| 13F | Robo-maslahatchi bo‘limi | 13 Ma'lumotga asoslangan fintech xizmatini rejalashtirish |
| 12F | Ma'lumot vizualizatsiyasi studiyasi | 12 Fintech ma'lumotlarini vizualizatsiya qilish |
| 11F | Bozor ma’lumotlari laboratoriyasi | 11 Chuqur oʻqitish modellari va vaqt qatorlari tahlili |
| 10F | Kredit riskini modellashtirish xonasi | 10 Regressiya modellari (2) — logistik, qaror daraxti, xususiyat muhandisligi |
| 9F | Sugʻurta narxlash jamoasi | 09 Regressiya modellari (1) |
| 8-qavat (osma koridor) | Oraliq nazorat lounge'i | 08 Oraliq xulosa va test (1–7-darslar) |
| 7F | Model tekshiruv xonasi | 07 Ma'lumot tahlili modellarini baholash |
| 6F | Mijoz ketishini tahlil qilish jamoasi | 06 Ma'lumot tahlili amaliyoti — KNN·SVM·bo'lish·standartlashtirish |
| 5F | Ma'lumotni oldindan ishlash markazi | 05 Tasniflash modellari (1) — Colab va qayta ishlash |
| 4F | Tahlil vositalari xizmati | 04 Ma'lumot tahlili tushunchalarini tushunish |
| 3F | Ma'lumotlar rejalashtirish xonasi | 03 Ma'lumot tahlilига tayyorgarlik — yigʻish rejasi |
| 2F | Ma'lumot yigʻish jamoasi | 02 Fintech ma'lumotlarini yigʻish texnologiyasi |
| 1F | Fintech strategik rejalashtirish xonasi | 01 Fintech sanoatini tushunish va fintech ma'lumoti |
| L | Lobbi · axborot stoli | Mundarija |

Muqovaning 16 ta rasmi barchasi 16 bitli piksel sanʼatida. 3D tasvirni three.js (jsdelivr CDN) chizadi. Yuklanmasa, oʻng tomondagi yoʻriqnoma bilan ham yurish mumkin. Kompaniya va filial sozlamalari tushuntirish uchun oʻylab topilgan.

## Tuzilma va bellashuv

| Sahifa | Amaliy ma'lumot | Bellashuv | Natija |
|---|---|---|---|
| [01](01_fintech_industry.uz.html) | Bank mijozlari 10 127 kishi | Xatti-harakat 1 ustun va demografiya 16 ustun (AUC) | Pashsha |
| [02](02_data_collection.uz.html) | Sug'urta 1 338 kishi · fishing 1 353 ta | Tekshirilgan 600 ta va yorliq xatosi 947 ta (qamrov) | Pashsha |
| [03](03_collection_plan.uz.html) | Kredit ma'lumoti lugʻati 78 ustun · aksiya narxi | Oyiga 1 marta yigʻish va har kuni yigʻish (xato) | AbaBot |
| [04](04_analysis_concepts.uz.html) | Bank mijozi | Test ballari bo'yicha tanlangan k=15 va o'quv ballari 99.8% bo'lgan k=1 | Pashsha |
| [05](05_preprocessing.uz.html) | Bank mijozi | Unknown toifasini saqlash va qatorlarni o'chirish | Durrang |
| [06](06_knn_svm.uz.html) | Bank mijozi | Standartlashtirilgan SVM va standartlashtirilmagan SVM (qamrov) | Pashsha |
| [07](07_model_evaluation.uz.html) | Sayohat sug'urtasi 63 326 ta | Logistik va "hech kim da'vo qilmaydi" taqqoslash | Shartli |
| [08](08_midterm_review.uz.html) | — | Oraliq nazorat: darslik 35 savol · hisob 7 masala | — |
| [09](09_regression.uz.html) | Onlayn do'kon 1 000 kishi · sug'urta | Chiziqli va KNN regressiya (ekstrapolyatsiya MAE) | Pashsha |
| [10](10_logistic_tree.uz.html) | Bank mijozlari · sug'urta · bankrotlik 6 819 ta kompaniya | Asosiy 3 xususiyat va yaratilgan 6 xususiyat (R²) | AbaBot |
| [11](11_deep_learning_timeseries.uz.html) | Aksiya narxi 2013–2019 | "Ertaga = bugun" va AR(10) (MAE) | Pashsha |
| [12](12_visualization.uz.html) | Sugʻurta · aksiya narxi · xalqaro koʻrsatkichlar | Mediana va oʻrtacha (MAE / RMSE) | Shartli |
| [13](13_robo_advisor.uz.html) | Aksiya narxi 2013–2019 | Ushlab turish va harakatlanuvchi oʻrtacha kesishmasi (Amazon / Bitcoin) | Shartli |
| [14](14_security_quality.uz.html) | Sugʻurta · barcha asl ma'lumotlar | Kam guruhlangan va koʻp guruhlangan shaxssizlantirish (xavfli shaxslar soni) | AbaBot |
| [15](15_final_review.uz.html) | — | Yakuniy nazorat: darslik 30 savol · hisob 6 masala | — |

Bellashuv natijasi: meva pashshasi 6 · AbaBot 3 · shartli 3 · durang 1 — "faqat shubhalansangiz yutasiz" degan tushuncha paydo bo'lmasligi uchun ajratilgan.

## Har bir dars sahifasining tuzilmasi

3D bosh ofis minorasi → muqova → kirish → **Yangi kelganlarga — bu sahifani 3 qatorda** → laboratoriya a'zolari → nega bu mavzu → bosqichlar ①②③ → **bir qarashda boshqaruv paneli** → bellashuv → xulosa → xayrlashuv → bilimlar indeksi → ontologiya·bibliografiya toʻplami → pastki qism.

Har bir bosqichda: bu bosqichdan bitta narsa · nega bu usul · **matematik formulalardan qiynaladigan yordamchi nima deb soʻraydi** (maktab matematikasi → formula boʻlaklari jadvali → raqamlar bilan bir marta hisoblash) · kundalik hayotda | ma'lumot tahlilida · bosqich suhbati · tajriba · yechim va cheklovlar · ishda qoʻllash · yopiq Python kodi · tekshiruv testi (③ bosqichida **AI hukmi** savoli bor).

Barcha ekranlar oq fonda, har bir sahifa tashqi fayllarsiz ochiladi (faqat shrift va 3D CDN orqali).

## Amaliy noutbuklar va oʻqituvchi qoʻllanmasi

- **Darsma-dars Colab daftarlari** `notebooks/` — 13 ta (01–07, 09–14). Sahifadagi tajriba va bellashuv raqamlari bir xil ma'lumot va bir xil seed (42) bilan qayta hisoblanadi, ijro natijalari ham saqlangan. Har bir sahifadagi 3 qatorli xulosa va kod qutisida "Colab'da ochish" havolasi bor.
  Masalan: [01 noutbuk Colabda ochish](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Oʻqituvchi uchun dars rejasi** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100 daqiqalik tartib, har bir dars uchun 3 qatorli xulosa, bosqich asosiy jumlalari, bellashuv sozlamasi, taxtaga yoziladigan jumlalar, asl ma'lumotdan farq qilgan joylar.

## Haqiqiy ma'lumot tahlili amaliyoti (mustaqil kontent)

Dars boʻlimlaridan alohida, fintech-data amaliy kodlarini **oʻzingiz ishga tushirib, natijasini oʻqish** seriyasi.

| Qism | Sahifa | Kod · ma'lumot | Rasm koʻrsatmasi |
|---|---|---|---|
| #01 · Ochiq moliyaviy ma'lumot kodlarini yuklash (6 ta) | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.uz.html) | [`hands_on/01/`](hands_on/01/) — Revolution–Revolution6 ni A–F kod nomlari bilan nusxalash, asl nusxa, ishga tushirilgan noutbuk va ma'lumot | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 laboratoriya a'zolari ikki jamoaga boʻlinib (Pashsha jamoasi: Meva pashshasi tadqiqotchisi · Sia · Haru · X2 / AbaBot jamoasi: AbaBot · Moa · X1 · X3) guruh taqdimoti, yakka taqdimot, vizualizatsiya bellashuvi va maslahat bilan oʻtadi, Doktor hakamlik qiladi. Har bir raundda kod nima qilishi · ma'lumot xulosasi · ishga tushirish natijasi · AI hukmi burchagi · tekshiruv testi bor.

## Sharhlar natijasi

- **Oʻqitish usuli (avval tamoyil) sharhi:** AI hukmi savollari 13 ta, belgilarni oʻqish (Σ·e·φ·σ·R² va boshqalar), qoʻl hisobi misollari kuchaytirildi — `src/pages/_teaching.py`
- **Persona auditi (persona-review):** kod misollaridagi xatolar tuzatildi, boshqaruv panelidagi yorliqlar ustma-ust tushishi tuzatildi, ishlaydigan Colab noutbuk va oʻqituvchi qoʻllanmasi qoʻshildi, mobil (kengligi 700px va pastda) va ma'lumot tejash rejimida 3D minora faqat tugma bosilganda yuklanadi

## Asl ma'lumotdan farq qilgan joylar (asosiy bandlar)

| Dars | Asl ma'lumot | Bu seriya |
|---|---|---|
| 5·6·9·10 | Baliq·sharob·bass amaliy ma'lumoti | fintech-data bank mijozlari·sugʻurta·marketing ma'lumoti bilan xuddi shu jarayon |
| 11 | yfinance PayPal aksiya narxi (har ishga tushirishda oʻzgaradi) | Repodagi 2013–2019 yillar aksiyasi + "ertaga = bugun" asosidagi taqqoslash qo'shildi |
| 7 | Sug'urta da'vosi misoli "aniqlik 77% → 97%" | Bir xil ma'lumotda "hech kim da'vo qilmaydi" 98.5% bo'lgani uchun eslatma va AUC bilan tushuntirildi |
| 7 | Bank ketish nisbati 99:1 | Haqiqiy 84:16 (8 500 : 1 627) |
| 3·4·5 | Test savoli javob belgisi izohdan farq qiladigan savol | 8-darsdagi oraliq nazoratda tuzatildi |
| Dars raqami | Matn 8–13-darslar | Bu seriya 9–14-darslar (8-darsga oraliq nazorat) |

Batafsil ma'lumot har bir sahifa pastidagi "asl ma'lumotdan farqli joylar"da. Moliyaviy darslar (11 va 13) va aksiya tajribalari **o'quv maqsadida, investitsiya bo'yicha maslahat emas.**

## Fayllar

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Qayta yigʻish

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Muqova rasmini qoʻshish

Genspark'dan olingan rasmlarni repozitoriy ildizidagi `incoming/` papkasiga `cover_00.png` ~ `cover_15.png` nomlari bilan joylang va:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Manba

- Ahn Sangsun (2024). Fintech ma'lumot tahlili asoslari, 1–13-dars matni v1.0–1.1 (NCS Fintech ma'lumot tahlili 2001010802_19v2).
- Amaliy ma'lumot: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Matn · Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo kompaniyasi rahbari

Qahramonlar (Doktor · yordamchi (Haru) · Meva pashshasi tadqiqotchisi · AbaBot · Sia · Moa · X1–X3) nomlari, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga (shaxsan) tegishli, ruxsatsiz ishlatib boʻlmaydi. Rasmlar: qahramon paketi (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer qahramon paketi).

---

<a id="ru"></a>

# Основы анализа финтех-данных — комментарии лаборатории

![Оглавление серии Основы анализа финтех-данных](assets/og_series.jpg)

> Откуда берутся данные финтех-компании, как их очищают, что они предсказывают и как их защищают?

Эта серия переписывает конспект «Основы анализа финтех-данных», раунды 1–13, в **лабораторный разбор для читателей без технического образования**. Вставлены итоговые резюме и тесты на раунде 8 (промежуточный) и раунде 15 (итоговый) — **всего 15 раундов**. Ведут Доктор, ассистент (Хару), Исследователь-дрозофила и АбаБот; в поединках стажёры Сия и Моа судят, а ещё не раскрытые сотрудники X1, X2 и X3 сидят в зале.

Все эксперименты, поединки и панели посчитаны на **реальных открытых финансовых данных [fintech-data](https://github.com/fintech-data)**, скопированных в папку `data/` этого репозитория.

- **Открыть сразу:** https://adminmrobo.github.io/fintech_data_analysis/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Как выбрать: в меню вверху страницы — поле выбора языка 🌐, или нижний правый баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте в конец адреса, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Первый экран — головной офис группы FinData в Ёидо (3D)

Головной офис вымышленной финтех-компании **FinData Group** в Ёидо — **башни-близнецы**. В западном корпусе этажи 1–7 (часть 1), в восточном корпусе высокие этажи 9–14 (часть 2) и смотровая площадка на 15 этаже, а на 8 этаже, в **скайбридж-лаундже**, соединяющем корпуса, проходит промежуточная проверка. Один раунд — один отдел, один отдел — один этаж.

| Этаж | Отдел | Стр. |
|---|---|---|
| 15F (восточный корпус) | Смотровая площадка · итоговая проверка | 15 Итоговое резюме и тест (раунды 9–14) |
| 14F | Центр информационной безопасности и управления данными | 14 Безопасность и управление качеством данных |
| 13F | Подразделение робо-советников | 13 Проектирование финтех-сервисов на основе данных |
| 12F | Студия визуализации данных | 12 Визуализация финтех-данных |
| 11F | Лаборатория рыночных данных | 11 Модели глубокого обучения и анализ временных рядов |
| 10F | Лаборатория моделирования кредитного риска | 10 Модели регрессии (2) — логистическая, деревья решений, инжиниринг признаков |
| 9F | Отдел ценообразования страхования | 09 Модели регрессии (1) |
| 8F (скайбридж) | Зал промежуточной проверки | 08 Промежуточное резюме и тест (раунды 1–7) |
| 7F | Зал проверки моделей | 07 Оценка моделей анализа данных |
| 6F | Отдел анализа оттока клиентов | 06 Практика анализа данных — KNN, SVM, разбиение, стандартизация |
| 5F | Центр предобработки данных | 05 Модели классификации (1) — Colab и предобработка |
| 4F | Отдел поддержки аналитических инструментов | 04 Понятия анализа данных |
| 3F | Отдел планирования данных | 03 Подготовка к анализу — план сбора |
| 2F | Команда сбора данных | 02 Технологии сбора финтех-данных |
| 1F | Отдел стратегического планирования финтеха | 01 Понимание финтех-индустрии и финтех-данных |
| L | Холл · стойка информации | Оглавление |

Все 16 обложек — пиксель-арт 16-бит. 3D рисуется через three.js (CDN jsdelivr). Если его не удалось загрузить, переходить можно и по указателю справа. Настройки компании и филиалов — вымышленные, для пояснения.

## Состав и поединки

| Стр. | Учебные данные | Поединки | Результаты |
|---|---|---|---|
| [01](01_fintech_industry.ru.html) | 10 127 клиентов банка | Поведение 1 столбец против демографии 16 столбцов (AUC) | Дрозофила |
| [02](02_data_collection.ru.html) | Страхование 1 338 человек · фишинг 1 353 записи | Проверено 600 записей против 947 ошибок меток (полнота) | Дрозофила |
| [03](03_collection_plan.ru.html) | 78 столбцов данных о кредитах · цены акций | Сбор раз в месяц против ежедневного (погрешность) | АбаБот |
| [04](04_analysis_concepts.ru.html) | Клиенты банка | k=15 по баллу на контроле против 99,8% на обучении при k=1 | Дрозофила |
| [05](05_preprocessing.ru.html) | Клиенты банка | Сохранить категорию Unknown против удаления строк | Ничья |
| [06](06_knn_svm.ru.html) | Клиенты банка | SVM со стандартизацией против без неё (полнота) | Дрозофила |
| [07](07_model_evaluation.ru.html) | 63 326 случаев страхования путешествий | Логистическая регрессия против «никто не обращается» | Условно |
| [08](08_midterm_review.ru.html) | — | Промежуточная проверка: 35 вопросов из учебника · 7 расчётных задач | — |
| [09](09_regression.ru.html) | 1 000 клиентов магазина · страхование | Линейная против KNN-регрессии (экстраполяция MAE) | Дрозофила |
| [10](10_logistic_tree.ru.html) | Клиенты банка · страхование · дефолт 6 819 компаний | 3 базовых признака против 6 созданных (R²) | АбаБот |
| [11](11_deep_learning_timeseries.ru.html) | Цены акций 2013–2019 | «Завтра = сегодня» против AR(10) (MAE) | Дрозофила |
| [12](12_visualization.ru.html) | Страхование · цены акций · международные показатели | Медиана против среднего (MAE / RMSE) | Условно |
| [13](13_robo_advisor.ru.html) | Цены акций 2013–2019 | Купить и держать против пересечения скользящих средних (Amazon / биткоин) | Условно |
| [14](14_security_quality.ru.html) | Страхование · полный исходный набор | Слабое обезличивание против сильного (количество людей под риском) | АбаБот |
| [15](15_final_review.ru.html) | — | Итоговая проверка: 30 вопросов из учебника · 6 расчётных задач | — |

Итоги поединков: дрозофила 6 · АбаБот 3 · условно 3 · ничья 1. Чтобы не возникало вывода «достаточно сомневаться, чтобы выиграть», результаты разделены по критериям.

## Структура страниц раундов

3D-головной офис → обложка → герой → **Для тех, кто пришёл впервые — эта страница в 3 строках** → команда лаборатории → почему эта тема → этапы ①②③ → **Панель одним взглядом** → поединок → итоги → заключение → индекс знаний → пакет онтологии и библиографии → нижний колонтитул.

На каждом этапе: главная мысль этапа · почему выбран этот метод · **ассистент, который не любит математические формулы, задаёт вопросы за вас** (школьный раздел математики → таблица частей формулы → разобрать на числах) · в быту это · в анализе данных · беседа этапа · эксперимент · разбор и ограничения · как применить на работе · свёрнутый код на Python · вопросы для проверки (на этапе ③ — один вопрос **Суждение ИИ**).

Все экраны на белом фоне, каждая страница открывается без внешних файлов (CDN только для шрифтов и 3D).

## Практические ноутбуки и руководство для преподавателя

- **Ноутбуки Colab по раундам** `notebooks/` — 13 шт. (01–07, 09–14). Они пересчитывают цифры экспериментов и поединков на страницах на тех же данных и с тем же seed (42), сохранённые результаты выполнения тоже есть. В поле «3 строки» и в блоках кода на каждой странице есть ссылка «Открыть в Colab».
  Пример: [Открыть ноутбук 01 в Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Руководство для ведущего** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — порядок проведения на 100 минут, 3 строки и ключевые этапы по раундам, настройки поединков, фразы для доски, что записано иначе, чем в исходных данных.

## Практика анализа данных своими руками (отдельный материал)

Отдельная серия, не связанная с раундами курса: вы **сами запускаете** код практики fintech-data и **читаете результат**.

| Часть | Страница | Код · данные | Описание изображения |
|---|---|---|---|
| #01 · Загрузка 6 открытых финансовых наборов данных | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ru.html) | [`hands_on/01/`](hands_on/01/) — скопировать Revolution–Revolution6 под именами код A–F, оригиналы, исполняемый ноутбук, данные | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 проходит так: сотрудники лаборатории делятся на две команды (команда дрозофилы: Исследователь-дрозофила · Сия · Хару · X2 / команда АбаБота: АбаБот · Моа · X1 · X3), проводят групповые и индивидуальные выступления, визуальный поединок и консультации, а Доктор судит. В каждом раунде есть: что делает код · сводка данных · результат выполнения · угол суждения ИИ · вопросы для проверки.

## Учтённые замечания

- **Проверка по методике обучения (сначала принцип):** 13 вопросов «Суждение ИИ», разбор чтения обозначений (Σ, e, φ, σ, R² и т. д.), добавлены расчёты вручную — `src/pages/_teaching.py`
- **Аудит персонажей (persona-review):** исправлены ошибки в примерах кода, исправлено наложение подписей на панелях, добавлены работающие ноутбуки Colab и руководство для преподавателя; на телефоне (ширина ≤ 700px) и в режиме экономии трафика 3D-башня загружается только по нажатию кнопки

## Где записано иначе, чем в исходных данных (основное)

| Раунд | Исходные данные | Эта серия |
|---|---|---|
| 5·6·9·10 | Учебные данные с рыбой, вином и окунем | Тот же ход работы на данных fintech-data: банк, страхование, маркетинг |
| 11 | Цены PayPal через yfinance (меняются при каждом запуске) | Цены 2013–2019 из репозитория + добавлено сравнение с «завтра = сегодня» |
| 7 | Пример страховых выплат «точность 77% → 97%» | На тех же данных «никто не обращается» даёт 98,5%, поэтому объяснено через полноту и AUC |
| 7 | Доля ухода клиентов банка 99:1 | Фактически 84:16 (8 500 : 1 627) |
| 3·4·5 | Вопрос, где отмеченный правильный ответ в тесте не совпадает с разбором | Исправлено на промежуточной проверке раунда 8 |
| Номер раунда | Раунды 8–13 конспекта | Раунды 9–14 этой серии (промежуточная проверка на раунде 8) |

Подробности — в блоке «Где записано иначе, чем в исходных данных» внизу каждой страницы. Финансовые раунды (11 и 13) и эксперименты с ценами акций **носят учебный характер и не являются инвестиционной консультацией.**

## Файлы

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Пересобрать

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Добавить изображения обложек

Поместите изображения, полученные от Genspark, в папку `incoming/` в корне репозитория под именами `cover_00.png` … `cover_15.png`, затем:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Источник

- Ан Сансон (2024). Основы анализа финтех-данных, конспекты лекций раундов 1–13, v1.0–1.1 (NCS финтех-анализ данных 2001010802_19v2).
- Учебные данные: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Текст · Ан Сансон ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · генеральный директор M-Robo

Имена, образы и рисунки персонажей (Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · Сия · Моа · X1–X3) принадлежат Ан Сансону (лицу) и не могут использоваться без разрешения. Изображения: набор персонажей (fruitfly-lab-expressions @ 86d04ac, набор персонажей ahnboat_lab_explainer).

---

<a id="vi"></a>

# Cơ sở phân tích dữ liệu fintech — Giải thích phòng nghiên cứu

![Màn hình mục lục Cơ sở phân tích dữ liệu fintech](assets/og_series.jpg)

> Dữ liệu của công ty fintech đến từ đâu, được làm sạch thế nào, dự đoán điều gì và được bảo vệ ra sao?

Chuỗi này dựng lại bản thảo bài giảng 「Cơ sở phân tích dữ liệu fintech」 bài 1~13 thành **trang giải thích phòng nghiên cứu cho người không chuyên**. Có kiểm tra giữa kỳ (bài 8) và tổng kết cuối kỳ (bài 15) xen kẽ, nên **tổng cộng 15 bài**. Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt; trong các đối đầu, thực tập sinh Sia và Moa làm trọng tài, còn các thành viên X1·X2·X3 chưa công bố ngồi ghế khán giả.

Mọi thí nghiệm, đối đầu và bảng điều khiển đều được tính từ **dữ liệu tài chính công khai thật của [fintech-data](https://github.com/fintech-data)**, đã sao chép vào thư mục `data/` của kho này.

- **Xem ngay:** https://adminmrobo.github.io/fintech_data_analysis/index.vi.html

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Màn hình đầu — tòa tháp trụ sở Yeouido của FinData Group (3D)

Trụ sở Yeouido của công ty fintech giả định **FinData Group** là **tòa tháp đôi**. Tòa Tây có tầng 1~7 (Phần 1), cánh Đông có tầng 9~14 (Phần 2) và đài quan sát tầng 15, còn **sảnh cầu nối tầng 8** nối hai cánh là nơi kiểm tra giữa kỳ. Mỗi bài tương ứng một phòng ban, mỗi phòng ban một tầng.

| Tầng | Phòng ban | Trang |
|---|---|---|
| 15F (cánh Đông) | Đài quan sát · kiểm tra cuối kỳ | 15 Tổng kết cuối kỳ và câu đố (bài 9~14) |
| 14F | Trung tâm bảo mật thông tin·quản trị dữ liệu | 14 Bảo mật và quản lý chất lượng dữ liệu |
| 13F | Bộ phận robo-advisor | 13 Lập kế hoạch dịch vụ fintech dựa trên dữ liệu |
| 12F | Studio trực quan hóa dữ liệu | 12 Trực quan hóa dữ liệu fintech |
| 11F | Phòng dữ liệu thị trường | 11 Mô hình học sâu và phân tích dữ liệu chuỗi thời gian |
| 10F | Phòng mô hình hóa rủi ro tín dụng | 10 Mô hình hồi quy (2) — logistic·cây quyết định·kỹ thuật đặc trưng |
| 9F | Đội định giá bảo hiểm | 09 Mô hình hồi quy (1) |
| 8F (sảnh cầu nối) | Sảnh kiểm tra giữa kỳ | 08 Tổng kết giữa kỳ và câu đố (bài 1~7) |
| 7F | Phòng kiểm định mô hình | 07 Đánh giá mô hình phân tích dữ liệu |
| 6F | Nhóm phân tích rời bỏ khách hàng | 06 Thực hành phân tích dữ liệu — KNN·SVM·chia tập·chuẩn hóa |
| 5F | Trung tâm tiền xử lý dữ liệu | 05 Mô hình phân loại (1) — Colab và tiền xử lý |
| 4F | Phòng hỗ trợ công cụ phân tích | 04 Hiểu khái niệm phân tích dữ liệu |
| 3F | Phòng kế hoạch dữ liệu | 03 Chuẩn bị phân tích dữ liệu — kế hoạch thu thập |
| 2F | Nhóm thu thập dữ liệu | 02 Kỹ thuật thu thập dữ liệu fintech |
| 1F | Phòng Chiến lược Fintech | 01 Hiểu ngành fintech và dữ liệu fintech |
| L | Sảnh · bàn hướng dẫn | Mục lục |

16 ảnh bìa đều là pixel art 16-bit. Phần 3D được vẽ bằng three.js (CDN jsdelivr). Nếu không tải được, vẫn có thể di chuyển bằng bảng chỉ dẫn bên phải. Thiết lập công ty·chi nhánh chỉ là thiết lập minh họa giả định.

## Cấu trúc và đối đầu

| Trang | Dữ liệu thực hành | Đối đầu | Kết quả |
|---|---|---|---|
| [01](01_fintech_industry.vi.html) | Ngân hàng 10.127 khách | Hành vi 1 cột vs nhân khẩu 16 cột (AUC) | Ruồi giấm |
| [02](02_data_collection.vi.html) | Bảo hiểm 1.338 người · phishing 1.353 website | 600 hồ sơ kiểm tra vs 947 lỗi nhãn (độ nhạy) | Ruồi giấm |
| [03](03_collection_plan.vi.html) | Từ điển khoản vay 78 cột · giá cổ phiếu | Thu thập hằng tháng vs hằng ngày (sai số) | AbaBot |
| [04](04_analysis_concepts.vi.html) | Khách ngân hàng | k=15 chọn theo điểm kiểm tra vs k=1 điểm học 99,8% | Ruồi giấm |
| [05](05_preprocessing.vi.html) | Khách ngân hàng | Giữ danh mục Unknown vs xóa hàng | Hòa |
| [06](06_knn_svm.vi.html) | Khách ngân hàng | SVM có chuẩn hóa vs SVM thô (độ nhạy) | Ruồi giấm |
| [07](07_model_evaluation.vi.html) | Bảo hiểm du lịch 63.326 hồ sơ | Logistic vs "tất cả đều không yêu cầu" | Có điều kiện |
| [08](08_midterm_review.vi.html) | — | Kiểm tra giữa kỳ: 35 câu giáo án · 7 bài toán | — |
| [09](09_regression.vi.html) | Trung tâm thương mại 1.000 người · bảo hiểm | Hồi quy tuyến tính vs KNN (MAE ngoại suy) | Ruồi giấm |
| [10](10_logistic_tree.vi.html) | Khách ngân hàng · bảo hiểm · 6.819 công ty vỡ nợ | 3 đặc trưng gốc vs 6 đặc trưng tạo ra (R²) | AbaBot |
| [11](11_deep_learning_timeseries.vi.html) | Giá cổ phiếu 2013~2019 | "Ngày mai = hôm nay" vs AR(10) (MAE) | Ruồi giấm |
| [12](12_visualization.vi.html) | Bảo hiểm · giá cổ phiếu · chỉ số quốc tế | Trung vị vs trung bình (MAE / RMSE) | Có điều kiện |
| [13](13_robo_advisor.vi.html) | Giá cổ phiếu 2013~2019 | Giữ mua vs giao cắt trung bình động (Amazon / Bitcoin) | Có điều kiện |
| [14](14_security_quality.vi.html) | Bảo hiểm · toàn bộ dữ liệu gốc | Khử định danh ít gộp vs gộp mạnh (số người rủi ro) | AbaBot |
| [15](15_final_review.vi.html) | — | Kiểm tra cuối kỳ: 30 câu giáo án · 6 bài toán | — |

Kết quả đối đầu là Ruồi giấm 6 · AbaBot 3 · có điều kiện 3 · hòa 1, được tách ra để không tạo hiểu lầm rằng "chỉ cần nghi ngờ là thắng".

## Cấu trúc trang của từng bài

Tòa tháp 3D → bìa → phần mở đầu → **Dành cho người mới — trang này trong 3 dòng** → thành viên phòng nghiên cứu → vì sao chọn chủ đề này → các bước ①②③ → **Bảng điều khiển một lượt** → đối đầu → tổng kết → lời kết → chỉ mục tri thức → gói bản thể học·thư mục → chân trang.

Mỗi bước gồm: một điều cần mang theo · vì sao dùng phương pháp này · **Trợ lý không giỏi toán sẽ hỏi thay bạn về công thức** (đơn vị toán ở trường → bảng các mảnh công thức → thử một lần bằng số) · Quy đổi sang đời thường | Trong phân tích dữ liệu · hội thoại trong bước · thí nghiệm · cách giải và giới hạn · khi dùng trong công việc · mã Python gấp lại · câu đố kiểm tra (bước ③ có 1 câu **phán đoán của AI**).

Màn hình đều nền trắng, mỗi trang mở được mà không cần tệp ngoài (chỉ phông chữ và 3D dùng CDN).

## Sổ tay thực hành và hướng dẫn cho giảng viên

- **Sổ Colab theo từng bài** `notebooks/` — 13 sổ (01~07, 09~14). Tính lại các số liệu của thí nghiệm và đối đầu trong trang với cùng dữ liệu và cùng seed (42), có lưu cả kết quả chạy. Hộp 3 dòng tóm tắt và hộp mã của mỗi trang đều có liên kết 「Mở trong Colab」.
  Ví dụ: [Mở sổ 01 trong Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Hướng dẫn tiến hành cho giảng viên** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — thứ tự tiến hành theo 100 phút, tóm tắt 3 dòng từng bài, ý cốt lõi từng bước, thiết lập đối đầu, câu ghi bảng, chỗ khác dữ liệu gốc.

## Phần thực hành phân tích dữ liệu thật (nội dung độc lập)

Tách biệt với các bài học, đây là chuỗi **tự chạy mã thực hành fintech-data và đọc kết quả**.

| Phần | Trang | Mã·dữ liệu | Chỉ dẫn hình ảnh |
|---|---|---|---|
| #01 · Nạp 6 bộ mã dữ liệu tài chính công khai | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.vi.html) | [`hands_on/01/`](hands_on/01/) — sao chép Revolution~Revolution6 theo tên mã A~F, bản gốc·sổ đã chạy·dữ liệu | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 được tiến hành bằng cách chia thành hai đội (đội Ruồi giấm: Nhà nghiên cứu Ruồi giấm·Sia·Haru·X2 / đội AbaBot: AbaBot·Moa·X1·X3): báo cáo nhóm, báo cáo cá nhân, đối đầu trực quan hóa, tư vấn; Tiến sĩ làm trọng tài. Mỗi vòng có việc mã làm gì · tóm tắt dữ liệu · kết quả chạy · góc phán đoán của AI · câu đố kiểm tra.

## Phản hồi đã áp dụng

- **Rà soát kỹ năng sư phạm (nguyên tắc trước, sư phạm sau):** 13 câu phán đoán của AI, cách đọc ký hiệu (Σ·e·φ·σ·R² v.v.), bổ sung ví dụ tính tay — `src/pages/_teaching.py`
- **Kiểm toán persona (persona-review):** sửa lỗi ví dụ mã, sửa nhãn bảng điều khiển bị chồng lên nhau, thêm sổ Colab chạy được và hướng dẫn giảng viên, trên điện thoại (rộng ≤700px) hoặc chế độ tiết kiệm dữ liệu chỉ tải tòa tháp 3D khi bấm nút

## Chỗ viết khác dữ liệu gốc (các mục chính)

| Bài | Dữ liệu gốc | Chuỗi này |
|---|---|---|
| 5·6·9·10 | Dữ liệu thực hành cá·rượu vang·cá vược | Dữ liệu ngân hàng·bảo hiểm·tiếp thị của fintech-data theo cùng quy trình |
| 11 | Giá PayPal qua yfinance (thay đổi theo thời điểm chạy) | Giá cổ phiếu 2013~2019 trong kho + thêm so sánh với "ngày mai = hôm nay" |
| 7 | Ví dụ yêu cầu bảo hiểm "chính xác 77% → 97%" | Trên cùng dữ liệu, "không ai yêu cầu" đạt 98,5% nên giải thích bằng độ nhạy·AUC |
| 7 | Tỷ lệ rời bỏ ngân hàng 99:1 | Thực tế 84:16 (8,500 : 1,627) |
| 3·4·5 | Câu trong phần làm bài có đáp án đánh dấu khác lời giải | Đã sửa ở kiểm tra giữa kỳ bài 8 |
| Số bài | Bản thảo bài 8~13 | Bài 9~14 của chuỗi này (kiểm tra giữa kỳ ở bài 8) |

Chi tiết có trong mục "Chỗ viết khác dữ liệu gốc" ở chân trang từng trang. Các bài tài chính (11·13) và thí nghiệm giá cổ phiếu **chỉ mang tính giáo dục và không phải tư vấn đầu tư.**

## Tệp

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Build lại

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Đưa ảnh bìa vào

Đặt các ảnh nhận từ Genspark vào thư mục `incoming/` ở gốc kho với tên `cover_00.png` ~ `cover_15.png`, rồi:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Nguồn

- Ahn Sangsun (2024). Bản thảo bài giảng Cơ sở phân tích dữ liệu fintech bài 1~13 v1.0~1.1 (NCS Phân tích dữ liệu fintech 2001010802_19v2).
- Dữ liệu thực hành: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

Viết bởi Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · Giám đốc M-Robo

Tên, thiết lập và bản quyền hình vẽ của nhân vật (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Sia · Moa · X1~X3) thuộc về Ahn Sangsun (cá nhân), không được dùng khi chưa có sự đồng ý. Hình: bộ nhân vật (fruitfly-lab-expressions @ 86d04ac, bộ nhân vật ahnboat_lab_explainer).

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Cơ sở phân tích dữ liệu fintech — Giải thích phòng nghiên cứu

![Màn hình mục lục Cơ sở phân tích dữ liệu fintech](assets/og_series.jpg)

> Dữ liệu của công ty fintech đến từ đâu, được làm sạch thế nào, dự đoán điều gì và được bảo vệ ra sao?

Chuỗi này dựng lại bản thảo bài giảng 「Cơ sở phân tích dữ liệu fintech」 bài 1~13 thành **trang giải thích phòng nghiên cứu cho người không chuyên**. Có kiểm tra giữa kỳ (bài 8) và tổng kết cuối kỳ (bài 15) xen kẽ, nên **tổng cộng 15 bài**. Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt; trong các đối đầu, thực tập sinh Sia và Moa làm trọng tài, còn các thành viên X1·X2·X3 chưa công bố ngồi ghế khán giả.

Mọi thí nghiệm, đối đầu và bảng điều khiển đều được tính từ **dữ liệu tài chính công khai thật của [fintech-data](https://github.com/fintech-data)**, đã sao chép vào thư mục `data/` của kho này.

- **Xem ngay:** https://adminmrobo.github.io/fintech_data_analysis/index.vi.html

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Màn hình đầu — tòa tháp trụ sở Yeouido của FinData Group (3D)

Trụ sở Yeouido của công ty fintech giả định **FinData Group** là **tòa tháp đôi**. Tòa Tây có tầng 1~7 (Phần 1), cánh Đông có tầng 9~14 (Phần 2) và đài quan sát tầng 15, còn **sảnh cầu nối tầng 8** nối hai cánh là nơi kiểm tra giữa kỳ. Mỗi bài tương ứng một phòng ban, mỗi phòng ban một tầng.

| Tầng | Phòng ban | Trang |
|---|---|---|
| 15F (cánh Đông) | Đài quan sát · kiểm tra cuối kỳ | 15 Tổng kết cuối kỳ và câu đố (bài 9~14) |
| 14F | Trung tâm bảo mật thông tin·quản trị dữ liệu | 14 Bảo mật và quản lý chất lượng dữ liệu |
| 13F | Bộ phận robo-advisor | 13 Lập kế hoạch dịch vụ fintech dựa trên dữ liệu |
| 12F | Studio trực quan hóa dữ liệu | 12 Trực quan hóa dữ liệu fintech |
| 11F | Phòng dữ liệu thị trường | 11 Mô hình học sâu và phân tích dữ liệu chuỗi thời gian |
| 10F | Phòng mô hình hóa rủi ro tín dụng | 10 Mô hình hồi quy (2) — logistic·cây quyết định·kỹ thuật đặc trưng |
| 9F | Đội định giá bảo hiểm | 09 Mô hình hồi quy (1) |
| 8F (sảnh cầu nối) | Sảnh kiểm tra giữa kỳ | 08 Tổng kết giữa kỳ và câu đố (bài 1~7) |
| 7F | Phòng kiểm định mô hình | 07 Đánh giá mô hình phân tích dữ liệu |
| 6F | Nhóm phân tích rời bỏ khách hàng | 06 Thực hành phân tích dữ liệu — KNN·SVM·chia tập·chuẩn hóa |
| 5F | Trung tâm tiền xử lý dữ liệu | 05 Mô hình phân loại (1) — Colab và tiền xử lý |
| 4F | Phòng hỗ trợ công cụ phân tích | 04 Hiểu khái niệm phân tích dữ liệu |
| 3F | Phòng kế hoạch dữ liệu | 03 Chuẩn bị phân tích dữ liệu — kế hoạch thu thập |
| 2F | Nhóm thu thập dữ liệu | 02 Kỹ thuật thu thập dữ liệu fintech |
| 1F | Phòng Chiến lược Fintech | 01 Hiểu ngành fintech và dữ liệu fintech |
| L | Sảnh · bàn hướng dẫn | Mục lục |

16 ảnh bìa đều là pixel art 16-bit. Phần 3D được vẽ bằng three.js (CDN jsdelivr). Nếu không tải được, vẫn có thể di chuyển bằng bảng chỉ dẫn bên phải. Thiết lập công ty·chi nhánh chỉ là thiết lập minh họa giả định.

## Cấu trúc và đối đầu

| Trang | Dữ liệu thực hành | Đối đầu | Kết quả |
|---|---|---|---|
| [01](01_fintech_industry.vi.html) | Ngân hàng 10.127 khách | Hành vi 1 cột vs nhân khẩu 16 cột (AUC) | Ruồi giấm |
| [02](02_data_collection.vi.html) | Bảo hiểm 1.338 người · phishing 1.353 website | 600 hồ sơ kiểm tra vs 947 lỗi nhãn (độ nhạy) | Ruồi giấm |
| [03](03_collection_plan.vi.html) | Từ điển khoản vay 78 cột · giá cổ phiếu | Thu thập hằng tháng vs hằng ngày (sai số) | AbaBot |
| [04](04_analysis_concepts.vi.html) | Khách ngân hàng | k=15 chọn theo điểm kiểm tra vs k=1 điểm học 99,8% | Ruồi giấm |
| [05](05_preprocessing.vi.html) | Khách ngân hàng | Giữ danh mục Unknown vs xóa hàng | Hòa |
| [06](06_knn_svm.vi.html) | Khách ngân hàng | SVM có chuẩn hóa vs SVM thô (độ nhạy) | Ruồi giấm |
| [07](07_model_evaluation.vi.html) | Bảo hiểm du lịch 63.326 hồ sơ | Logistic vs "tất cả đều không yêu cầu" | Có điều kiện |
| [08](08_midterm_review.vi.html) | — | Kiểm tra giữa kỳ: 35 câu giáo án · 7 bài toán | — |
| [09](09_regression.vi.html) | Trung tâm thương mại 1.000 người · bảo hiểm | Hồi quy tuyến tính vs KNN (MAE ngoại suy) | Ruồi giấm |
| [10](10_logistic_tree.vi.html) | Khách ngân hàng · bảo hiểm · 6.819 công ty vỡ nợ | 3 đặc trưng gốc vs 6 đặc trưng tạo ra (R²) | AbaBot |
| [11](11_deep_learning_timeseries.vi.html) | Giá cổ phiếu 2013~2019 | "Ngày mai = hôm nay" vs AR(10) (MAE) | Ruồi giấm |
| [12](12_visualization.vi.html) | Bảo hiểm · giá cổ phiếu · chỉ số quốc tế | Trung vị vs trung bình (MAE / RMSE) | Có điều kiện |
| [13](13_robo_advisor.vi.html) | Giá cổ phiếu 2013~2019 | Giữ mua vs giao cắt trung bình động (Amazon / Bitcoin) | Có điều kiện |
| [14](14_security_quality.vi.html) | Bảo hiểm · toàn bộ dữ liệu gốc | Khử định danh ít gộp vs gộp mạnh (số người rủi ro) | AbaBot |
| [15](15_final_review.vi.html) | — | Kiểm tra cuối kỳ: 30 câu giáo án · 6 bài toán | — |

Kết quả đối đầu là Ruồi giấm 6 · AbaBot 3 · có điều kiện 3 · hòa 1, được tách ra để không tạo hiểu lầm rằng "chỉ cần nghi ngờ là thắng".

## Cấu trúc trang của từng bài

Tòa tháp 3D → bìa → phần mở đầu → **Dành cho người mới — trang này trong 3 dòng** → thành viên phòng nghiên cứu → vì sao chọn chủ đề này → các bước ①②③ → **Bảng điều khiển một lượt** → đối đầu → tổng kết → lời kết → chỉ mục tri thức → gói bản thể học·thư mục → chân trang.

Mỗi bước gồm: một điều cần mang theo · vì sao dùng phương pháp này · **Trợ lý không giỏi toán sẽ hỏi thay bạn về công thức** (đơn vị toán ở trường → bảng các mảnh công thức → thử một lần bằng số) · Quy đổi sang đời thường | Trong phân tích dữ liệu · hội thoại trong bước · thí nghiệm · cách giải và giới hạn · khi dùng trong công việc · mã Python gấp lại · câu đố kiểm tra (bước ③ có 1 câu **phán đoán của AI**).

Màn hình đều nền trắng, mỗi trang mở được mà không cần tệp ngoài (chỉ phông chữ và 3D dùng CDN).

## Sổ tay thực hành và hướng dẫn cho giảng viên

- **Sổ Colab theo từng bài** `notebooks/` — 13 sổ (01~07, 09~14). Tính lại các số liệu của thí nghiệm và đối đầu trong trang với cùng dữ liệu và cùng seed (42), có lưu cả kết quả chạy. Hộp 3 dòng tóm tắt và hộp mã của mỗi trang đều có liên kết 「Mở trong Colab」.
  Ví dụ: [Mở sổ 01 trong Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Hướng dẫn tiến hành cho giảng viên** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — thứ tự tiến hành theo 100 phút, tóm tắt 3 dòng từng bài, ý cốt lõi từng bước, thiết lập đối đầu, câu ghi bảng, chỗ khác dữ liệu gốc.

## Phần thực hành phân tích dữ liệu thật (nội dung độc lập)

Tách biệt với các bài học, đây là chuỗi **tự chạy mã thực hành fintech-data và đọc kết quả**.

| Phần | Trang | Mã·dữ liệu | Chỉ dẫn hình ảnh |
|---|---|---|---|
| #01 · Nạp 6 bộ mã dữ liệu tài chính công khai | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.vi.html) | [`hands_on/01/`](hands_on/01/) — sao chép Revolution~Revolution6 theo tên mã A~F, bản gốc·sổ đã chạy·dữ liệu | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 được tiến hành bằng cách chia thành hai đội (đội Ruồi giấm: Nhà nghiên cứu Ruồi giấm·Sia·Haru·X2 / đội AbaBot: AbaBot·Moa·X1·X3): báo cáo nhóm, báo cáo cá nhân, đối đầu trực quan hóa, tư vấn; Tiến sĩ làm trọng tài. Mỗi vòng có việc mã làm gì · tóm tắt dữ liệu · kết quả chạy · góc phán đoán của AI · câu đố kiểm tra.

## Phản hồi đã áp dụng

- **Rà soát kỹ năng sư phạm (nguyên tắc trước, sư phạm sau):** 13 câu phán đoán của AI, cách đọc ký hiệu (Σ·e·φ·σ·R² v.v.), bổ sung ví dụ tính tay — `src/pages/_teaching.py`
- **Kiểm toán persona (persona-review):** sửa lỗi ví dụ mã, sửa nhãn bảng điều khiển bị chồng lên nhau, thêm sổ Colab chạy được và hướng dẫn giảng viên, trên điện thoại (rộng ≤700px) hoặc chế độ tiết kiệm dữ liệu chỉ tải tòa tháp 3D khi bấm nút

## Chỗ viết khác dữ liệu gốc (các mục chính)

| Bài | Dữ liệu gốc | Chuỗi này |
|---|---|---|
| 5·6·9·10 | Dữ liệu thực hành cá·rượu vang·cá vược | Dữ liệu ngân hàng·bảo hiểm·tiếp thị của fintech-data theo cùng quy trình |
| 11 | Giá PayPal qua yfinance (thay đổi theo thời điểm chạy) | Giá cổ phiếu 2013~2019 trong kho + thêm so sánh với "ngày mai = hôm nay" |
| 7 | Ví dụ yêu cầu bảo hiểm "chính xác 77% → 97%" | Trên cùng dữ liệu, "không ai yêu cầu" đạt 98,5% nên giải thích bằng độ nhạy·AUC |
| 7 | Tỷ lệ rời bỏ ngân hàng 99:1 | Thực tế 84:16 (8,500 : 1,627) |
| 3·4·5 | Câu trong phần làm bài có đáp án đánh dấu khác lời giải | Đã sửa ở kiểm tra giữa kỳ bài 8 |
| Số bài | Bản thảo bài 8~13 | Bài 9~14 của chuỗi này (kiểm tra giữa kỳ ở bài 8) |

Chi tiết có trong mục "Chỗ viết khác dữ liệu gốc" ở chân trang từng trang. Các bài tài chính (11·13) và thí nghiệm giá cổ phiếu **chỉ mang tính giáo dục và không phải tư vấn đầu tư.**

## Tệp

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Build lại

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Đưa ảnh bìa vào

Đặt các ảnh nhận từ Genspark vào thư mục `incoming/` ở gốc kho với tên `cover_00.png` ~ `cover_15.png`, rồi:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Nguồn

- Ahn Sangsun (2024). Bản thảo bài giảng Cơ sở phân tích dữ liệu fintech bài 1~13 v1.0~1.1 (NCS Phân tích dữ liệu fintech 2001010802_19v2).
- Dữ liệu thực hành: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

Viết bởi Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · Giám đốc M-Robo

Tên, thiết lập và bản quyền hình vẽ của nhân vật (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Sia · Moa · X1~X3) thuộc về Ahn Sangsun (cá nhân), không được dùng khi chưa có sự đồng ý. Hình: bộ nhân vật (fruitfly-lab-expressions @ 86d04ac, bộ nhân vật ahnboat_lab_explainer).

---

<a id="en"></a>

# Fundamentals of Fintech Data Analysis — Lab Explainer

![Table of contents screen for Fundamentals of Fintech Data Analysis](assets/og_series.jpg)

> Where does fintech company data come from, how is it refined, what does it predict, and how is it protected?

This series rebuilds the lecture manuscript 「Fundamentals of Fintech Data Analysis」 sessions 1–13 as **research-lab explainer pages for non-specialist readers**. Midterm (session 8) and final (session 15) review summaries and quizzes are inserted, for **15 sessions in total**. The Doctor, the Assistant (Haru), the Fruit Fly Researcher, and AbaBot host. In the Showdowns, Intern Sia and Moa serve as judges, and family members X1, X2, and X3, not yet revealed, sit in the audience.

All experiments, showdowns, and dashboards were computed by copying **real public financial data from [fintech-data](https://github.com/fintech-data)** into this repository's `data/` folder.

- **View now:** https://adminmrobo.github.io/fintech_data_analysis/index.en.html

## Language

This series is available in the original Korean and six foreign-language editions.

- How to choose: pick one from the 🌐 language selector at the top of the menu or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: on first visiting a Korean page, if your browser language is supported, you're moved to that language edition. If you come in via a translated URL, it opens as is.
- Append `?lang=en` (and so on) to the URL to open directly in that language.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View now |
|---|---|---|
| 한국어 | `index.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View now](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Opening screen — 3D view of the FinData Group Yeouido headquarters tower

The Yeouido headquarters of the fictional fintech company **FinData Group** is a twin tower. The west wing holds floors 1–7 (Part 1), the high floors of the east wing hold floors 9–14 (Part 2) and a 15th-floor observation deck, and the **8th-floor skybridge lounge** connecting the two wings hosts the midterm check. Each session is one department, and each department is one floor.

| Floor | Department | Page |
|---|---|---|
| 15F (east wing) | Observation deck · final check | 15 Final summary and quiz (Sessions 9–14) |
| 14F | Information Security and Data Governance Center | 14 Data security and quality management |
| 13F | Robo-advisor business unit | 13 Designing data-driven fintech services |
| 12F | Data Visualization Studio | 12 Fintech data visualization |
| 11F | Market Data Lab | 11 Deep learning models and time series data analysis |
| 10F | Credit Risk Modeling Lab | 10 Regression (2) — logistic, decision trees, feature engineering |
| 9F | Insurance Pricing Team | 09 Regression (1) |
| 8F (Skybridge) | Midterm Check Lounge | 08 Midterm summary and quiz (Sessions 1–7) |
| 7F | Model Validation Lab | 07 Evaluating data analysis models |
| 6F | Customer Churn Analysis Team | 06 Data analysis practice — KNN, SVM, splitting, standardization |
| 5F | Data Preparation Center | 05 Classification (1) — Colab and preprocessing |
| 4F | Analysis Tools Support Desk | 04 Understanding data analysis concepts |
| 3F | Data Planning Office | 03 Preparing for data analysis — collection planning |
| 2F | Data Collection Team | 02 Fintech data collection techniques |
| 1F | Fintech Strategy Planning Office | 01 Understanding the fintech industry and fintech data |
| L | Lobby · information desk | Contents |

All 16 cover images are 16-bit pixel art. The 3D view is drawn with three.js (jsDelivr CDN). If it fails to load, you can still navigate with the signboard on the right. Company and branch settings are fictional, for illustration only.

## Structure and showdowns

| Page | Practice data | Showdowns | Results |
|---|---|---|---|
| [01](01_fintech_industry.en.html) | 10,127 bank customers | Behavior, 1 column vs demographics, 16 columns (AUC) | Fruit Fly |
| [02](02_data_collection.en.html) | 1,338 insurance · 1,353 phishing sites | Checked 600 cases vs 947 label errors (recall) | Fruit Fly |
| [03](03_collection_plan.en.html) | Loan data dictionary, 78 columns · stock prices | Monthly collection vs daily collection (error) | AbaBot |
| [04](04_analysis_concepts.en.html) | Bank customers | k=15 chosen by test score vs k=1 with 99.8% training score | Fruit Fly |
| [05](05_preprocessing.en.html) | Bank customers | Keep the Unknown category vs delete rows | Draw |
| [06](06_knn_svm.en.html) | Bank customers | Standardized SVM vs raw SVM (recall) | Fruit Fly |
| [07](07_model_evaluation.en.html) | 63,326 travel insurance records | Logistic regression vs "no claims for everyone" | Conditional |
| [08](08_midterm_review.en.html) | — | Midterm check: 35 textbook questions · 7 calculation problems | — |
| [09](09_regression.en.html) | 1,000 shopping mall customers · insurance | Linear vs KNN regression (extrapolation MAE) | Fruit Fly |
| [10](10_logistic_tree.en.html) | Bank customers · insurance · 6,819 bankrupt firms | 3 base features vs 6 engineered features (R²) | AbaBot |
| [11](11_deep_learning_timeseries.en.html) | Stock prices 2013–2019 | "Tomorrow = today" vs AR(10) (MAE) | Fruit Fly |
| [12](12_visualization.en.html) | Insurance · stock prices · international indicators | Median vs mean (MAE / RMSE) | Conditional |
| [13](13_robo_advisor.en.html) | Stock prices 2013–2019 | Buy and hold vs moving-average crossover (Amazon / Bitcoin) | Conditional |
| [14](14_security_quality.en.html) | Insurance · full raw data | Lightly grouped de-identification vs heavily grouped (number at risk) | AbaBot |
| [15](15_final_review.en.html) | — | Final check: 30 textbook questions · 6 calculation problems | — |

Showdown results: Fruit Fly 6 · AbaBot 3 · Conditional 3 · Draw 1. Split out so no one comes away thinking "just doubting always wins."

## Structure of each session page

3D headquarters tower → cover → hero → **For first-time readers — this page in 3 lines** → lab members → why this topic → steps ①②③ → **Dashboard at a glance** → showdown → summary → outro → knowledge index → ontology and bibliography package → footer.

In each step: one takeaway · why we use this method · **when the Assistant, who struggles with math notation, asks for you** (school math unit → table of formula pieces → try it with numbers) · in everyday terms | in data analysis · step dialogue · experiment · worked solution and limitations · using it at work · collapsed Python code · checkup quiz (step ③ includes one **AI judgment** question).

All screens have white backgrounds, and each page opens without external files (only fonts and 3D are loaded from a CDN).

## Practice notebooks and instructor guide

- **Per-session Colab notebooks** `notebooks/` — 13 total (01–07, 09–14). They recompute the experiment and showdown numbers on each page with the same data and the same seed (42), and the saved outputs are included. Each page's three-line summary box and code box has an "Open in Colab" link.
  Example: [Open notebook 01 in Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Instructor teaching guide** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — the run order for a 100-minute class, the 3-line summary of each session, the key points for each step, showdown setup, board lines, and where we differ from the raw data.

## Hands-on data analysis (standalone content)

Separate from the lecture sessions, this series lets you **run the fintech-data practice code yourself and read the results**.

| Part | Page | Code and data | Image prompt |
|---|---|---|---|
| #01 · Loading six public financial data code sets | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.en.html) | [`hands_on/01/`](hands_on/01/) — copies Revolution through Revolution6 under code names A–F; original, executed notebooks, data | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 is run by lab members split into two teams (Fruit Fly team: Fruit Fly Researcher, Sia, Haru, X2 / AbaBot team: AbaBot, Moa, X1, X3) through team presentations, individual presentations, visualization showdowns, and consultations, with the Doctor as referee. Each round has what the code does · data summary · run results · an AI judgment corner · a checkup quiz.

## Review feedback

- **Teaching-method skill review (principle-first teaching):** 13 AI judgment questions, how to read notation (Σ, e, φ, σ, R², etc.), added hand-calculation examples — `src/pages/_teaching.py`
- **Persona audit (persona-review):** fixed code example errors, fixed dashboard label overlaps, added runnable Colab notebooks and an instructor guide, and changed mobile (width 700px or less) and data-saver mode so the 3D tower loads only when the button is pressed

## Where we wrote differently from the raw data (main items)

| Session | Raw data | This series |
|---|---|---|
| 5·6·9·10 | Fish, wine, and sea bass practice data | The same process on fintech-data bank customer, insurance, and marketing data |
| 11 | yfinance PayPal stock prices (vary by run time) | Added Korean stock prices 2013–2019 from the repository + "tomorrow = today" baseline comparison |
| 7 | Insurance claim case "accuracy 77% → 97%" | On the same data, "no claims for everyone" scores 98.5%, so it is explained using recall and AUC |
| 7 | Bank churn ratio 99:1 | Actual 84:16 (8,500 : 1,627) |
| 3·4·5 | A question whose answer key differed from the explanation | Fixed in the Session 8 midterm check |
| Session number | Manuscript Sessions 8–13 | Sessions 9–14 of this series (midterm check inserted at Session 8) |

Details are in the "Where this differs from the source data" section of each page's footer. The finance sessions (11 and 13) and stock experiments are **for educational purposes only and are not investment advice.**

## Files

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Rebuild

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Adding cover images

Save the images from Genspark in the `incoming/` folder at the repository root with the names `cover_00.png` through `cover_15.png`, then:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Sources

- Ahn Sangsun (2024). Fundamentals of Fintech Data Analysis, lecture manuscripts for Sessions 1–13, v1.0–1.1 (NCS Fintech Data Analysis 2001010802_19v2).
- Practice data: fintech-data, Revolution through Revolution6, https://github.com/fintech-data

---

Written by Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · CEO, M-Robo Inc.

The names, settings, and artwork of the characters (the Doctor · the Assistant (Haru) · the Fruit Fly Researcher · AbaBot · Sia · Moa · X1–X3) are copyright Ahn Sangsun (individual) and may not be used without permission. Images: character pack (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer character pack).

---

<a id="zh"></a>

# 金融科技数据分析基础 — 研究室解读

![金融科技数据分析基础目录画面](assets/og_series.jpg)

> 金融科技公司的数据从哪里来，如何被整理，预测什么，又如何被保护？

本系列是将讲义「金融科技数据分析基础」第1~13课重新制作为**面向非专业读者的实验室解说页面**。在第8课(期中)和第15课(期末)插入总结与测验，**共15课**。博士 · 助手(Haru) · 果蝇研究员 · 算盘宝负责讲解，对决中实习生西娅·茉雅担任裁判，尚未公开的成员 X1·X2·X3 坐在观众席。

所有实验·对决·仪表板，都是将 **[fintech-data](https://github.com/fintech-data)的真实公开金融数据**复制到本仓库 `data/` 后计算的。

- **直接访问:** https://adminmrobo.github.io/fintech_data_analysis/index.zh.html

## 语言

本系列提供韩语原版及6种外语版本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次访问韩语页面时，如果浏览器语言为支持的语言，则会切换到该语言版本。通过翻译版地址访问时则直接打开。
- 在地址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接访问 |
|---|---|---|
| 한국어 | `index.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接访问](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 首页 — FinData 集团汝矣岛总部大楼 (3D)

虚构的金融科技企业 **FinData 集团(FinData Group)** 汝矣岛总部是**双子塔**。西楼有1~7层(第一部分)，东楼上层有9~14层(第二部分)和15层瞭望台，连接两栋楼的**第8层天桥休息室**进行期中检查。一门课对应一个部门，一个部门对应一层楼。

| 楼层 | 部门 | 页面 |
|---|---|---|
| 15F (东楼) | 瞭望台 · 期末检查 | 15 期末总结与测验 (第9~14课) |
| 14F | 信息保护·数据治理中心 | 14 数据安全与质量管理 |
| 13F | 智能投顾事业部 | 13 数据驱动的金融科技服务策划 |
| 12F | 数据可视化工作室 | 12 金融科技数据可视化 |
| 11F | 市场数据实验室 | 11 深度学习模型与时间序列数据分析 |
| 10F | 信用风险建模室 | 10 回归模型(2) — 逻辑回归·决策树·特征工程 |
| 9F | 保险定价团队 | 09 回归模型(1) |
| 8F (天桥) | 期中检查休息室 | 08 期中总结与测验 (第1~7课) |
| 7F | 模型验证室 | 07 数据分析模型的评估 |
| 6F | 客户流失分析团队 | 06 数据分析实践 — KNN·SVM·划分·标准化 |
| 5F | 数据预处理中心 | 05 分类模型(1) — Colab与预处理 |
| 4F | 分析工具支持室 | 04 数据分析概念的理解 |
| 3F | 数据策划室 | 03 数据分析的准备 — 收集计划 |
| 2F | 数据收集团队 | 02 金融科技数据收集技术 |
| 1F | 金融科技战略策划室 | 01 金融科技行业的理解与金融科技数据 |
| L | 大厅 · 服务台 | 目录 |

封面 16 张均为 16 位像素画。3D 使用 three.js(jsdelivr CDN)绘制。若无法加载，仅通过右侧指示牌也可以移动。公司·分公司设置为说明用虚构设定。

## 构成与对决

| 页面 | 实践数据 | 对决 | 结果 |
|---|---|---|---|
| [01](01_fintech_industry.zh.html) | 银行客户 10,127人 | 行为1列 vs 人口统计16列 (AUC) | 果蝇 |
| [02](02_data_collection.zh.html) | 保险1,338人 · 钓鱼1,353个 | 检查的600条 vs 标签错误947条 (召回率) | 果蝇 |
| [03](03_collection_plan.zh.html) | 贷款数据字典78列 · 股价 | 每月1次收集 vs 每天收集 (误差) | 算盘宝 |
| [04](04_analysis_concepts.zh.html) | 银行客户 | 按测试分数选出的 k=15 vs 训练分数99.8%的 k=1 | 果蝇 |
| [05](05_preprocessing.zh.html) | 银行客户 | 保留Unknown类别 vs 删除行 | 平局 |
| [06](06_knn_svm.zh.html) | 银行客户 | 标准化SVM vs 原样SVM (召回率) | 果蝇 |
| [07](07_model_evaluation.zh.html) | 旅行保险 63,326条 | 逻辑回归 vs “全部无理赔” | 有条件 |
| [08](08_midterm_review.zh.html) | — | 期中检查：教材35题 · 计算7题 | — |
| [09](09_regression.zh.html) | 购物网站1,000人 · 保险 | 线性 vs KNN回归 (外推MAE) | 果蝇 |
| [10](10_logistic_tree.zh.html) | 银行客户 · 保险 · 破产6,819家公司 | 基础特征3个 vs 构造特征6个 (R²) | 算盘宝 |
| [11](11_deep_learning_timeseries.zh.html) | 股价 2013~2019 | “明天 = 今天” vs AR(10) (MAE) | 果蝇 |
| [12](12_visualization.zh.html) | 保险 · 股价 · 国际指标 | 中位数 vs 平均值 (MAE / RMSE) | 有条件 |
| [13](13_robo_advisor.zh.html) | 股价 2013~2019 | 买入持有 vs 均线交叉 (亚马逊 / 比特币) | 有条件 |
| [14](14_security_quality.zh.html) | 保险 · 原始数据全部 | 细分去标识 vs 粗分去标识 (风险人数) | 算盘宝 |
| [15](15_final_review.zh.html) | — | 期末检查：教材30题 · 计算6题 | — |

对决结果为果蝇6 · 算盘宝3 · 有条件3 · 平局1，为避免“只要怀疑就赢”的误解而进行了区分。

## 各课次页面的结构

3D总部大楼 → 封面 → 英雄区 → **致初次来访者 — 本页用3行说明** → 实验室成员 → 为什么是这个主题 → 步骤①②③ → **一览仪表板** → 对决 → 总结 → 结语 → 知识索引 → 本体·文献包 → 页脚。

每个步骤包括：本步骤要带走的一件事 · 为什么用这种方法 · **助手(Haru)替不擅长数学公式的读者提问**(学校数学单元 → 公式片段表 → 用数字算一遍) · 用日常来比喻 | 在数据分析中 · 步骤对话 · 实验 · 解法与局限 · 工作中如何使用 · 折叠的Python代码 · 随堂测验(步骤③包含 **AI判断** 题1道)。

所有页面背景均为白色，各页面无需外部文件即可打开(仅字体·3D 使用 CDN)。

## 实践笔记本与讲师指南

- **各课次 Colab 笔记本** `notebooks/` — 共13个(01~07, 09~14)。用相同数据和相同种子(42)重新计算页面中的实验·对决数字，并保存了运行结果。各页面的3行摘要框与代码框中都有「在 Colab 中打开」链接。
  例：[在 Colab 中打开 01 笔记本](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **讲师授课指南** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 以100分钟为基准的授课流程、各课3行摘要·各步骤核心·对决设置·板书语句·与原始数据不同之处。

## 实际动手的数据分析篇 (独立内容)

与讲座课次分开，是**亲自运行 fintech-data 实践代码并阅读结果**的系列。

| 篇 | 页面 | 代码·数据 | 图像说明 |
|---|---|---|---|
| #01 · 导入6个公开金融数据代码 | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.zh.html) | [`hands_on/01/`](hands_on/01/) — 以代码 A~F 名称复制 Revolution~Revolution6，原始·运行版笔记本·数据 | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 中，实验室成员分为两个小组(果蝇小组：果蝇研究员·西娅·Haru·X2 / 算盘宝小组：算盘宝·茉雅·X1·X3)，以小组发表·个人发表·可视化对决·咨询的方式进行，博士担任裁判。每一轮都有代码做了什么 · 数据摘要 · 运行结果 · AI判断区 · 随堂测验。

## 审阅反映

- **教学法技能(先原理的教学法)审阅：** AI判断题13道、符号阅读方法(Σ·e·φ·σ·R² 等)、补充手算示例 — `src/pages/_teaching.py`
- **角色审计(persona-review)：** 修正代码示例错误、修正仪表板标签重叠、新增可运行的 Colab 笔记本·讲师指南、在手机(宽度700px以下)·省流模式下改为仅在点击按钮时加载3D大楼

## 与原始数据不同之处 (主要项目)

| 课次 | 原始数据 | 本系列 |
|---|---|---|
| 5·6·9·10 | 鱼·葡萄酒·鲈鱼实践数据 | 用 fintech-data 银行客户·保险·营销数据走同一过程 |
| 11 | yfinance PayPal 股价(每次运行结果不同) | 仓库内股价 2013~2019 + 新增“明天 = 今天”基准比较 |
| 7 | 保险理赔案例 “准确率 77% → 97%” | 同一数据中“全部无理赔”即为98.5%，因此用召回率·AUC说明 |
| 7 | 银行流失比例 99:1 | 实际为 84:16 (8,500 : 1,627) |
| 3·4·5 | 练习题答案标示与解说不一致的题目 | 在第8课期中检查中已更正 |
| 课次编号 | 讲义第8~13课 | 本系列第9~14课 (第8课插入期中检查) |

详细内容请见各页页脚的“与原始数据不同之处”。金融相关课次(11·13)和股价实验**仅用于教学，不构成投资建议。**

## 文件

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 重新构建

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 放入封面图画

将从 Genspark 获得的图画保存到仓库根目录的 `incoming/` 文件夹，命名为 `cover_00.png` ~ `cover_15.png`，然后：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出处

- 安尚善 (2024). 金融科技数据分析基础 第1~13课讲义 v1.0~1.1 (NCS 金融科技数据分析 2001010802_19v2).
- 实践数据: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

作者 · 安尚善 ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo 公司 CEO

角色(博士 · 助手(Haru) · 果蝇研究员 · 算盘宝 · 西娅 · 茉雅 · X1~X3)的名称·设定·图画著作权归安尚善(个人)所有，未经许可不得使用。图画：角色包 (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer 角色包)。

---

<a id="ja"></a>

# フィンテックデータ分析基礎 — 研究室解説

![フィンテックデータ分析の基礎 目次の画面](assets/og_series.jpg)

> フィンテック企業のデータはどこから来て、どう磨かれ、何を当て、どう守られるのか？

講義原稿『フィンテックデータ分析の基礎』1〜13回目を、**非専門の読者向けの研究室解説ページ**として作り直したシリーズです。8回目（中間）と15回目（期末）に要約とクイズを挟み、**全15回**です。博士・助手（ハル）・ショウジョウバエ研究員・算盤ボットが進行し、対決ではインターンのシアとモアが審判を、まだ公開されていない仲間X1・X2・X3が観客席を担当します。

すべての実験・対決・ダッシュボードは、**[fintech-data](https://github.com/fintech-data)の実際の公開金融データ**を、このリポジトリの`data/`にコピーして計算しています。

- **すぐ見る：** https://adminmrobo.github.io/fintech_data_analysis/index.ja.html

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの🌐言語選択ボックスか、右下の🌐バナーから選んでください。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語なら、その言語版に移動します。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に`?lang=en`のように付けると、その言語ですぐ開きます。
- 言語版ファイルは`名前.言語コード.html`の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## 最初の画面 — ピンデータグループ 汝矣島本社タワー（3D）

架空のフィンテック企業**ピンデータグループ（FinData Group）**の汝矣島本社は**双子のタワー**です。西館に1〜7階（第1部）、東館の高層部に9〜14階（第2部）と15階の展望台があり、二つの棟を結ぶ**8階のスカイブリッジラウンジ**で中間点検を行います。一つの回が一つの部署、一つの部署が一つのフロアです。

| 階 | 部署 | ページ |
|---|---|---|
| 15F（東館） | 展望台・期末点検 | 15 期末のまとめとクイズ（9〜14回目） |
| 14F | 情報保護・データガバナンスセンター | 14 データセキュリティと品質管理 |
| 13F | ロボアドバイザー事業部 | 13 データ基盤のフィンテックサービス企画 |
| 12F | データ可視化スタジオ | 12 フィンテックデータの可視化 |
| 11F | マーケットデータラボ | 11 深層学習モデルと時系列データ分析 |
| 10F | 信用リスクモデリング室 | 10 回帰モデル(2) — ロジスティック・決定木・特徴量エンジニアリング |
| 9F | 保険価格算定チーム | 09 回帰モデル(1) |
| 8F（スカイブリッジ） | 中間点検ラウンジ | 08 中間のまとめとクイズ（1〜7回目） |
| 7F | モデル検証室 | 07 データ分析モデルの評価 |
| 6F | 顧客離脱分析チーム | 06 データ分析実習 — KNN・SVM・分割・標準化 |
| 5F | データ前処理センター | 05 分類モデル(1) — Colabと前処理 |
| 4F | 分析ツール支援室 | 04 データ分析の概念の理解 |
| 3F | データ企画室 | 03 データ分析の準備 — 収集計画 |
| 2F | データ収集チーム | 02 フィンテックデータの収集技術 |
| 1F | フィンテック戦略企画室 | 01 フィンテック産業の理解とフィンテックデータ |
| L | ロビー・案内デスク | 目次 |

表紙の16枚はすべて16ビットのドット絵です。3Dはthree.js（jsdelivr CDN）で描画します。読み込めない場合は、右側の案内板だけで移動できます。会社・支社の設定は説明用の架空の設定です。

## 構成と対決

| ページ | 実習データ | 対決 | 結果 |
|---|---|---|---|
| [01](01_fintech_industry.ja.html) | 銀行の顧客10,127人 | 行動1列 vs 人口統計16列（AUC） | ショウジョウバエ |
| [02](02_data_collection.ja.html) | 保険1,338人 · フィッシング1,353件 | 点検した600件 vs ラベル誤り947件（再現率） | ショウジョウバエ |
| [03](03_collection_plan.ja.html) | ローンデータ辞書78列 · 株価 | 月1回の収集 vs 毎日の収集（誤差） | アバボット |
| [04](04_analysis_concepts.ja.html) | 銀行の顧客 | テストの点数で選んだk=15 vs 学習の点数99.8%のk=1 | ショウジョウバエ |
| [05](05_preprocessing.ja.html) | 銀行の顧客 | Unknownのカテゴリを残す vs 行を削除 | 引き分け |
| [06](06_knn_svm.ja.html) | 銀行の顧客 | 標準化したSVM vs そのままのSVM（再現率） | ショウジョウバエ |
| [07](07_model_evaluation.ja.html) | 旅行者保険63,326件 | ロジスティック vs「全員請求なし」 | 条件付き |
| [08](08_midterm_review.ja.html) | — | 中間点検：教材35問 · 計算7問 | — |
| [09](09_regression.ja.html) | ショッピングモール1,000人 · 保険 | 線形 vs KNN回帰（外挿MAE） | ショウジョウバエ |
| [10](10_logistic_tree.ja.html) | 銀行の顧客 · 保険 · 倒産6,819社 | 基本特徴量3個 vs 作った特徴量6個（R²） | アバボット |
| [11](11_deep_learning_timeseries.ja.html) | 株価 2013〜2019 | 「明日 = 今日」 vs AR(10)（MAE） | ショウジョウバエ |
| [12](12_visualization.ja.html) | 保険 · 株価 · 国際指標 | 中央値 vs 平均（MAE / RMSE） | 条件付き |
| [13](13_robo_advisor.ja.html) | 株価 2013〜2019 | 買って保有 vs 移動平均のクロス（Amazon / ビットコイン） | 条件付き |
| [14](14_security_quality.ja.html) | 保険 · 元データ全体 | まとめが少ない非識別化 vs 大きくまとめた非識別化（危険人数） | アバボット |
| [15](15_final_review.ja.html) | — | 期末点検：教材30問 · 計算6問 | — |

対決の結果は ショウジョウバエ6 · 算盤ボット3 · 条件付き3 · 引き分け1 で、「疑うだけなら勝つ」という誤解が生まれないよう分けました。

## 各回ページの構成

3D本社タワー → 表紙 → ヒーロー → **初めての方へ — このページを3行で** → 研究室のメンバー → なぜこのテーマか → 段階 ①②③ → **一目で見るダッシュボード** → 対決 → まとめ → アウトロ → 知識索引 → オントロジー・書誌パッケージ → フッター。

段階ごとに：この段階で持ち帰る一つのこと · なぜこの方法を使うのか · **数式が苦手な助手が代わりに質問します**（学校の数学の単元 → 式の部品の表 → 数字で一度やってみる） · 日常でいえば | データ分析では · 段階の会話 · 実験 · 解き方と限界 · 業務で使うとき · 折りたたんだPythonコード · 確認クイズ（段階③には**AIの判断**問題1問）。

画面はすべて白背景で、各ページは外部ファイルなしで開きます（フォントと3Dだけ CDN）。

## 実習ノートブックと講師用ガイド

- **回ごとのColabノートブック** `notebooks/` — 13個（01〜07、09〜14）。ページの実験・対決の数字を同じデータ・同じシード（42）で計算し直せ、実行結果まで保存されています。各ページの3行要約ボックスとコードボックスに「Colabで開く」リンクがあります。
  例：[01 ノートブックをColabで開く](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **講師用の進行ガイド** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100分基準の進行順、回ごとの3行要約・段階ごとの要点・対決の設定・板書の文・元データと違う箇所。

## 実際にやってみるデータ分析編（独立コンテンツ）

講義の回とは別に、fintech-data の実習コードを**自分で動かし、結果を読む**シリーズです。

| 編 | ページ | コード・データ | 画像の指示文 |
|---|---|---|---|
| #01 · 公開金融データのコード6個を読み込む | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ja.html) | [`hands_on/01/`](hands_on/01/) — Revolution〜Revolution6をコードA〜Fの名前でコピー、原本・実行版ノートブック・データ | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01は、研究室のメンバーが二つのチーム（ショウジョウバエチーム：ショウジョウバエ研究員・シア・ハル・X2 ／ 算盤ボットチーム：算盤ボット・モア・X1・X3）に分かれ、グループ発表・個人発表・可視化対決・相談で進め、博士が審判を務めます。ラウンドごとに、コードがすること・データの要約・実行結果・AI判断コーナー・確認クイズがあります。

## レビュー反映

- **教育法スキル（原理先行の教育法）レビュー：** AI判断問題13問、記号の読み方（Σ・e・φ・σ・R²など）、手計算の例の補強 — `src/pages/_teaching.py`
- **ペルソナ監査（persona-review）：** コード例の誤りを修正、ダッシュボードのラベルの重なりを修正、実行可能なColabノートブック・講師用ガイドを追加、スマートフォン（幅700px以下）・データ節約モードでは3Dタワーをボタンを押したときだけ読み込むよう変更

## 元データと違えて書いた箇所（主な項目）

| 回 | 元データ | このシリーズ |
|---|---|---|
| 5·6·9·10 | 魚・ワイン・スズキの実習データ | fintech-dataの銀行顧客・保険・マーケティングデータで同じ過程 |
| 11 | yfinanceのPayPal株価（実行時点ごとに変わる） | リポジトリ内の株価 2013〜2019 + 「明日 = 今日」を基準比較に追加 |
| 7 | 保険請求の事例「正解率 77% → 97%」 | 同じデータで「全員請求なし」が98.5%のため、再現率・AUCで説明 |
| 7 | 銀行の離脱比率 99:1 | 実際は 84:16（8,500 : 1,627） |
| 3·4·5 | 問題演習の正解表示が解説と異なる問題 | 8回目の中間点検で修正 |
| 回番号 | 原稿 8〜13回目 | このシリーズ 9〜14回目（8回目に中間点検） |

詳細は各ページのフッターの「元データと違えて書いた箇所」にあります。金融の回（11・13）と株価の実験は**教育用であり、投資助言ではありません。**

## ファイル

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## 再ビルドする

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### 表紙の絵を入れる

Gensparkで受け取った絵をリポジトリのルートにある`incoming/`フォルダに`cover_00.png`〜`cover_15.png`の名前で入れて：

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## 出典

- 安相善（2024）．フィンテックデータ分析の基礎 1〜13回目の講義原稿 v1.0〜1.1（NCSフィンテックデータ分析 2001010802_19v2）．
- 実習データ：fintech-data、Revolution〜Revolution6、https://github.com/fintech-data

---

文・安相善（[www.ahnboat.xyz](https://www.ahnboat.xyz)）・(株)M-Robo 代表

キャラクター（博士・助手（ハル）・ショウジョウバエ研究員・算盤ボット・シア・モア・X1〜X3）の名前・設定・絵の著作権は安相善（個人）にあり、許可なく使用できません。絵：キャラクターパック（fruitfly-lab-expressions @ 86d04ac、ahnboat_lab_explainer キャラクターパック）。

---

<a id="uz"></a>

# Fintech maʼlumot tahlili asoslari — tadqiqot laboratoriyasi sharhi

![Fintech ma'lumot tahlili asoslari mundarija ekrani](assets/og_series.jpg)

> Fintech kompaniyasining ma'lumoti qayerdan keladi, qanday tozalanadi, nimani bashorat qiladi va qanday himoyalanadi?

Bu seriya "Fintech ma'lumot tahlili asoslari" 1–13-dars matni asosida **noekspertlar uchun tadqiqot laboratoriyasi sharhi sahifalari** sifatida qayta yaratilgan. 8-dars (oraliq) va 15-dars (yakuniy) da xulosa va test qo'shilgan, shuning uchun jami **15 dars**. Doktor · yordamchi (Haru) · meva pashshasi tadqiqotchisi · AbaBot olib boradi; bellashuvda stajyor Sia va Moa hakam, hali ochilmagan oila a'zolari X1, X2, X3 tomoshabin o'rnida.

Barcha tajriba, bellashuv va boshqaruv paneli **[fintech-data](https://github.com/fintech-data) dagi haqiqiy ochiq moliyaviy ma'lumot** bilan hisoblangan va bu repozitoriyning `data/` papkasiga nusxalangan.

- **Bu yerdan koʻring:** https://adminmrobo.github.io/fintech_data_analysis/index.uz.html

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi nusxada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katakchasidan yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi marta kirilganda brauzer tili qoʻllab-quvvatlanadigan til boʻlsa, oʻsha tildagi nusxaga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshilsa, oʻsha tilda darhol ochiladi.
- Tarjima fayli nomi `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Bu yerdan koʻring |
|---|---|---|
| 한국어 | `index.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Bu yerdan koʻring](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Birinchi ekran — FinData Group Yeouido bosh ofis minorasi (3D)

Xayoliy fintech kompaniyasi **FinData Group (FinData Group)** Yeouido bosh ofisi **egizak minoralar**dan iborat. Gʻarbiy minorada 1–7-qavatlar (1-qism), sharqiy minoraning yuqori qismida 9–14-qavatlar (2-qism) va 15-qavatdagi kuzatuv maydoni bor; ikki binoni bogʻlovchi **8-qavatdagi osma koridor lounge**da oraliq nazorat oʻtkaziladi. Bir dars — bitta boʻlim, bitta boʻlim — bitta qavat.

| Qavat | Boʻlim | Sahifa |
|---|---|---|
| 15-qavat (sharqiy minora) | Kuzatuv maydoni · yakuniy takrorlash | 15 Yakuniy xulosa va test (9–14-darslar) |
| 14F | Axborot xavfsizligi va ma’lumot boshqaruvi markazi | 14 Ma'lumot xavfsizligi va sifatini boshqarish |
| 13F | Robo-maslahatchi bo‘limi | 13 Ma'lumotga asoslangan fintech xizmatini rejalashtirish |
| 12F | Ma'lumot vizualizatsiyasi studiyasi | 12 Fintech ma'lumotlarini vizualizatsiya qilish |
| 11F | Bozor ma’lumotlari laboratoriyasi | 11 Chuqur oʻqitish modellari va vaqt qatorlari tahlili |
| 10F | Kredit riskini modellashtirish xonasi | 10 Regressiya modellari (2) — logistik, qaror daraxti, xususiyat muhandisligi |
| 9F | Sugʻurta narxlash jamoasi | 09 Regressiya modellari (1) |
| 8-qavat (osma koridor) | Oraliq nazorat lounge'i | 08 Oraliq xulosa va test (1–7-darslar) |
| 7F | Model tekshiruv xonasi | 07 Ma'lumot tahlili modellarini baholash |
| 6F | Mijoz ketishini tahlil qilish jamoasi | 06 Ma'lumot tahlili amaliyoti — KNN·SVM·bo'lish·standartlashtirish |
| 5F | Ma'lumotni oldindan ishlash markazi | 05 Tasniflash modellari (1) — Colab va qayta ishlash |
| 4F | Tahlil vositalari xizmati | 04 Ma'lumot tahlili tushunchalarini tushunish |
| 3F | Ma'lumotlar rejalashtirish xonasi | 03 Ma'lumot tahlilига tayyorgarlik — yigʻish rejasi |
| 2F | Ma'lumot yigʻish jamoasi | 02 Fintech ma'lumotlarini yigʻish texnologiyasi |
| 1F | Fintech strategik rejalashtirish xonasi | 01 Fintech sanoatini tushunish va fintech ma'lumoti |
| L | Lobbi · axborot stoli | Mundarija |

Muqovaning 16 ta rasmi barchasi 16 bitli piksel sanʼatida. 3D tasvirni three.js (jsdelivr CDN) chizadi. Yuklanmasa, oʻng tomondagi yoʻriqnoma bilan ham yurish mumkin. Kompaniya va filial sozlamalari tushuntirish uchun oʻylab topilgan.

## Tuzilma va bellashuv

| Sahifa | Amaliy ma'lumot | Bellashuv | Natija |
|---|---|---|---|
| [01](01_fintech_industry.uz.html) | Bank mijozlari 10 127 kishi | Xatti-harakat 1 ustun va demografiya 16 ustun (AUC) | Pashsha |
| [02](02_data_collection.uz.html) | Sug'urta 1 338 kishi · fishing 1 353 ta | Tekshirilgan 600 ta va yorliq xatosi 947 ta (qamrov) | Pashsha |
| [03](03_collection_plan.uz.html) | Kredit ma'lumoti lugʻati 78 ustun · aksiya narxi | Oyiga 1 marta yigʻish va har kuni yigʻish (xato) | AbaBot |
| [04](04_analysis_concepts.uz.html) | Bank mijozi | Test ballari bo'yicha tanlangan k=15 va o'quv ballari 99.8% bo'lgan k=1 | Pashsha |
| [05](05_preprocessing.uz.html) | Bank mijozi | Unknown toifasini saqlash va qatorlarni o'chirish | Durrang |
| [06](06_knn_svm.uz.html) | Bank mijozi | Standartlashtirilgan SVM va standartlashtirilmagan SVM (qamrov) | Pashsha |
| [07](07_model_evaluation.uz.html) | Sayohat sug'urtasi 63 326 ta | Logistik va "hech kim da'vo qilmaydi" taqqoslash | Shartli |
| [08](08_midterm_review.uz.html) | — | Oraliq nazorat: darslik 35 savol · hisob 7 masala | — |
| [09](09_regression.uz.html) | Onlayn do'kon 1 000 kishi · sug'urta | Chiziqli va KNN regressiya (ekstrapolyatsiya MAE) | Pashsha |
| [10](10_logistic_tree.uz.html) | Bank mijozlari · sug'urta · bankrotlik 6 819 ta kompaniya | Asosiy 3 xususiyat va yaratilgan 6 xususiyat (R²) | AbaBot |
| [11](11_deep_learning_timeseries.uz.html) | Aksiya narxi 2013–2019 | "Ertaga = bugun" va AR(10) (MAE) | Pashsha |
| [12](12_visualization.uz.html) | Sugʻurta · aksiya narxi · xalqaro koʻrsatkichlar | Mediana va oʻrtacha (MAE / RMSE) | Shartli |
| [13](13_robo_advisor.uz.html) | Aksiya narxi 2013–2019 | Ushlab turish va harakatlanuvchi oʻrtacha kesishmasi (Amazon / Bitcoin) | Shartli |
| [14](14_security_quality.uz.html) | Sugʻurta · barcha asl ma'lumotlar | Kam guruhlangan va koʻp guruhlangan shaxssizlantirish (xavfli shaxslar soni) | AbaBot |
| [15](15_final_review.uz.html) | — | Yakuniy nazorat: darslik 30 savol · hisob 6 masala | — |

Bellashuv natijasi: meva pashshasi 6 · AbaBot 3 · shartli 3 · durang 1 — "faqat shubhalansangiz yutasiz" degan tushuncha paydo bo'lmasligi uchun ajratilgan.

## Har bir dars sahifasining tuzilmasi

3D bosh ofis minorasi → muqova → kirish → **Yangi kelganlarga — bu sahifani 3 qatorda** → laboratoriya a'zolari → nega bu mavzu → bosqichlar ①②③ → **bir qarashda boshqaruv paneli** → bellashuv → xulosa → xayrlashuv → bilimlar indeksi → ontologiya·bibliografiya toʻplami → pastki qism.

Har bir bosqichda: bu bosqichdan bitta narsa · nega bu usul · **matematik formulalardan qiynaladigan yordamchi nima deb soʻraydi** (maktab matematikasi → formula boʻlaklari jadvali → raqamlar bilan bir marta hisoblash) · kundalik hayotda | ma'lumot tahlilida · bosqich suhbati · tajriba · yechim va cheklovlar · ishda qoʻllash · yopiq Python kodi · tekshiruv testi (③ bosqichida **AI hukmi** savoli bor).

Barcha ekranlar oq fonda, har bir sahifa tashqi fayllarsiz ochiladi (faqat shrift va 3D CDN orqali).

## Amaliy noutbuklar va oʻqituvchi qoʻllanmasi

- **Darsma-dars Colab daftarlari** `notebooks/` — 13 ta (01–07, 09–14). Sahifadagi tajriba va bellashuv raqamlari bir xil ma'lumot va bir xil seed (42) bilan qayta hisoblanadi, ijro natijalari ham saqlangan. Har bir sahifadagi 3 qatorli xulosa va kod qutisida "Colab'da ochish" havolasi bor.
  Masalan: [01 noutbuk Colabda ochish](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Oʻqituvchi uchun dars rejasi** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — 100 daqiqalik tartib, har bir dars uchun 3 qatorli xulosa, bosqich asosiy jumlalari, bellashuv sozlamasi, taxtaga yoziladigan jumlalar, asl ma'lumotdan farq qilgan joylar.

## Haqiqiy ma'lumot tahlili amaliyoti (mustaqil kontent)

Dars boʻlimlaridan alohida, fintech-data amaliy kodlarini **oʻzingiz ishga tushirib, natijasini oʻqish** seriyasi.

| Qism | Sahifa | Kod · ma'lumot | Rasm koʻrsatmasi |
|---|---|---|---|
| #01 · Ochiq moliyaviy ma'lumot kodlarini yuklash (6 ta) | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.uz.html) | [`hands_on/01/`](hands_on/01/) — Revolution–Revolution6 ni A–F kod nomlari bilan nusxalash, asl nusxa, ishga tushirilgan noutbuk va ma'lumot | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 laboratoriya a'zolari ikki jamoaga boʻlinib (Pashsha jamoasi: Meva pashshasi tadqiqotchisi · Sia · Haru · X2 / AbaBot jamoasi: AbaBot · Moa · X1 · X3) guruh taqdimoti, yakka taqdimot, vizualizatsiya bellashuvi va maslahat bilan oʻtadi, Doktor hakamlik qiladi. Har bir raundda kod nima qilishi · ma'lumot xulosasi · ishga tushirish natijasi · AI hukmi burchagi · tekshiruv testi bor.

## Sharhlar natijasi

- **Oʻqitish usuli (avval tamoyil) sharhi:** AI hukmi savollari 13 ta, belgilarni oʻqish (Σ·e·φ·σ·R² va boshqalar), qoʻl hisobi misollari kuchaytirildi — `src/pages/_teaching.py`
- **Persona auditi (persona-review):** kod misollaridagi xatolar tuzatildi, boshqaruv panelidagi yorliqlar ustma-ust tushishi tuzatildi, ishlaydigan Colab noutbuk va oʻqituvchi qoʻllanmasi qoʻshildi, mobil (kengligi 700px va pastda) va ma'lumot tejash rejimida 3D minora faqat tugma bosilganda yuklanadi

## Asl ma'lumotdan farq qilgan joylar (asosiy bandlar)

| Dars | Asl ma'lumot | Bu seriya |
|---|---|---|
| 5·6·9·10 | Baliq·sharob·bass amaliy ma'lumoti | fintech-data bank mijozlari·sugʻurta·marketing ma'lumoti bilan xuddi shu jarayon |
| 11 | yfinance PayPal aksiya narxi (har ishga tushirishda oʻzgaradi) | Repodagi 2013–2019 yillar aksiyasi + "ertaga = bugun" asosidagi taqqoslash qo'shildi |
| 7 | Sug'urta da'vosi misoli "aniqlik 77% → 97%" | Bir xil ma'lumotda "hech kim da'vo qilmaydi" 98.5% bo'lgani uchun eslatma va AUC bilan tushuntirildi |
| 7 | Bank ketish nisbati 99:1 | Haqiqiy 84:16 (8 500 : 1 627) |
| 3·4·5 | Test savoli javob belgisi izohdan farq qiladigan savol | 8-darsdagi oraliq nazoratda tuzatildi |
| Dars raqami | Matn 8–13-darslar | Bu seriya 9–14-darslar (8-darsga oraliq nazorat) |

Batafsil ma'lumot har bir sahifa pastidagi "asl ma'lumotdan farqli joylar"da. Moliyaviy darslar (11 va 13) va aksiya tajribalari **o'quv maqsadida, investitsiya bo'yicha maslahat emas.**

## Fayllar

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Qayta yigʻish

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Muqova rasmini qoʻshish

Genspark'dan olingan rasmlarni repozitoriy ildizidagi `incoming/` papkasiga `cover_00.png` ~ `cover_15.png` nomlari bilan joylang va:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Manba

- Ahn Sangsun (2024). Fintech ma'lumot tahlili asoslari, 1–13-dars matni v1.0–1.1 (NCS Fintech ma'lumot tahlili 2001010802_19v2).
- Amaliy ma'lumot: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Matn · Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · M-Robo kompaniyasi rahbari

Qahramonlar (Doktor · yordamchi (Haru) · Meva pashshasi tadqiqotchisi · AbaBot · Sia · Moa · X1–X3) nomlari, sozlamalari va rasmlarining mualliflik huquqi Ahn Sangsunga (shaxsan) tegishli, ruxsatsiz ishlatib boʻlmaydi. Rasmlar: qahramon paketi (fruitfly-lab-expressions @ 86d04ac, ahnboat_lab_explainer qahramon paketi).

---

<a id="ru"></a>

# Основы анализа финтех-данных — комментарии лаборатории

![Оглавление серии Основы анализа финтех-данных](assets/og_series.jpg)

> Откуда берутся данные финтех-компании, как их очищают, что они предсказывают и как их защищают?

Эта серия переписывает конспект «Основы анализа финтех-данных», раунды 1–13, в **лабораторный разбор для читателей без технического образования**. Вставлены итоговые резюме и тесты на раунде 8 (промежуточный) и раунде 15 (итоговый) — **всего 15 раундов**. Ведут Доктор, ассистент (Хару), Исследователь-дрозофила и АбаБот; в поединках стажёры Сия и Моа судят, а ещё не раскрытые сотрудники X1, X2 и X3 сидят в зале.

Все эксперименты, поединки и панели посчитаны на **реальных открытых финансовых данных [fintech-data](https://github.com/fintech-data)**, скопированных в папку `data/` этого репозитория.

- **Открыть сразу:** https://adminmrobo.github.io/fintech_data_analysis/index.ru.html

## Язык

Эта серия доступна на корейском оригинале и на 6 переводах.

- Как выбрать: в меню вверху страницы — поле выбора языка 🌐, или нижний правый баннер 🌐. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом входе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте в конец адреса, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Первый экран — головной офис группы FinData в Ёидо (3D)

Головной офис вымышленной финтех-компании **FinData Group** в Ёидо — **башни-близнецы**. В западном корпусе этажи 1–7 (часть 1), в восточном корпусе высокие этажи 9–14 (часть 2) и смотровая площадка на 15 этаже, а на 8 этаже, в **скайбридж-лаундже**, соединяющем корпуса, проходит промежуточная проверка. Один раунд — один отдел, один отдел — один этаж.

| Этаж | Отдел | Стр. |
|---|---|---|
| 15F (восточный корпус) | Смотровая площадка · итоговая проверка | 15 Итоговое резюме и тест (раунды 9–14) |
| 14F | Центр информационной безопасности и управления данными | 14 Безопасность и управление качеством данных |
| 13F | Подразделение робо-советников | 13 Проектирование финтех-сервисов на основе данных |
| 12F | Студия визуализации данных | 12 Визуализация финтех-данных |
| 11F | Лаборатория рыночных данных | 11 Модели глубокого обучения и анализ временных рядов |
| 10F | Лаборатория моделирования кредитного риска | 10 Модели регрессии (2) — логистическая, деревья решений, инжиниринг признаков |
| 9F | Отдел ценообразования страхования | 09 Модели регрессии (1) |
| 8F (скайбридж) | Зал промежуточной проверки | 08 Промежуточное резюме и тест (раунды 1–7) |
| 7F | Зал проверки моделей | 07 Оценка моделей анализа данных |
| 6F | Отдел анализа оттока клиентов | 06 Практика анализа данных — KNN, SVM, разбиение, стандартизация |
| 5F | Центр предобработки данных | 05 Модели классификации (1) — Colab и предобработка |
| 4F | Отдел поддержки аналитических инструментов | 04 Понятия анализа данных |
| 3F | Отдел планирования данных | 03 Подготовка к анализу — план сбора |
| 2F | Команда сбора данных | 02 Технологии сбора финтех-данных |
| 1F | Отдел стратегического планирования финтеха | 01 Понимание финтех-индустрии и финтех-данных |
| L | Холл · стойка информации | Оглавление |

Все 16 обложек — пиксель-арт 16-бит. 3D рисуется через three.js (CDN jsdelivr). Если его не удалось загрузить, переходить можно и по указателю справа. Настройки компании и филиалов — вымышленные, для пояснения.

## Состав и поединки

| Стр. | Учебные данные | Поединки | Результаты |
|---|---|---|---|
| [01](01_fintech_industry.ru.html) | 10 127 клиентов банка | Поведение 1 столбец против демографии 16 столбцов (AUC) | Дрозофила |
| [02](02_data_collection.ru.html) | Страхование 1 338 человек · фишинг 1 353 записи | Проверено 600 записей против 947 ошибок меток (полнота) | Дрозофила |
| [03](03_collection_plan.ru.html) | 78 столбцов данных о кредитах · цены акций | Сбор раз в месяц против ежедневного (погрешность) | АбаБот |
| [04](04_analysis_concepts.ru.html) | Клиенты банка | k=15 по баллу на контроле против 99,8% на обучении при k=1 | Дрозофила |
| [05](05_preprocessing.ru.html) | Клиенты банка | Сохранить категорию Unknown против удаления строк | Ничья |
| [06](06_knn_svm.ru.html) | Клиенты банка | SVM со стандартизацией против без неё (полнота) | Дрозофила |
| [07](07_model_evaluation.ru.html) | 63 326 случаев страхования путешествий | Логистическая регрессия против «никто не обращается» | Условно |
| [08](08_midterm_review.ru.html) | — | Промежуточная проверка: 35 вопросов из учебника · 7 расчётных задач | — |
| [09](09_regression.ru.html) | 1 000 клиентов магазина · страхование | Линейная против KNN-регрессии (экстраполяция MAE) | Дрозофила |
| [10](10_logistic_tree.ru.html) | Клиенты банка · страхование · дефолт 6 819 компаний | 3 базовых признака против 6 созданных (R²) | АбаБот |
| [11](11_deep_learning_timeseries.ru.html) | Цены акций 2013–2019 | «Завтра = сегодня» против AR(10) (MAE) | Дрозофила |
| [12](12_visualization.ru.html) | Страхование · цены акций · международные показатели | Медиана против среднего (MAE / RMSE) | Условно |
| [13](13_robo_advisor.ru.html) | Цены акций 2013–2019 | Купить и держать против пересечения скользящих средних (Amazon / биткоин) | Условно |
| [14](14_security_quality.ru.html) | Страхование · полный исходный набор | Слабое обезличивание против сильного (количество людей под риском) | АбаБот |
| [15](15_final_review.ru.html) | — | Итоговая проверка: 30 вопросов из учебника · 6 расчётных задач | — |

Итоги поединков: дрозофила 6 · АбаБот 3 · условно 3 · ничья 1. Чтобы не возникало вывода «достаточно сомневаться, чтобы выиграть», результаты разделены по критериям.

## Структура страниц раундов

3D-головной офис → обложка → герой → **Для тех, кто пришёл впервые — эта страница в 3 строках** → команда лаборатории → почему эта тема → этапы ①②③ → **Панель одним взглядом** → поединок → итоги → заключение → индекс знаний → пакет онтологии и библиографии → нижний колонтитул.

На каждом этапе: главная мысль этапа · почему выбран этот метод · **ассистент, который не любит математические формулы, задаёт вопросы за вас** (школьный раздел математики → таблица частей формулы → разобрать на числах) · в быту это · в анализе данных · беседа этапа · эксперимент · разбор и ограничения · как применить на работе · свёрнутый код на Python · вопросы для проверки (на этапе ③ — один вопрос **Суждение ИИ**).

Все экраны на белом фоне, каждая страница открывается без внешних файлов (CDN только для шрифтов и 3D).

## Практические ноутбуки и руководство для преподавателя

- **Ноутбуки Colab по раундам** `notebooks/` — 13 шт. (01–07, 09–14). Они пересчитывают цифры экспериментов и поединков на страницах на тех же данных и с тем же seed (42), сохранённые результаты выполнения тоже есть. В поле «3 строки» и в блоках кода на каждой странице есть ссылка «Открыть в Colab».
  Пример: [Открыть ноутбук 01 в Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Руководство для ведущего** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — порядок проведения на 100 минут, 3 строки и ключевые этапы по раундам, настройки поединков, фразы для доски, что записано иначе, чем в исходных данных.

## Практика анализа данных своими руками (отдельный материал)

Отдельная серия, не связанная с раундами курса: вы **сами запускаете** код практики fintech-data и **читаете результат**.

| Часть | Страница | Код · данные | Описание изображения |
|---|---|---|---|
| #01 · Загрузка 6 открытых финансовых наборов данных | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.ru.html) | [`hands_on/01/`](hands_on/01/) — скопировать Revolution–Revolution6 под именами код A–F, оригиналы, исполняемый ноутбук, данные | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 проходит так: сотрудники лаборатории делятся на две команды (команда дрозофилы: Исследователь-дрозофила · Сия · Хару · X2 / команда АбаБота: АбаБот · Моа · X1 · X3), проводят групповые и индивидуальные выступления, визуальный поединок и консультации, а Доктор судит. В каждом раунде есть: что делает код · сводка данных · результат выполнения · угол суждения ИИ · вопросы для проверки.

## Учтённые замечания

- **Проверка по методике обучения (сначала принцип):** 13 вопросов «Суждение ИИ», разбор чтения обозначений (Σ, e, φ, σ, R² и т. д.), добавлены расчёты вручную — `src/pages/_teaching.py`
- **Аудит персонажей (persona-review):** исправлены ошибки в примерах кода, исправлено наложение подписей на панелях, добавлены работающие ноутбуки Colab и руководство для преподавателя; на телефоне (ширина ≤ 700px) и в режиме экономии трафика 3D-башня загружается только по нажатию кнопки

## Где записано иначе, чем в исходных данных (основное)

| Раунд | Исходные данные | Эта серия |
|---|---|---|
| 5·6·9·10 | Учебные данные с рыбой, вином и окунем | Тот же ход работы на данных fintech-data: банк, страхование, маркетинг |
| 11 | Цены PayPal через yfinance (меняются при каждом запуске) | Цены 2013–2019 из репозитория + добавлено сравнение с «завтра = сегодня» |
| 7 | Пример страховых выплат «точность 77% → 97%» | На тех же данных «никто не обращается» даёт 98,5%, поэтому объяснено через полноту и AUC |
| 7 | Доля ухода клиентов банка 99:1 | Фактически 84:16 (8 500 : 1 627) |
| 3·4·5 | Вопрос, где отмеченный правильный ответ в тесте не совпадает с разбором | Исправлено на промежуточной проверке раунда 8 |
| Номер раунда | Раунды 8–13 конспекта | Раунды 9–14 этой серии (промежуточная проверка на раунде 8) |

Подробности — в блоке «Где записано иначе, чем в исходных данных» внизу каждой страницы. Финансовые раунды (11 и 13) и эксперименты с ценами акций **носят учебный характер и не являются инвестиционной консультацией.**

## Файлы

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Пересобрать

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Добавить изображения обложек

Поместите изображения, полученные от Genspark, в папку `incoming/` в корне репозитория под именами `cover_00.png` … `cover_15.png`, затем:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Источник

- Ан Сансон (2024). Основы анализа финтех-данных, конспекты лекций раундов 1–13, v1.0–1.1 (NCS финтех-анализ данных 2001010802_19v2).
- Учебные данные: fintech-data, Revolution–Revolution6, https://github.com/fintech-data

---

Текст · Ан Сансон ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · генеральный директор M-Robo

Имена, образы и рисунки персонажей (Доктор · ассистент (Хару) · Исследователь-дрозофила · АбаБот · Сия · Моа · X1–X3) принадлежат Ан Сансону (лицу) и не могут использоваться без разрешения. Изображения: набор персонажей (fruitfly-lab-expressions @ 86d04ac, набор персонажей ahnboat_lab_explainer).

---

<a id="vi"></a>

# Cơ sở phân tích dữ liệu fintech — Giải thích phòng nghiên cứu

![Màn hình mục lục Cơ sở phân tích dữ liệu fintech](assets/og_series.jpg)

> Dữ liệu của công ty fintech đến từ đâu, được làm sạch thế nào, dự đoán điều gì và được bảo vệ ra sao?

Chuỗi này dựng lại bản thảo bài giảng 「Cơ sở phân tích dữ liệu fintech」 bài 1~13 thành **trang giải thích phòng nghiên cứu cho người không chuyên**. Có kiểm tra giữa kỳ (bài 8) và tổng kết cuối kỳ (bài 15) xen kẽ, nên **tổng cộng 15 bài**. Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot dẫn dắt; trong các đối đầu, thực tập sinh Sia và Moa làm trọng tài, còn các thành viên X1·X2·X3 chưa công bố ngồi ghế khán giả.

Mọi thí nghiệm, đối đầu và bảng điều khiển đều được tính từ **dữ liệu tài chính công khai thật của [fintech-data](https://github.com/fintech-data)**, đã sao chép vào thư mục `data/` của kho này.

- **Xem ngay:** https://adminmrobo.github.io/fintech_data_analysis/index.vi.html

## Ngôn ngữ

Chuỗi này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tên tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/fintech_data_analysis/index.vi.html) |
<!-- /i18n:langtable -->

## Màn hình đầu — tòa tháp trụ sở Yeouido của FinData Group (3D)

Trụ sở Yeouido của công ty fintech giả định **FinData Group** là **tòa tháp đôi**. Tòa Tây có tầng 1~7 (Phần 1), cánh Đông có tầng 9~14 (Phần 2) và đài quan sát tầng 15, còn **sảnh cầu nối tầng 8** nối hai cánh là nơi kiểm tra giữa kỳ. Mỗi bài tương ứng một phòng ban, mỗi phòng ban một tầng.

| Tầng | Phòng ban | Trang |
|---|---|---|
| 15F (cánh Đông) | Đài quan sát · kiểm tra cuối kỳ | 15 Tổng kết cuối kỳ và câu đố (bài 9~14) |
| 14F | Trung tâm bảo mật thông tin·quản trị dữ liệu | 14 Bảo mật và quản lý chất lượng dữ liệu |
| 13F | Bộ phận robo-advisor | 13 Lập kế hoạch dịch vụ fintech dựa trên dữ liệu |
| 12F | Studio trực quan hóa dữ liệu | 12 Trực quan hóa dữ liệu fintech |
| 11F | Phòng dữ liệu thị trường | 11 Mô hình học sâu và phân tích dữ liệu chuỗi thời gian |
| 10F | Phòng mô hình hóa rủi ro tín dụng | 10 Mô hình hồi quy (2) — logistic·cây quyết định·kỹ thuật đặc trưng |
| 9F | Đội định giá bảo hiểm | 09 Mô hình hồi quy (1) |
| 8F (sảnh cầu nối) | Sảnh kiểm tra giữa kỳ | 08 Tổng kết giữa kỳ và câu đố (bài 1~7) |
| 7F | Phòng kiểm định mô hình | 07 Đánh giá mô hình phân tích dữ liệu |
| 6F | Nhóm phân tích rời bỏ khách hàng | 06 Thực hành phân tích dữ liệu — KNN·SVM·chia tập·chuẩn hóa |
| 5F | Trung tâm tiền xử lý dữ liệu | 05 Mô hình phân loại (1) — Colab và tiền xử lý |
| 4F | Phòng hỗ trợ công cụ phân tích | 04 Hiểu khái niệm phân tích dữ liệu |
| 3F | Phòng kế hoạch dữ liệu | 03 Chuẩn bị phân tích dữ liệu — kế hoạch thu thập |
| 2F | Nhóm thu thập dữ liệu | 02 Kỹ thuật thu thập dữ liệu fintech |
| 1F | Phòng Chiến lược Fintech | 01 Hiểu ngành fintech và dữ liệu fintech |
| L | Sảnh · bàn hướng dẫn | Mục lục |

16 ảnh bìa đều là pixel art 16-bit. Phần 3D được vẽ bằng three.js (CDN jsdelivr). Nếu không tải được, vẫn có thể di chuyển bằng bảng chỉ dẫn bên phải. Thiết lập công ty·chi nhánh chỉ là thiết lập minh họa giả định.

## Cấu trúc và đối đầu

| Trang | Dữ liệu thực hành | Đối đầu | Kết quả |
|---|---|---|---|
| [01](01_fintech_industry.vi.html) | Ngân hàng 10.127 khách | Hành vi 1 cột vs nhân khẩu 16 cột (AUC) | Ruồi giấm |
| [02](02_data_collection.vi.html) | Bảo hiểm 1.338 người · phishing 1.353 website | 600 hồ sơ kiểm tra vs 947 lỗi nhãn (độ nhạy) | Ruồi giấm |
| [03](03_collection_plan.vi.html) | Từ điển khoản vay 78 cột · giá cổ phiếu | Thu thập hằng tháng vs hằng ngày (sai số) | AbaBot |
| [04](04_analysis_concepts.vi.html) | Khách ngân hàng | k=15 chọn theo điểm kiểm tra vs k=1 điểm học 99,8% | Ruồi giấm |
| [05](05_preprocessing.vi.html) | Khách ngân hàng | Giữ danh mục Unknown vs xóa hàng | Hòa |
| [06](06_knn_svm.vi.html) | Khách ngân hàng | SVM có chuẩn hóa vs SVM thô (độ nhạy) | Ruồi giấm |
| [07](07_model_evaluation.vi.html) | Bảo hiểm du lịch 63.326 hồ sơ | Logistic vs "tất cả đều không yêu cầu" | Có điều kiện |
| [08](08_midterm_review.vi.html) | — | Kiểm tra giữa kỳ: 35 câu giáo án · 7 bài toán | — |
| [09](09_regression.vi.html) | Trung tâm thương mại 1.000 người · bảo hiểm | Hồi quy tuyến tính vs KNN (MAE ngoại suy) | Ruồi giấm |
| [10](10_logistic_tree.vi.html) | Khách ngân hàng · bảo hiểm · 6.819 công ty vỡ nợ | 3 đặc trưng gốc vs 6 đặc trưng tạo ra (R²) | AbaBot |
| [11](11_deep_learning_timeseries.vi.html) | Giá cổ phiếu 2013~2019 | "Ngày mai = hôm nay" vs AR(10) (MAE) | Ruồi giấm |
| [12](12_visualization.vi.html) | Bảo hiểm · giá cổ phiếu · chỉ số quốc tế | Trung vị vs trung bình (MAE / RMSE) | Có điều kiện |
| [13](13_robo_advisor.vi.html) | Giá cổ phiếu 2013~2019 | Giữ mua vs giao cắt trung bình động (Amazon / Bitcoin) | Có điều kiện |
| [14](14_security_quality.vi.html) | Bảo hiểm · toàn bộ dữ liệu gốc | Khử định danh ít gộp vs gộp mạnh (số người rủi ro) | AbaBot |
| [15](15_final_review.vi.html) | — | Kiểm tra cuối kỳ: 30 câu giáo án · 6 bài toán | — |

Kết quả đối đầu là Ruồi giấm 6 · AbaBot 3 · có điều kiện 3 · hòa 1, được tách ra để không tạo hiểu lầm rằng "chỉ cần nghi ngờ là thắng".

## Cấu trúc trang của từng bài

Tòa tháp 3D → bìa → phần mở đầu → **Dành cho người mới — trang này trong 3 dòng** → thành viên phòng nghiên cứu → vì sao chọn chủ đề này → các bước ①②③ → **Bảng điều khiển một lượt** → đối đầu → tổng kết → lời kết → chỉ mục tri thức → gói bản thể học·thư mục → chân trang.

Mỗi bước gồm: một điều cần mang theo · vì sao dùng phương pháp này · **Trợ lý không giỏi toán sẽ hỏi thay bạn về công thức** (đơn vị toán ở trường → bảng các mảnh công thức → thử một lần bằng số) · Quy đổi sang đời thường | Trong phân tích dữ liệu · hội thoại trong bước · thí nghiệm · cách giải và giới hạn · khi dùng trong công việc · mã Python gấp lại · câu đố kiểm tra (bước ③ có 1 câu **phán đoán của AI**).

Màn hình đều nền trắng, mỗi trang mở được mà không cần tệp ngoài (chỉ phông chữ và 3D dùng CDN).

## Sổ tay thực hành và hướng dẫn cho giảng viên

- **Sổ Colab theo từng bài** `notebooks/` — 13 sổ (01~07, 09~14). Tính lại các số liệu của thí nghiệm và đối đầu trong trang với cùng dữ liệu và cùng seed (42), có lưu cả kết quả chạy. Hộp 3 dòng tóm tắt và hộp mã của mỗi trang đều có liên kết 「Mở trong Colab」.
  Ví dụ: [Mở sổ 01 trong Colab](https://colab.research.google.com/github/adminmrobo/fintech_data_analysis/blob/main/notebooks/01_fintech_industry.ipynb)
- **Hướng dẫn tiến hành cho giảng viên** [`docs/INSTRUCTOR_GUIDE.md`](docs/INSTRUCTOR_GUIDE.md) — thứ tự tiến hành theo 100 phút, tóm tắt 3 dòng từng bài, ý cốt lõi từng bước, thiết lập đối đầu, câu ghi bảng, chỗ khác dữ liệu gốc.

## Phần thực hành phân tích dữ liệu thật (nội dung độc lập)

Tách biệt với các bài học, đây là chuỗi **tự chạy mã thực hành fintech-data và đọc kết quả**.

| Phần | Trang | Mã·dữ liệu | Chỉ dẫn hình ảnh |
|---|---|---|---|
| #01 · Nạp 6 bộ mã dữ liệu tài chính công khai | [hands_on_01.html](https://adminmrobo.github.io/fintech_data_analysis/hands_on_01.vi.html) | [`hands_on/01/`](hands_on/01/) — sao chép Revolution~Revolution6 theo tên mã A~F, bản gốc·sổ đã chạy·dữ liệu | [`docs/GENSPARK_PROMPTS_hands_on_01.md`](docs/GENSPARK_PROMPTS_hands_on_01.md) |

#01 được tiến hành bằng cách chia thành hai đội (đội Ruồi giấm: Nhà nghiên cứu Ruồi giấm·Sia·Haru·X2 / đội AbaBot: AbaBot·Moa·X1·X3): báo cáo nhóm, báo cáo cá nhân, đối đầu trực quan hóa, tư vấn; Tiến sĩ làm trọng tài. Mỗi vòng có việc mã làm gì · tóm tắt dữ liệu · kết quả chạy · góc phán đoán của AI · câu đố kiểm tra.

## Phản hồi đã áp dụng

- **Rà soát kỹ năng sư phạm (nguyên tắc trước, sư phạm sau):** 13 câu phán đoán của AI, cách đọc ký hiệu (Σ·e·φ·σ·R² v.v.), bổ sung ví dụ tính tay — `src/pages/_teaching.py`
- **Kiểm toán persona (persona-review):** sửa lỗi ví dụ mã, sửa nhãn bảng điều khiển bị chồng lên nhau, thêm sổ Colab chạy được và hướng dẫn giảng viên, trên điện thoại (rộng ≤700px) hoặc chế độ tiết kiệm dữ liệu chỉ tải tòa tháp 3D khi bấm nút

## Chỗ viết khác dữ liệu gốc (các mục chính)

| Bài | Dữ liệu gốc | Chuỗi này |
|---|---|---|
| 5·6·9·10 | Dữ liệu thực hành cá·rượu vang·cá vược | Dữ liệu ngân hàng·bảo hiểm·tiếp thị của fintech-data theo cùng quy trình |
| 11 | Giá PayPal qua yfinance (thay đổi theo thời điểm chạy) | Giá cổ phiếu 2013~2019 trong kho + thêm so sánh với "ngày mai = hôm nay" |
| 7 | Ví dụ yêu cầu bảo hiểm "chính xác 77% → 97%" | Trên cùng dữ liệu, "không ai yêu cầu" đạt 98,5% nên giải thích bằng độ nhạy·AUC |
| 7 | Tỷ lệ rời bỏ ngân hàng 99:1 | Thực tế 84:16 (8,500 : 1,627) |
| 3·4·5 | Câu trong phần làm bài có đáp án đánh dấu khác lời giải | Đã sửa ở kiểm tra giữa kỳ bài 8 |
| Số bài | Bản thảo bài 8~13 | Bài 9~14 của chuỗi này (kiểm tra giữa kỳ ở bài 8) |

Chi tiết có trong mục "Chỗ viết khác dữ liệu gốc" ở chân trang từng trang. Các bài tài chính (11·13) và thí nghiệm giá cổ phiếu **chỉ mang tính giáo dục và không phải tư vấn đầu tư.**

## Tệp

```
index.html, 01_…html ~ 15_…html   목차와 15회차 (08·15는 요약정리 및 퀴즈)
KG_00_registry.json               시리즈 지식 그래프 등록부
data/                             fintech-data 복사본 (data/README.md)
notebooks/                        회차별 Colab 실습 노트북 13개 (실행 결과 포함)
hands_on_01.html, hands_on/01/    실제로 해보는 데이터 분석편 #01 (코드 A~F, 원본·실행판 노트북, 데이터)
assets/og_series.jpg, og/         공유 미리보기 (픽셀아트 표지에서 자동 생성)
assets/thumb_portfolio.webp       포트폴리오 카드 그림 (Genspark 픽셀아트, 원본 docs/portfolio_fintech_1920.png)
docs/COVER_PROMPTS_series.md      표지 16장 그림 지시문 (Genspark용, 작업 순서 포함)
docs/IMG_00_index.md              이미지 제작 명세서
docs/INSTRUCTOR_GUIDE.md          강사용 진행 가이드
src/analysis/compute.py           실제 데이터 계산 (시드 42) → results.json
src/pages/*.py                    페이지 데이터 (_teaching.py: 교수법 스킬 검토 반영)
src/build/                        빌드 도구 (build.py, sims.js, dash.js, tower.*)
```

## Build lại

```bash
# 캐릭터 그림 묶음 sprites.json 은 저장소에 넣지 않았습니다.
# ahnboat_lab_explainer 캐릭터 팩의 sprites_96.js(LAB_PACK)에서 alias·facing·img 를 뽑아 src/build/sprites.json 으로 두세요.
cd src
python3 analysis/compute.py          # data/ → analysis/results.json
python3 build/build.py ..            # 저장소 루트에 16쪽 생성
mkdir -p out/docs && python3 build/make_docs.py   # 그림 지시문 (out/docs → docs/)
node build/check.js ../*.html        # 390·1280px 가로 넘침·콘솔 오류 점검 (Playwright)
python3 build/make_notebooks.py      # Colab 노트북 생성·실행 (nbformat, nbclient, ipykernel 필요)
python3 build/make_guide.py          # docs/INSTRUCTOR_GUIDE.md
python3 hands_on/h01_build.py ..     # 실제로 해보는 데이터 분석편 #01 (hands_on_01.html)
```

### Đưa ảnh bìa vào

Đặt các ảnh nhận từ Genspark vào thư mục `incoming/` ở gốc kho với tên `cover_00.png` ~ `cover_15.png`, rồi:

```bash
cd src
python3 build/add_covers.py          # → build/covers/cover_NN.webp (1600×900, 220KB 이하) + assets/og/ 공유 그림
python3 build/build.py ..            # 표지·목차 썸네일 자동 반영
```

## Nguồn

- Ahn Sangsun (2024). Bản thảo bài giảng Cơ sở phân tích dữ liệu fintech bài 1~13 v1.0~1.1 (NCS Phân tích dữ liệu fintech 2001010802_19v2).
- Dữ liệu thực hành: fintech-data, Revolution~Revolution6, https://github.com/fintech-data

---

Viết bởi Ahn Sangsun ([www.ahnboat.xyz](https://www.ahnboat.xyz)) · Giám đốc M-Robo

Tên, thiết lập và bản quyền hình vẽ của nhân vật (Tiến sĩ · Trợ lý (Haru) · Nhà nghiên cứu Ruồi giấm · AbaBot · Sia · Moa · X1~X3) thuộc về Ahn Sangsun (cá nhân), không được dùng khi chưa có sự đồng ý. Hình: bộ nhân vật (fruitfly-lab-expressions @ 86d04ac, bộ nhân vật ahnboat_lab_explainer).
