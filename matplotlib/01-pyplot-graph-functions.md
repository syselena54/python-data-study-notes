# 01. pyplot 그래프 함수 유형별 정리

> 원문: [matplotlib.pyplot에서 자주 쓰이는 그래프 관련 함수들 유형별 정리](https://syoungstory.tistory.com/3)

"어떤 질문을 하느냐"에 따라 그래프 종류가 달라집니다.
추세는 선, 상관관계는 산점도, 항목 비교는 막대, 분포는 히스토그램·상자 그림, 비율은 파이 차트.
자주 쓰는 `matplotlib.pyplot` 함수를 유형별로 정리했습니다.

## 목차

- [기본 선 그래프](#기본-선-그래프)
- [산점도](#산점도)
- [막대 그래프](#막대-그래프)
- [히스토그램](#히스토그램)
- [파이 차트](#파이-차트)
- [박스 플롯](#박스-플롯)
- [영역 그래프](#영역-그래프)
- [여러 그래프 그리기](#여러-그래프-그리기)
- [한눈에 정리](#한눈에-정리)

---

## 기본 선 그래프

### `plt.plot()`

가장 기본적인 선 그래프. 시간 변화와 추세를 볼 때 좋다.

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 25, 30]

plt.plot(x, y)
plt.title("Line Graph")
plt.show()
```

![plt.plot()으로 그린 기본 선 그래프](images/01-01-line-graph.png)

**실행 결과**: `Line Graph` — (1, 10)에서 출발해 (4, 30)까지 오른쪽 위로 올라가는 선 그래프. 시간에 따른 변화나 추세를 볼 때 쓰는 가장 기본 형태다.

> `plt.plot([10, 20, 30, 40])`처럼 리스트 하나만 주면 y 값으로 쓰이고, x 축은 0부터 1씩 자동으로 채워진다.

---

## 산점도

### `plt.scatter()`

점으로 표현하는 그래프. 두 변수 간 상관관계를 확인할 때 쓴다.

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 1, 8, 7]

plt.scatter(x, y)
plt.title("Scatter Plot")
plt.show()
```

![plt.scatter()로 그린 산점도](images/01-02-scatter-plot.png)

**실행 결과**: `Scatter Plot` — (1, 2), (2, 4), (3, 1), (4, 8), (5, 7) 다섯 점이 찍힌 산점도. 점 사이를 선으로 잇지 않아 두 변수의 관계만 드러난다.

---

## 막대 그래프

### `plt.bar()` / `plt.barh()`

항목을 비교할 때 좋다. `bar()`는 세로, `barh()`는 가로.

```python
import matplotlib.pyplot as plt

subjects = ["Math", "English", "Science"]
scores = [90, 85, 95]

plt.bar(subjects, scores)
plt.title("Bar Chart")
plt.show()

plt.barh(subjects, scores)
plt.show()
```

![plt.bar()로 그린 세로 막대그래프](images/01-03-bar-chart.png)

**실행 결과**: `Bar Chart` — Math 90, English 85, Science 95 세 과목을 세로 막대로 비교했다. 가장 낮은 English가 가운데에 서 있다.

![plt.barh()로 그린 가로 막대그래프](images/01-04-barh-chart.png)

**실행 결과**: 같은 점수를 `plt.barh()`로 그리면 항목 이름(Math·English·Science)이 세로축에 놓이고 막대가 오른쪽으로 뻗는다.

> 두 번째 값(높이)의 개수는 첫 번째 값(위치)의 개수와 같아야 한다.

---

## 히스토그램

### `plt.hist()`

정규분포·빈도를 확인할 때 사용한다. `bins`는 구간 개수다.

```python
import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(100)

plt.hist(data, bins=10)
plt.title("Histogram")
plt.show()
```

![plt.hist()로 그린 히스토그램](images/01-05-histogram.png)

**실행 결과**: `Histogram` — `np.random.randn(100)` 난수 100개를 10개 구간으로 나눈 히스토그램. 0 근처(–0.5~0) 막대가 30으로 가장 높고 좌우로 갈수록 낮아진다.

---

## 파이 차트

### `plt.pie()`

비율을 비교할 때 쓴다.

```python
import matplotlib.pyplot as plt

sizes = [40, 35, 25]
labels = ["A", "B", "C"]

plt.pie(sizes, labels=labels)
plt.title("Pie Chart")
plt.show()
```

![plt.pie()로 그린 파이 차트](images/01-06-pie-chart.png)

**실행 결과**: `Pie Chart` — A 40, B 35, C 25의 비율이 파랑(A)·주황(B)·초록(C) 세 조각으로 나뉜 파이 차트.

```python
# 원이 찌그러질 때
plt.axis("equal")
plt.pie(sizes, labels=labels, autopct="%.1f%%")
```

---

## 박스 플롯

### `plt.boxplot()`

중앙값, 사분위수, 이상치를 한 번에 확인한다.

```python
import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(100)

plt.boxplot(data)
plt.title("Box Plot")
plt.show()
```

![plt.boxplot()로 그린 상자그림](images/01-07-boxplot.png)

**실행 결과**: `Box Plot` — 표준정규분포 난수 100개의 상자그림. 가운데 주황색 선이 중앙값이고, 아래쪽에 찍힌 동그라미 두 개는 이상치다.

```python
# 두 그룹을 나란히 비교
plt.boxplot([group_a, group_b], labels=["A", "B"])

# 이상치 점 숨기기
plt.boxplot(data, showfliers=False)
```

---

## 영역 그래프

### `plt.fill_between()`

선 아래를 채워 누적량을 표현한다.

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [3, 5, 2, 6]

plt.fill_between(x, y)
plt.show()
```

![plt.fill_between()으로 그린 영역 그래프](images/01-08-fill-between.png)

**실행 결과**: `plt.fill_between(x, y)` — (1, 3) → (2, 5) → (3, 2) → (4, 6)의 선 아래를 0 기준선까지 채운 영역 그래프. 제목과 축 이름은 따로 붙이지 않았다.

```python
# 두 선 사이 채우기
plt.fill_between(x, low, high, alpha=0.3)
```

---

## 여러 그래프 그리기

한 화면에 여러 그래프를 배치한다. `(행, 열, 순번)` 순서다.

```python
import matplotlib.pyplot as plt

plt.subplot(1, 2, 1)
plt.plot([1, 2, 3], [1, 4, 9])

plt.subplot(1, 2, 2)
plt.bar(["A", "B", "C"], [3, 7, 5])

plt.show()
```

![plt.subplot()으로 나란히 그린 두 그래프](images/01-09-subplot.png)

**실행 결과**: 왼쪽(`subplot(1, 2, 1)`)은 `[1, 2, 3] → [1, 4, 9]` 선 그래프, 오른쪽(`subplot(1, 2, 2)`)은 A·B·C 막대그래프(3, 7, 5)다. 한 화면에 두 그래프가 나란히 배치된다.

> `subplot`은 순서대로 칸을 채우는 방식이고, `plt.subplots()`는 `fig, axes = ...`로 한 번에 받아
> `axes[0].plot(...)`처럼 쓰는 방식이다. 칸이 많으면 `subplots()`가 편하다.

---

## 한눈에 정리

### 그래프 종류

| 함수 | 그래프 | 주 용도 |
| --- | --- | --- |
| `plot` | 선 그래프 | 추세 |
| `scatter` | 산점도 | 상관관계 |
| `bar` | 막대 | 항목 비교 |
| `hist` | 히스토그램 | 분포 |
| `pie` | 파이 | 비율 |
| `boxplot` | 박스플롯 | 통계 요약 |
| `fill_between` | 영역 | 누적 |
| `subplot` | 다중 그래프 | 비교 |

### 꾸미기 함수

| 함수 | 역할 |
| --- | --- |
| `plt.title()` | 제목 |
| `plt.xlabel()` | x축 이름 |
| `plt.ylabel()` | y축 이름 |
| `plt.legend()` | 범례 |
| `plt.grid()` | 격자 |
| `plt.xlim()` | x축 범위 |
| `plt.ylim()` | y축 범위 |
| `plt.xticks()` | x축 눈금·레이블 |
| `plt.colorbar()` | 컬러바 |

### 한글 폰트 설정

```python
import matplotlib.pyplot as plt

plt.rc("font", family="Malgun Gothic")       # Windows. macOS: AppleGothic
plt.rcParams["axes.unicode_minus"] = False   # 마이너스 기호 깨짐 방지
```

전체 pyplot 함수 목록: <https://matplotlib.org/stable/api/pyplot_summary.html>
