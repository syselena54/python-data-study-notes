# Python 데이터 분석 노트 · 실무 템플릿

Pandas · Matplotlib · Tableau 를 처음부터 하나씩 정리한 **학습 노트**와,
회사에서 반복해서 쓰는 분석 절차를 코드로 굳혀 둔 **실무 템플릿**을 함께 모은 저장소입니다.

- **학습 노트** (`pandas/`, `matplotlib/`, `tableau/`, `notebooks/`) — 함수 하나마다
  **기능 → 주요 매개변수 → 실제로 돌려 본 코드 → 결과** 순서로 정리했습니다.
- **실무 템플릿** ([`practical-templates/`](practical-templates/)) — EDA·품질 점검, RFM·코호트 리텐션,
  A/B 테스트 검정, 시계열 KPI 이상탐지, 실무 SQL 패턴. 샘플 데이터로 **실행한 결과·그래프까지** 포함되어 있습니다.

- 블로그 원문: <https://syoungstory.tistory.com>
- 학습 노트의 코드는 Python 3 + Jupyter Notebook(Anaconda) 환경에서 실행한 그대로입니다.
- 실무 템플릿은 Python 3.12 · pandas 3.1 · NumPy 2.5 · matplotlib 3.11 · SciPy 1.18 에서 실행 검증했습니다.

## 학습 흐름

```text
CSV 읽기 → 데이터 확인(head/info/describe) → 정제(drop/dropna/fillna) → 그룹화(groupby)
        → 통계 요약 → 시각화(matplotlib / pandas.plot) → 대시보드(Tableau)
```

## 목차

### 🐼 pandas

| # | 노트 | 다루는 함수 · 주제 | 원문 |
| --- | --- | --- | --- |
| 01 | [CSV 파일과 데이터프레임 다루기](pandas/01-csv-and-dataframe.md) | `read_csv()`, `head()`, `tail()`, `to_csv()` | [원문](https://syoungstory.tistory.com/8) |
| 02 | [웹 스크래핑에 쓰는 함수들](pandas/02-web-scraping-functions.md) | `loc`, `BeautifulSoup.find/find_all/get_text`, `apply`, `merge` | [원문](https://syoungstory.tistory.com/10) |
| 03 | [파이썬으로 API 사용하기](pandas/03-api-json-xml.md) | `json.dumps/loads`, `read_json`, `ElementTree`, `requests.get` | [원문](https://syoungstory.tistory.com/9) |
| 04 | [불필요한 데이터 삭제하기](pandas/04-drop-unnecessary-data.md) | `drop`, `dropna`, `duplicated`, `groupby`, `sum`, `set_index`, `reset_index`, `update`, `equals` | [원문](https://syoungstory.tistory.com/11) |
| 05 | [잘못된 데이터 수정하기](pandas/05-fix-bad-data.md) | `info`, `isna`, `astype`, `fillna`, `replace`, `str.contains`, `gt` | [원문](https://syoungstory.tistory.com/12) |
| 06 | [통계로 요약하기](pandas/06-statistics-summary.md) | `describe`, `mean`, `median`, `quantile`, `var`, `std`, `mode` (+ NumPy 비교) | [원문](https://syoungstory.tistory.com/13) |

### 📊 matplotlib

| # | 노트 | 다루는 함수 · 주제 | 원문 |
| --- | --- | --- | --- |
| 01 | [pyplot 그래프 함수 유형별 정리](matplotlib/01-pyplot-graph-functions.md) | `plot`, `scatter`, `bar`, `hist`, `pie`, `boxplot`, `fill_between`, `subplot` | [원문](https://syoungstory.tistory.com/3) |
| 02 | [분포 요약하기](matplotlib/02-distribution-plots.md) | `scatter`, `hist`, `boxplot`, `xscale/yscale`, `random.seed/randn` | [원문](https://syoungstory.tistory.com/14) |
| 03 | [맷플롯립 기본 요소 알아보기](matplotlib/03-figure-elements.md) | `figure`, `subplots`, `set_xscale`, `set_title`, `set_xlabel/ylabel` | [원문](https://syoungstory.tistory.com/15) |
| 04 | [선 그래프와 막대 그래프 그리기](matplotlib/04-line-and-bar-charts.md) | `plot`, `title`, `xticks`, `annotate`, `bar/barh`, `imread/imshow`, `savefig` | [원문](https://syoungstory.tistory.com/16) |
| 05 | [Matplotlib 실전 정리](matplotlib/05-matplotlib-cookbook.md) | `plot`/`bar`/`barh`/`subplot`/`scatter`/`hist`/`boxplot`/`pie` 실습 코드 | [원문](https://syoungstory.tistory.com/17) |
| 06 | [판다스 내장 그래프 도구 활용](matplotlib/06-pandas-builtin-plot.md) | `df.plot`, `groupby().plot()`, `pivot_table().plot()` | [원문](https://syoungstory.tistory.com/18) |

> 01·05·06 노트의 실행 결과 그래프 **28장**은 `matplotlib/images/` 에 정리해 두었고, 각 코드 아래에 바로 넣어 두었습니다.

### 📈 Tableau

| # | 노트 | 다루는 차트 | 원문 |
| --- | --- | --- | --- |
| 01 | [태블로 기본 차트](tableau/01-tableau-basics.md) | 막대 · 라인 · 파이 · 도넛 · 분산형 · 트리맵 · 하이라이트 테이블 · 영역 · 누적 막대 · 간트 · 이중 축 | [원문](https://syoungstory.tistory.com/19) |
| 02 | [태블로 심화](tableau/02-tableau-advanced.md) | 결합된 축 · 워드 클라우드 · 캘린더 · 총계 · 지도 · 밀도 맵 · 이중 축 맵 · 그룹 · 집합 · 박스 플롯 | [원문](https://syoungstory.tistory.com/20) |

### 📚 참고

| # | 노트 | 원문 |
| --- | --- | --- |
| 01 | [AI와 빅데이터를 결합한 국내외 논문 정리](references/ai-bigdata-papers.md) | [원문](https://syoungstory.tistory.com/21) |

### 📓 주피터 노트북

수업 시간에 직접 돌려 본 실습 파일입니다. 노트북으로 열어 셀을 하나씩 실행해 보세요.

| 파일 | 내용 | 규모 |
| --- | --- | --- |
| [numpy_ch01_02.ipynb](notebooks/numpy_ch01_02.ipynb) | **NumPy 1~2장** — 리스트 vs 넘파이, 배열 생성·속성·자료형·연산, 벡터화 연산과 ufunc | 43개 셀 (코드 41) |
| [pandas_ch06_08.ipynb](notebooks/pandas_ch06_08.ipynb) | **Pandas 6~8장** — 데이터 값 변환(`map`·`replace`·`apply`·`applymap`), 정렬(`sort_values`·`sort_index`), 병합(`concat`·`merge`·`join`) | 49개 셀 (코드 44) |
| [pandas_ch01_06_lecture_notes.md](notebooks/pandas_ch01_06_lecture_notes.md) | **판다스 강의노트 텍스트 정리본** — Series·DataFrame부터 결측치·값 변환·정렬·병합·그룹화·피벗 테이블까지 (1~11장) | 마크다운 1편 |

- 병합(merge) 방식 그림: [notebooks/images/merge-img.png](notebooks/images/merge-img.png) — `pandas_ch06_08.ipynb`의 8.2절에서 상대경로로 불러옵니다.
- 위 노트북은 `first-repository2` 저장소에 있던, 여러 파일이 한 덩어리로 붙어 열리지 않던 `cc` 파일에서 원래 내용 그대로 복구한 것입니다.
- 노트북에 남아 있는 `ValueError`·`TypeError` 출력은 **오류가 아니라 수업 자료입니다.**
  "리스트와 넘파이는 왜 다른가"를 보여 주려고 일부러 실행해 본 셀입니다.

### 🧰 실무 분석 템플릿

학교에서 배운 함수를 **회사에서 쓰는 절차**로 바꿔 놓은 폴더입니다.
모두 가상의 이커머스 데이터(고정 시드로 생성)로 실제 실행해 결과·그래프를 저장해 두었습니다.

| # | 파일 | 답하는 질문 | 핵심 기법 |
| --- | --- | --- | --- |
| 01 | [EDA · 데이터 품질 점검](practical-templates/01_eda_data_quality_pipeline.py) | "이 데이터를 믿고 써도 되나?" | 결측·중복·이상치(IQR·Z-score)·표기 불일치 자동 점검, 메모리 최적화 로딩, 품질 게이트 |
| 02 | [RFM 세그멘테이션 · 코호트 리텐션](practical-templates/02_rfm_cohort_retention.ipynb) | "누가 좋은 고객이고, 우리는 고객을 붙잡고 있나?" | 5분위 RFM 점수와 세그먼트, 월별 코호트 리텐션 히트맵 |
| 03 | [A/B 테스트 통계 검정](practical-templates/03_ab_test_statistical_test.ipynb) | "새 안이 정말 나은가?" | 두 비율 Z-검정·카이제곱, Welch t-test·Mann-Whitney, 신뢰구간·효과 크기, 표본 크기·검정력, SRM |
| 04 | [시계열 KPI · 이상탐지](practical-templates/04_timeseries_kpi_anomaly.ipynb) | "지난달보다 나아졌나? 오늘 숫자가 이상한가?" | MoM·YoY, 이동평균, 고전 분해(추세·요일 계절성·잔차), 잔차 Z-score·이동 MAD |
| 05 | [실무 SQL 분석 패턴](practical-templates/05_sql_analytics_patterns.sql) | "같은 지표를 DB에서 뽑으려면?" | 퍼널 전환율, WoW·이동평균, 코호트, RFM(NTILE), 중복 제거(ROW_NUMBER), 세션 나누기, 재구매 간격 |

```bash
cd practical-templates
pip install -r requirements.txt
python data/make_sample_data.py        # 샘플 데이터 생성 (seed=42, 재현 가능)
python 01_eda_data_quality_pipeline.py # 01 실행
jupyter lab 02_rfm_cohort_retention.ipynb
python data/build_sqlite.py --run 05_sql_analytics_patterns.sql   # 05 SQL 실행 검증
```

자세한 설명은 [`practical-templates/README.md`](practical-templates/README.md) 에 있습니다.

## 폴더 구조

```text
python-data-study-notes/
├── README.md
├── pandas/
│   ├── 01-csv-and-dataframe.md
│   ├── 02-web-scraping-functions.md
│   ├── 03-api-json-xml.md
│   ├── 04-drop-unnecessary-data.md
│   ├── 05-fix-bad-data.md
│   └── 06-statistics-summary.md
├── matplotlib/
│   ├── 01-pyplot-graph-functions.md
│   ├── 02-distribution-plots.md
│   ├── 03-figure-elements.md
│   ├── 04-line-and-bar-charts.md
│   ├── 05-matplotlib-cookbook.md
│   ├── 06-pandas-builtin-plot.md
│   └── images/                     # 노트 01·05·06 실행 결과 그래프 28장
├── tableau/
│   ├── 01-tableau-basics.md
│   ├── 02-tableau-advanced.md
│   └── images/                     # 태블로 차트 스크린샷 32장
├── references/
│   └── ai-bigdata-papers.md
├── notebooks/
│   ├── numpy_ch01_02.ipynb
│   ├── pandas_ch06_08.ipynb
│   ├── pandas_ch01_06_lecture_notes.md
│   └── images/
│       └── merge-img.png
└── practical-templates/
    ├── README.md
    ├── requirements.txt
    ├── 01_eda_data_quality_pipeline.py
    ├── 02_rfm_cohort_retention.ipynb
    ├── 03_ab_test_statistical_test.ipynb
    ├── 04_timeseries_kpi_anomaly.ipynb
    ├── 05_sql_analytics_patterns.sql
    └── data/
        ├── make_sample_data.py       # 샘플 데이터 생성기 (seed=42)
        └── build_sqlite.py           # CSV → SQLite 적재 + SQL 실행 검증
```

## 자주 쓰는 흐름 한눈에

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv", encoding="cp949", index_col=0, low_memory=False)
df.head()        # 앞 5행
df.info()        # 열·타입·결측 확인
df.describe()    # 기술통계
df.isna().sum()  # 결측 개수

df = df.dropna(subset=["매출"])          # 결측 행 삭제
df["단가"] = df["단가"].astype(int)      # 타입 변환
df = df.drop(columns=["비고"])           # 불필요한 열 삭제

summary = df.groupby("지역")["매출"].mean()
summary.plot(kind="bar", rot=0)
plt.show()

df.to_csv("result.csv", index=False, encoding="utf-8-sig")
```

## 환경

```bash
# 학습 노트 (pandas/ · matplotlib/ · tableau/)
pip install pandas matplotlib numpy beautifulsoup4 requests

# 실무 템플릿 (practical-templates/)
cd practical-templates && pip install -r requirements.txt
```

- 한글 그래프 제목: `plt.rc('font', family='Malgun Gothic')` (macOS `AppleGothic`)
- 마이너스 기호 깨짐: `plt.rcParams['axes.unicode_minus'] = False`

### pandas 버전 차이 (학습 노트를 다시 실행할 때)

수업 자료는 pandas 1.x·2.x 기준으로 작성되어, 최신 pandas(3.x)에서 그대로 실행하면 몇 가지가 달라집니다.
**노트 내용은 그대로 두고**, 실행할 때만 아래처럼 바꿔 쓰면 됩니다.

| 학습 노트의 코드 | 최신 pandas | 대신 쓸 것 |
| --- | --- | --- |
| `df.applymap(func)` | 제거됨(3.0) | `df.map(func)` |
| `df.append(other)` | 제거됨(2.0) | `pd.concat([df, other])` |
| 범주형으로 `df.groupby(col)` | FutureWarning | `df.groupby(col, observed=True)` |
| `df.fillna(method='ffill')` | 사용 중단 | `df.ffill()` |

## 이 저장소를 읽는 순서

1. **처음 배우는 사람** — `pandas/01` → `pandas/06` → `matplotlib/01` → `matplotlib/06`
2. **수업 실습 파일을 열어 보고 싶다면** — `notebooks/numpy_ch01_02.ipynb`, `notebooks/pandas_ch06_08.ipynb`
3. **포트폴리오·면접 준비** — `practical-templates/` 를 01 → 04 → 02 → 03 → 05 순서로
   (품질 점검 → KPI 모니터링 → 고객 분석 → 실험 검정 → SQL)

---

원문 블로그: <https://syoungstory.tistory.com>
