# 06. 판다스 내장 그래프 도구 활용

> 원문: [판다스 내장 그래프 도구 활용](https://syoungstory.tistory.com/18)

`df.plot()`은 matplotlib을 판다스 문법으로 감싼 도구입니다.
`groupby`나 `pivot_table`의 결과에 바로 `.plot()`을 붙일 수 있어서, **집계 → 시각화**가 한 줄로 끝납니다.
인덱스가 x축, 열 이름이 범례로 자동 매칭되는 규칙만 이해하면 나머지는 쉽습니다.

## 목차

- [기본 규칙](#기본-규칙)
- [`df.plot()` — 선·막대](#dfplot--선막대)
- [`groupby` + `plot()`](#groupby--plot)
- [`pivot_table` + `plot()`](#pivot_table--plot)
- [matplotlib과의 차이](#matplotlib과의-차이)
- [`kind` 정리](#kind-정리)

---

## 기본 규칙

| 요소 | 대응 |
| --- | --- |
| x축 | 데이터프레임의 **인덱스** |
| y축 | **각 열의 값** |
| 범례 | **열 이름** |
| 색상 | 열마다 자동 배정 |

그래서 시각화 전에 `set_index()`로 기준 축을 정해 두는 것이 핵심입니다.

```python
import pandas as pd
import matplotlib.pyplot as plt
```

---

## `df.plot()` — 선·막대

```python
# df.plot() 함수

data = {
    "Year": [2022, 2023, 2024, 2025, 2026],
    "Apple": [450, 320, 580, 890, 710],
    "Banana": [300, 400, 350, 600, 550],
}
df = pd.DataFrame(data)

# 시각화의 기준 축이 될 'Year' 컬럼을 인덱스로 설정
df.set_index("Year", inplace=True)

# 판다스는 인덱스(Year)를 X축으로, 각 컬럼명(Apple, Banana)을 범례로 자동 매칭
df.plot(kind="line", marker="o", figsize=(7, 4))

plt.title("Fruit Sales Trend", fontsize=14, fontweight="bold", pad=15)
plt.ylabel("Sales ($)", labelpad=10)
plt.grid(True, linestyle=":", alpha=0.6)
plt.show()

# 다중 막대 그래프
# 복잡한 위치 계산 없이 컬럼 두 개를 연도별로 나란히 배치
df.plot(kind="bar", color=["skyblue", "lightgreen"], figsize=(7, 4))
plt.title("Fruit Sales Comparison", fontsize=14, fontweight="bold", pad=15)
plt.xlabel("Year", labelpad=10), plt.ylabel("Sales ($)", labelpad=10)

# 판다스로 막대 그래프를 그리면 X축 글자가 누워버리는 현상이 있음
# rotation=0 으로 반듯하게 세운다
plt.xticks(rotation=0)

plt.grid(True, linestyle=":", alpha=0.6)
plt.show()
```

![df.plot(kind="line")으로 그린 과일 판매 추이](images/06-01-df-plot-line.png)

**실행 결과**: `Fruit Sales Trend` — `Year`가 x축, `Apple`·`Banana` 두 열이 범례와 색으로 자동 매칭된 선 그래프. Apple은 2025년 890에서 정점을 찍고, Banana는 2025년 600이 가장 높다.

![df.plot(kind="bar")로 그린 과일 판매 비교](images/06-02-df-plot-bar.png)

**실행 결과**: `Fruit Sales Comparison` — 연도별로 Apple(하늘색)과 Banana(연두색) 막대가 나란히 놓인 다중 막대 그래프. `plt.xticks(rotation=0)`으로 x축 연도가 반듯하게 서 있다.

**포인트**
- `kind="line"`이 기본값. `"bar"`, `"barh"`, `"hist"`, `"box"`, `"pie"`, `"scatter"`, `"area"` 등이 있다.
- `color`에 리스트를 주면 열 순서대로 색이 배정된다.
- `rot=0`을 `df.plot(rot=0)`처럼 직접 넘길 수도 있다.

---

## `groupby` + `plot()`

`groupby`의 결과는 Series 또는 DataFrame이므로 바로 `.plot()`을 붙일 수 있습니다.

- **X축(기준)**: `groupby` 기준이었던 인덱스(그룹명)가 눈금 레이블이 된다
- **Y축(높이)**: 집계 함수(`mean()`, `sum()` 등)를 거친 결과값

```python
# Groupby + Plot
df = pd.DataFrame({
    "class": ["A", "A", "A", "B", "B", "C", "C", "C", "C"],
    "math":  [85, 90, 88, 70, 75, 95, 92, 88, 90],
    "eng":   [80, 85, 82, 78, 74, 90, 88, 85, 87],
    "sci":   [88, 90, 85, 72, 70, 94, 90, 89, 91],
})
print(df)

# 수학 그룹별 평균 -> 세로 막대 그래프
plt.figure(figsize=(6, 4))
df.groupby("class")["math"].mean().plot(kind="bar")

plt.title("Average Math Score by Class", fontsize=12)
plt.xlabel("Class"), plt.ylabel("Score")
plt.xticks(rotation=0)
plt.ylim(0, 100), plt.grid(True, linestyle=":", alpha=0.6)
plt.show()

# 과학 그룹별 평균 -> 라인 플롯
df.groupby("class")["sci"].mean().plot(kind="line", figsize=(6, 4))
plt.title("Average Science Score by Class", fontsize=12)
plt.xlabel("Class"), plt.ylabel("Score")
plt.xticks(rotation=0)
plt.ylim(50, 100), plt.grid(True, linestyle=":", alpha=0.6)
plt.show()

# 다중 과목(수학/영어/과학) 그룹별 평균 -> 다중 막대 그래프
plt.figure(figsize=(8, 5))
df.groupby("class")[["math", "eng", "sci"]].mean().plot(kind="bar")
plt.title("Average Scores Comparison by Class", fontsize=12)
plt.xlabel("Class"), plt.ylabel("Score")
plt.xticks(rotation=0)
plt.ylim(0, 110), plt.grid(True, linestyle=":", alpha=0.6)
plt.legend(loc="upper left")
plt.show()
```

![groupby().mean().plot(kind="bar") — 학급별 수학 평균](images/06-03-groupby-bar-math.png)

**실행 결과**: `Average Math Score by Class` — A 약 88, B 72.5, C 약 91. `groupby("class")["math"].mean()`의 결과가 바로 세로 막대가 됐다.

![groupby().mean().plot(kind="line") — 학급별 과학 평균](images/06-04-groupby-line-sci.png)

**실행 결과**: `Average Science Score by Class` — A 약 88, B 71, C 약 91을 꾀은선으로 이은 그래프. B에서 아래로 꺾였다가 C에서 가장 높아진다.

![groupby().mean().plot(kind="bar") — 세 과목 비교](images/06-05-groupby-bar-multi.png)

**실행 결과**: `Average Scores Comparison by Class` — math(파랑)·eng(주황)·sci(초록) 세 과목 평균을 학급별로 나란히 그린 다중 막대 그래프. 범례가 왼쪽 위에 붙는다.

### 두 개 이상 열로 묶기 + `unstack()`

```python
data = {
    "Class": ["A", "A", "A", "A", "B", "B", "B", "B"],
    "Gender": ["M", "M", "F", "F", "M", "F", "M", "F"],
    "Score": [85, 95, 90, 80, 70, 100, 60, 80],
}
df = pd.DataFrame(data)

# Class별 평균 점수
df.groupby("Class")["Score"].mean().plot(kind="bar", color="skyblue")

plt.title("Average Score by Class", fontsize=13, fontweight="bold")
plt.xlabel("Class"), plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.ylim(0, 100), plt.grid(True, linestyle=":", alpha=0.6)
plt.show()

# Class와 Gender별 평균 점수
# 두 개 이상 컬럼으로 groupby 한 뒤 .unstack() 하면
# 판다스가 다중 막대그래프를 그리기 좋은 형태로 자동 변환해 준다
df.groupby(["Class", "Gender"])["Score"].mean().unstack().plot(
    kind="bar",
    color=["lightcoral", "skyblue"],
    width=0.5,
    figsize=(8, 5),
)

plt.title("Score Comparison by Class & Gender", fontsize=13, fontweight="bold")
plt.xlabel("Class"), plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.ylim(0, 100), plt.grid(True, linestyle=":", alpha=0.6)
plt.show()
```

![Class별 평균 점수 막대그래프](images/06-06-groupby-bar-score.png)

**실행 결과**: `Average Score by Class` — 하늘색 막대 두 개로 학급별 전체 평균 점수를 비교했다. A가 약 88, B가 약 78로 A가 더 높다.

![Class·Gender별 평균 점수 다중 막대그래프](images/06-07-groupby-unstack-bar.png)

**실행 결과**: `Score Comparison by Class & Gender` — `groupby(["Class", "Gender"])["Score"].mean().unstack().plot(kind="bar")`. A는 M(하늘색) 90이 F(분홍색) 85보다 높고, B는 F 90이 M 65보다 높다. 범례 제목은 `Gender`다.

> `unstack()`을 하지 않으면 인덱스가 `(Class, Gender)` 멀티인덱스로 남아 그래프가 엉킨다.
> **두 범주를 나란히 비교하고 싶으면 `.unstack()`** 이라고 기억해 두면 된다.

---

## `pivot_table` + `plot()`

피벗 테이블의 구조가 그래프 구조와 그대로 대응됩니다.

| 피벗 테이블 | 그래프 |
| --- | --- |
| `index` | X축 눈금 레이블 |
| `values` | 막대 높이 / 선 위치 |
| `columns` | 색으로 나뉜 막대·선, 범례 |

```python
# pivot_table + Plot
df = pd.DataFrame({
    "class": ["A", "A", "A", "A", "B", "B", "B", "B", "C", "C", "C", "C"],
    "gender": ["M", "M", "F", "F", "F", "F", "M", "F", "M", "M", "F", "F"],
    "math": [85, 95, 90, 80, 70, 100, 60, 80, 95, 85, 92, 88],
})
print(df), print("=" * 20)

# 1: pivot_table + 다중 막대 그래프
pivot_df = df.pivot_table(
    index="class", columns="gender", values="math", aggfunc="mean"
)
print(pivot_df)

pivot_df.plot(kind="bar", color=["lightcoral", "skyblue"],
              width=0.5, figsize=(7, 4))

plt.title("Average Math Score by Class & Gender", fontsize=13, fontweight="bold")
plt.xlabel("Class"), plt.ylabel("Score")
plt.xticks(rotation=0)
plt.ylim(0, 110), plt.grid(True, linestyle=":", alpha=0.6)
plt.show()

# 2: pivot_table + 선 그래프
pivot_df.plot(kind="line", marker="o", linewidth=2, figsize=(7, 4))

plt.title("Score Trend by Class & Gender", fontsize=13, fontweight="bold")
plt.xlabel("Class"), plt.ylabel("Score")
plt.grid(True, linestyle=":", alpha=0.6)
plt.show()
```

![pivot_table 결과의 다중 막대그래프](images/06-08-pivot-bar.png)

**실행 결과**: `Average Math Score by Class & Gender` — pivot table의 index(class A·B·C)가 x축, columns(gender F·M)가 분홍·하늘색 막대와 범례로 자동 대응된다. A: F 85·M 90, B: F 약 83·M 60, C: F·M 모두 90이다.

![pivot_table 결과의 선 그래프](images/06-09-pivot-line.png)

**실행 결과**: `Score Trend by Class & Gender` — 같은 pivot table을 `kind="line", marker="o"`로 그린 그래프. F(파랑)는 85 → 약 83 → 90으로 완만하고, M(주황)은 A 90에서 B 60까지 떨어졌다가 C 90으로 다시 올라간다.

출력 예시

```text
   class gender  math
0      A      M    85
1      A      M    95
...
====================
gender          F     M
class
A       85.000000  90.0
B       83.333333  60.0
C       90.000000  90.0
```

`pivot_df`에서 **행(A/B/C)이 x축**, **열(F/M)이 색과 범례**로 자동 매칭된 것을 볼 수 있습니다.

---

## matplotlib과의 차이

| 항목 | `df.plot()` | `plt.plot()` |
| --- | --- | --- |
| 데이터 준비 | 표 그대로 | x, y 리스트를 따로 만든다 |
| 범례 | 열 이름 자동 | `label`을 직접 지정 |
| 여러 시리즈 | 열 개수만큼 자동 | `plot()`을 여러 번 호출 |
| 세밀한 제어 | 상대적으로 제한적 | 자유도 높음 |
| 집계 후 그래프 | `groupby().plot()` 한 줄 | 집계 결과를 다시 풀어야 함 |

> 빠르게 형태를 보고 싶을 때는 `df.plot()`, 발표용으로 다듬을 때는 `plt`/`ax`로 세밀하게 조정하는 식으로
> 섞어 쓰는 것이 가장 실용적이다. `df.plot()` 뒤에 `plt.title()` 등으로 덧붙일 수 있다.

---

## `kind` 정리

| `kind` | 그래프 | 쓸 때 |
| --- | --- | --- |
| `"line"` | 꺾은선 (기본) | 시계열 추세 |
| `"bar"` | 세로 막대 | 범주 비교 |
| `"barh"` | 가로 막대 | 범주가 많거나 이름이 길 때 |
| `"hist"` | 히스토그램 | 분포 |
| `"box"` | 상자 그림 | 그룹별 분포 비교 |
| `"pie"` | 파이 | 비율 (y 열 하나만) |
| `"scatter"` | 산점도 | 두 열의 관계 (`x=`, `y=` 지정) |
| `"area"` | 영역 | 누적 추세 |
| `"kde"` | 커널밀도 | 분포 곡선 (scipy 필요) |

```python
df.plot(kind="scatter", x="math", y="eng", figsize=(6, 5))
df.plot(kind="box", figsize=(8, 5))
df.plot(kind="hist", bins=20)
```
