# Python 데이터 분석 공부 노트

Pandas · Matplotlib · Tableau 를 처음부터 하나씩 정리한 학습 노트입니다.
함수 하나마다 **기능 → 주요 매개변수 → 실제로 돌려 본 코드 → 결과** 순서로 정리했고,
마지막에는 판다스 내장 그래프와 태블로 시트 구성까지 이어집니다.

- 블로그 원문: <https://syoungstory.tistory.com>
- 코드는 모두 Python 3 + Jupyter Notebook(Anaconda) 환경에서 실행한 그대로입니다.

## 학습 흐름

```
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

## 폴더 구조

```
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
│   └── 06-pandas-builtin-plot.md
├── tableau/
│   ├── 01-tableau-basics.md
│   └── 02-tableau-advanced.md
├── references/
│   └── ai-bigdata-papers.md
└── notebooks/
    ├── numpy_ch01_02.ipynb
    ├── pandas_ch06_08.ipynb
    ├── pandas_ch01_06_lecture_notes.md
    └── images/
        └── merge-img.png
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
pip install pandas matplotlib numpy beautifulsoup4 requests
```

- 한글 그래프 제목: `plt.rc('font', family='Malgun Gothic')` (macOS `AppleGothic`)
- 마이너스 기호 깨짐: `plt.rcParams['axes.unicode_minus'] = False`

---

원문 블로그: <https://syoungstory.tistory.com>
