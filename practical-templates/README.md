# 📦 실무 데이터 분석 템플릿 (practical-templates)

학교 수업에서 배운 함수를 정리한 노트(`pandas/`, `matplotlib/`)와 달리, **회사에서 반복해서 쓰는
분석 절차를 코드로 굳혀 둔 폴더**입니다. "데이터를 받았다 → 무엇부터 하지?"의 답을
노트북·스크립트로 만들어 두었고, **모두 샘플 데이터로 실제 실행해 출력·그래프까지 확인**했습니다.

- 분석은 **가상의 이커머스 데이터**(주문·퍼널 이벤트·일별 KPI·A/B 테스트)로 진행합니다.
  회사 데이터를 쓸 수 없으니, 스키마만 같으면 그대로 갈아 끼울 수 있게 만들었습니다.
- 샘플 데이터는 **고정 시드(seed=42)** 로 생성되어 **언제 다시 실행해도 같은 수치**가 나옵니다.

## 목차

| # | 파일 | 답하는 질문 | 핵심 기법 |
| --- | --- | --- | --- |
| 01 | [`01_eda_data_quality_pipeline.py`](01_eda_data_quality_pipeline.py) | "이 데이터를 믿고 써도 되나?" | 메모리 최적화 로딩, 결측·중복·이상치(IQR·Z-score)·표기 불일치 자동 점검, 품질 게이트 |
| 02 | [`02_rfm_cohort_retention.ipynb`](02_rfm_cohort_retention.ipynb) | "누가 좋은 고객이고, 우리는 고객을 붙잡고 있나?" | RFM 5분위 세그먼트, 월별 코호트 리텐션 매트릭스·히트맵 |
| 03 | [`03_ab_test_statistical_test.ipynb`](03_ab_test_statistical_test.ipynb) | "새 안이 정말 나은가?" | 두 비율 Z-검정·카이제곱, Welch t-test·Mann-Whitney, 신뢰구간, Cohen's d, 표본 크기·검정력, SRM 점검 |
| 04 | [`04_timeseries_kpi_anomaly.ipynb`](04_timeseries_kpi_anomaly.ipynb) | "지난달보다 나아졌나? 오늘 숫자가 이상한가?" | 일/주/월 리샘플링, MoM·YoY, 이동평균, 고전 분해(추세·요일 계절성·잔차), 잔차 Z-score·이동 MAD 이상탐지 |
| 05 | [`05_sql_analytics_patterns.sql`](05_sql_analytics_patterns.sql) | "같은 지표를 DB에서 뽑으려면?" | 퍼널 전환율, 단계별 소요 시간, WoW·이동평균, MoM·YoY, 코호트 리텐션, RFM(NTILE), 중복 제거(ROW_NUMBER), 세션 나누기(gaps and islands), 재구매 간격(LAG) |

노트북 3개는 **결과·그래프가 저장된 상태**로 올려 두었습니다. GitHub 화면에서 바로 보이지만,
직접 돌려 보려면 아래 실행 방법을 따라가세요.

## 실행 방법

```bash
cd practical-templates
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 1) 샘플 데이터 생성 (data/ 폴더에 CSV 4개)
python data/make_sample_data.py

# 2) 01 — 품질 점검 스크립트
python 01_eda_data_quality_pipeline.py

# 3) 02~04 — 노트북 (Jupyter 를 열어 셀 실행)
jupyter lab 02_rfm_cohort_retention.ipynb
# 또는 커맨드라인에서 일괄 실행 (출력까지 다시 만들기)
jupyter nbconvert --to notebook --execute --inplace 02_rfm_cohort_retention.ipynb

# 4) 05 — SQL을 SQLite 에서 실제로 실행해 보기
python data/build_sqlite.py
python data/build_sqlite.py --run 05_sql_analytics_patterns.sql
```

`python 01_eda_data_quality_pipeline.py --path 내파일.csv --key 주문번호` 처럼 **내 데이터에 바로**
돌려 볼 수 있습니다. 점검 항목과 경고 기준(결측률 5%·중복률 1%·이상치 2%)은 파일 상단
`QUALITY_RULES` 에서 팀 기준으로 바꾸면 됩니다.

## 샘플 데이터

| 파일 | 내용 | 규모 | 쓰는 템플릿 |
| --- | --- | --- | --- |
| `data/orders.csv` | 주문 (고객·날짜·카테고리·채널·수량·단가·할인·금액·상태) | 약 6,000건 / 고객 1,200명 | 01, 02, 05 |
| `data/events.csv` | 퍼널 이벤트 (view → add_to_cart → checkout_start → purchase) | 약 4,500건 / 세션 2,000 | 05 |
| `data/daily_kpi.csv` | 일별 방문자·가입·주문·매출·광고비 | 731일 (2년) | 04 |
| `data/ab_test.csv` | A/B 테스트 사용자 단위 결과 (전환·매출·체류시간) | 40,000명 | 03 |

`orders.csv` 에는 실무에서 흔한 문제를 **일부러** 넣어 두었습니다 — 결측(채널 3%, 할인율 2%),
중복 주문 20건, `' 패션 '`·`digital` 같은 표기 불일치, 수량 999·금액 자릿수 오류.
01번이 이걸 잡아내고, 02번이 정제 규칙을 코드로 남기는 흐름입니다.

## 검증 환경

이 폴더의 코드는 아래 환경에서 **전부 실행해 오류가 없음을 확인**했습니다.

| 항목 | 버전 |
| --- | --- |
| Python | 3.12 |
| pandas | 3.1 |
| NumPy | 2.5 |
| matplotlib | 3.11 |
| SciPy | 1.18 |

- pandas 2.x 에서도 동작하도록 **제거된 API(`DataFrame.append`, `applymap`)를 쓰지 않았습니다.**
- 한글 폰트는 노트북이 `Malgun Gothic` → `AppleGothic` → `NanumGothic` → `Noto Sans CJK KR`
  순서로 자동 선택합니다. (스크립트에서 `plt.rc('font', family='Malgun Gothic')` 한 줄로 끝내면
  macOS·리눅스에서 글자가 깨집니다.)
- SQL 은 SQLite 기준으로 실행 검증했고, PostgreSQL·BigQuery·MySQL 에서 달라지는 부분
  (월 자르기, 일수 차이)은 파일 맨 위 주석에 표로 정리했습니다.

## 읽는 순서 (포트폴리오로 보여줄 때)

1. **01** — "데이터를 받으면 먼저 품질을 본다"는 태도를 보여 줍니다.
2. **04** — KPI 모니터링·이상탐지는 어떤 회사에서도 수요가 있습니다.
3. **02** — RFM·코호트는 이커머스·구독 서비스 면접에서 거의 반드시 나옵니다.
4. **03** — "p-value만 보지 않고 효과 크기·신뢰구간으로 판단한다"는 문장이 가장 강한 신호입니다.
5. **05** — SQLD 실기 감각과 실무 쿼리 패턴을 함께 보여 줍니다.

## 주의

- 모든 데이터는 **난수로 만든 가상 데이터**입니다. 실제 회사·사람과 관계가 없습니다.
- 02~04 노트북의 수치는 샘플 데이터 기준이므로, 실제 데이터에 적용하면 달라집니다.
  **코드의 판단 기준(세그먼트 규칙, 이상탐지 임계값)을 그대로 복사하지 말고 도메인에 맞게 조정**하세요.

---

원문 블로그: <https://syoungstory.tistory.com>
