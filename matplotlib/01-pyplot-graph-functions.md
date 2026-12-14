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
