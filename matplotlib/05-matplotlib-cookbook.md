# 05. Matplotlib 실전 정리

> 원문: [Matplotlib](https://syoungstory.tistory.com/17)

함수 설명을 한 번 훑었다면, 이제 **완성된 그래프 코드**를 통째로 익히는 단계입니다.
여기 있는 코드는 모두 그대로 실행되는 예제이고, 옵션만 바꿔 쓰면 실무 그래프가 됩니다.

## 목차

- [공통 준비](#공통-준비)
- [선 그래프](#선-그래프)
- [세로·가로 막대 그래프](#세로가로-막대-그래프)
- [서브플롯으로 나란히 그리기](#서브플롯으로-나란히-그리기)
- [산점도 · 버블 차트](#산점도--버블-차트)
- [히스토그램](#히스토그램)
- [상자 그림](#상자-그림)
- [파이 차트](#파이-차트)

---

## 공통 준비

```python
import matplotlib.pyplot as plt

plt.rc("font", family="Malgun Gothic")        # 한글 폰트 (macOS: AppleGothic)
plt.rcParams["axes.unicode_minus"] = False    # 마이너스 기호 깨짐 방지
```

자주 쓰는 옵션 정리

| 옵션 | 의미 |
| --- | --- |
| `figsize` | 도화지 크기 (인치) |
| `linewidth` / `lw` | 선 두께 |
| `markersize` / `ms` | 마커 크기 |
| `markerfacecolor` / `mfc` | 마커 내부 색 |
| `markeredgewidth` / `mew` | 마커 테두리 두께 |
| `pad` | 제목과 그래프 사이 여백 |
| `labelpad` | 축 이름과 눈금 사이 여백 |
| `xlim` / `ylim` | 축 범위 고정 |
| `grid(True, linestyle=':', alpha=0.6)` | 점선 격자 |
| `tight_layout()` | 요소 간 여백 자동 최적화 |
| `suptitle()` | 서브플롯 전체 제목 |

---

## 선 그래프

```python
# plt.plot() 함수

years = [2021, 2022, 2023, 2024, 2025, 2026]  # x축
revenue = [120, 145, 130, 185, 210, 260]      # y축

plt.figure(figsize=(8, 5))

# 단축 기호(format_string) + 상세 인자(kwargs) 혼합
# 'o-'는 원형 마커(o)와 실선(-)을 한 번에 지정하는 format_string
plt.plot(years, revenue, "o-",
         color="#0EA5E6",
         linewidth=2.5,
         markersize=8,
         markerfacecolor="white",
         markeredgewidth=2,
         label="revenue")

# pad=15: 제목과 그래프가 실제로 그려지는 영역 사이의 세로 여백
plt.title("2021-2026 Reports", fontsize=15, fontweight="bold", pad=15)
# labelpad: 축 이름과 축 눈금 사이의 여백
plt.xlabel("Year", fontsize=12, labelpad=10)
plt.ylabel("Revenue", fontsize=12, labelpad=10)
plt.ylim(100, 300)                          # Y축 범위 고정
plt.grid(True, linestyle=":", alpha=0.6)    # 격자
plt.legend(loc="upper left", fontsize=12)   # 범례
plt.tight_layout()
plt.show()
```

![plt.plot()으로 그린 매출 선 그래프](images/05-01-line-graph.png)

**실행 결과**: `2021-2026 Reports` — 2021년 120에서 2026년 260까지, 2023년(130)에 잠깐 내려갔다가 다시 오르는 매출 추이. 원형 마커(`'o-'`)와 하늘색 선, 점선 격자, 왼쪽 위 `revenue` 범례가 들어갔다.

**포인트**
- 세 번째 인자의 `'o-'`가 포맷 문자열. `marker`+`linestyle`을 한 글자씩 표현한다.
- `color`에 `'#0EA5E6'` 같은 헥스 코드를 넣으면 원하는 색을 정확히 지정할 수 있다.
- `ylim`을 고정하면 기간이 바뀌어도 축이 흔들리지 않아 비교가 쉽다.

---

## 세로·가로 막대 그래프

```python
# plt.bar() / plt.barh() 함수

items = ["Apple", "Banana", "Cherry", "Grapes", "Orange"]
sales = [450, 320, 580, 890, 710]

# plt.bar(): 세로 막대 - (x, height) 순서로 데이터를 넘긴다
plt.figure(figsize=(8, 5))
plt.bar(items, sales, color="skyblue",
        width=0.5, edgecolor="blue", linewidth=1.5)

plt.title("Item Sales", fontsize=14, fontweight="bold", pad=15)
plt.xlabel("Item", fontsize=11, labelpad=10)
plt.ylabel("Sales ($)", fontsize=11, labelpad=10)
plt.ylim(0, 1000)
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
plt.show()

# plt.barh(): 가로 막대 - (y, width) 순서
plt.figure(figsize=(8, 5))
plt.barh(items, sales, color="lightgreen",
         height=0.6, edgecolor="green", linewidth=1.5)

plt.title("Item Sales", fontsize=14, fontweight="bold", pad=15)
plt.xlabel("Sales ($)", fontsize=11, labelpad=10)
plt.ylabel("Item", fontsize=11, labelpad=10)
plt.xlim(0, 1000)      # barh 는 xlim 으로 범위를 잡는다
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
plt.show()
```

![plt.bar()로 그린 세로 막대그래프](images/05-02-bar-chart.png)

**실행 결과**: `Item Sales` — 세로 막대. Grapes 890이 가장 높고 Orange 710, Cherry 580, Apple 450, Banana 320 순이다. 하늘색 채우기에 파란 테두리, 점선 격자가 들어갔다.

![plt.barh()로 그린 가로 막대그래프](images/05-03-barh-chart.png)

**실행 결과**: 같은 데이터를 가로 막대로 그린 화면. 맨 아래 Apple(450)에서 위로 Banana(320)·Cherry(580)·Grapes(890)·Orange(710) 순으로 놓였다. 연두색 채우기에 초록 테두리다.

**포인트**
- `bar()`는 `(x, height)`, `barh()`는 `(y, width)`. 범위를 잡을 때도 `barh`는 `xlim`을 쓴다.
- `edgecolor`와 `linewidth`로 막대 테두리를 주면 인쇄했을 때 훨씬 선명하다.

---

## 서브플롯으로 나란히 그리기

```python
# plt.subplot() 함수

items = ["Apple", "Banana", "Cherry", "Grapes", "Orange"]
sales = [450, 320, 580, 890, 710]

plt.figure(figsize=(14, 5))

# 1행 2열 중 1번째(왼쪽) 칸 활성화
plt.subplot(1, 2, 1)          # (행 개수, 열 개수, 활성화할 칸 번호)

plt.bar(items, sales, color="skyblue",
        width=0.5, edgecolor="blue", linewidth=1.5)

plt.title("Item Sales", fontsize=13, fontweight="bold", pad=15)
plt.xlabel("Item", fontsize=11, labelpad=10)
plt.ylabel("Sales ($)", fontsize=11, labelpad=10)
plt.ylim(0, 1000)
plt.grid(True, linestyle=":", alpha=0.6)

# 1행 2열 중 2번째(오른쪽) 칸 활성화
plt.subplot(1, 2, 2)

plt.barh(items, sales, color="lightgreen",
         height=0.6, edgecolor="green", linewidth=1.5)

plt.title("Item Sales", fontsize=13, fontweight="bold", pad=15)
plt.xlabel("Sales ($)", fontsize=11, labelpad=10)
plt.ylabel("Item", fontsize=11, labelpad=10)
plt.xlim(0, 1000)
plt.grid(True, linestyle=":", alpha=0.6)

# 전체 도화지 공통 설정 및 출력
plt.suptitle("Comparison of Bar Charts", fontsize=16, fontweight="bold")
plt.tight_layout()   # 서브플롯 간 여백 자동 최적화
plt.show()
```

![plt.subplot()으로 나란히 그린 세로·가로 막대그래프](images/05-04-subplot-bars.png)

**실행 결과**: `Comparison of Bar Charts` — 왼쪽 칸(1, 2, 1)에 세로 막대, 오른쪽 칸(1, 2, 2)에 가로 막대를 나란히 놓고 `suptitle()`로 전체 제목을 붙였다. 두 그래프 모두 축 범위가 0~1000으로 같다.

**포인트**
- `plt.subplot(행, 열, 순번)`을 호출하면 그 뒤의 `plt.xxx()`는 **그 칸에** 적용된다.
- `suptitle()`은 전체 제목, `title()`은 각 칸의 제목이다.
- `tight_layout()`을 빼면 축 이름이 서로 겹친다.

---

## 산점도 · 버블 차트

```python
# plt.scatter() 함수

# X: 과일 무게, Y: 과일 가격
weight = [20, 35, 55, 70, 85, 100, 120, 140, 150, 180]
price = [15, 25, 30, 55, 45, 75, 70, 95, 85, 110]

# 각 과일의 '당도' (점의 색상과 크기로 활용)
sweetness = [10, 20, 35, 40, 55, 60, 70, 80, 90, 100]

plt.figure(figsize=(8, 5))

plt.scatter(
    weight, price,
    s=[s * 3 for s in sweetness],  # 당도에 비례해서 점의 크기를 만듦(버블 차트)
    c=sweetness,                   # 당도에 따라 점의 색상을 다르게 부여
    cmap="coolwarm",               # 낮으면 파란색(cool), 높으면 빨간색(warm)
    alpha=0.7,                     # 점이 겹칠 때 투명하게
    edgecolors="black",            # 점 테두리를 검은색으로 마감
)

plt.title("Fruit Analysis: Weight vs Price", fontsize=14, fontweight="bold")
plt.xlabel("Weight (g)", fontsize=11, labelpad=10)
plt.ylabel("Price ($)", fontsize=11, labelpad=10)
plt.xlim(0, 200), plt.ylim(0, 130)
plt.grid(True, linestyle=":", alpha=0.5)

cbar = plt.colorbar()              # 우측에 색상 기준표
cbar.set_label("Sweetness Score")

plt.tight_layout()
plt.show()
```

![s와 c로 당도를 표현한 버블 차트](images/05-05-scatter-bubble.png)

**실행 결과**: `Fruit Analysis: Weight vs Price` — 가로축 과일 무게(20~180g), 세로축 가격(15~110달러). 점의 크기(`s`)와 색(`c`, `coolwarm`)이 당도(10~100)를 나타내고 오른쪽 컬러바에 `Sweetness Score`가 표시된다. 무게가 클수록 가격도 높고 점도 큰 경향이 보인다.

**포인트**
- `s`는 **면적**에 해당한다. 값의 차이를 그대로 넣으면 큰 점이 너무 커지므로 제곱근을 쓰거나 스케일을 조정한다.
- `c`에 숫자 배열을 주고 `cmap`을 지정하면 색으로 세 번째 변수를 표현할 수 있다.
- `plt.colorbar()`로 색의 의미를 반드시 표시한다.

---

## 히스토그램

```python
# plt.hist() 함수

# 100명의 고객이 매장에 머문 시간 - 분 단위
# 10~30분대에 가장 많고, 간혹 80~90분씩 길게 머무는 고객이 있는 분포
duration = [
    12, 15, 18, 19, 22, 25, 25, 28, 29, 30, 31, 32, 35, 37, 38,
    11, 14, 16, 20, 21, 23, 24, 26, 27, 28, 33, 34, 36, 39, 40,
    15, 17, 19, 22, 23, 26, 27, 29, 30, 32, 35, 38, 41, 42, 45,
    48, 50, 52, 55, 58, 60, 62, 65, 68, 72, 75, 78, 82, 85, 90,
    13, 16, 17, 21, 24, 25, 28, 31, 33, 36, 43, 46, 51, 57, 63,
    18, 20, 22, 26, 29, 32, 34, 37, 44, 47, 53, 59, 64, 70, 88,
    14, 19, 23, 27, 30, 35, 49, 56, 66, 79,
]

plt.figure(figsize=(8, 5))
plt.hist(
    duration,
    bins=10,             # 전체 데이터를 10개의 구간으로 나눔
    color="skyblue",
    edgecolor="white",   # 막대 사이 경계선
    alpha=0.8,
)
plt.title("Customer Shopping Time Distribution",
          fontsize=14, fontweight="bold", pad=15)
plt.xlabel("Time (Minutes)", fontsize=11, labelpad=10)
plt.ylabel("Number of Customers", fontsize=11, labelpad=10)
plt.xlim(0, 100), plt.grid(True, linestyle=":", alpha=0.6)
plt.show()

# density=True : Y축을 Count 가 아닌 확률밀도로 변환
plt.figure(figsize=(8, 5))
plt.hist(duration, bins=10,
         density=True,
         color="orange", edgecolor="white", alpha=0.7)
plt.title("Density Distribution (Probability)",
          fontsize=14, fontweight="bold", pad=15)
plt.xlabel("Time (Minutes)"), plt.ylabel("Density")
plt.xlim(0, 100), plt.grid(True, linestyle=":", alpha=0.6)
plt.show()
```

![plt.hist()로 그린 고객 체류 시간 히스토그램](images/05-06-histogram.png)

**실행 결과**: `Customer Shopping Time Distribution` — 100명의 매장 체류 시간을 10구간으로 나눈 히스토그램. 20~40분 구간에 가장 많이 몰리고(각각 21명), 60분을 넘어가면 막대가 확 낮아진다.

![density=True로 그린 확률밀도 히스토그램](images/05-07-histogram-density.png)

**실행 결과**: 같은 데이터를 `density=True`, 주황색으로 그린 `Density Distribution (Probability)`. y축이 개수에서 확률밀도(0.000~0.026)로 바뀌었을 뿐 막대 모양은 같다.

### 누적 분포

```python
plt.figure(figsize=(8, 5))

# cumulative=True : 앞의 빈도를 누적해서 더해나간다
plt.hist(
    duration, bins=10,
    cumulative=True,
    color="lightgreen", edgecolor="white", alpha=0.8,
)

plt.title("Cumulative Customer Distribution", fontsize=14,
          fontweight="bold", pad=15)
plt.xlabel("Time (Minutes)")
plt.ylabel("Cumulative Count")
plt.grid(True, axis="y", linestyle=":", alpha=0.6)
plt.show()
```

![cumulative=True로 그린 누적 히스토그램](images/05-08-histogram-cumulative.png)

**실행 결과**: `Cumulative Customer Distribution` — 연두색 막대가 오른쪽으로 갈수록 높아지며 마지막 구간(80~90분)에서 100명이 된다. 30분 이하가 약 34명으로 전체의 1/3가량이다.

**포인트**
- `bins`는 "몇 개의 막대로 나눌지". 데이터 개수에 따라 5~30 사이가 무난하다.
- `density=True`는 막대 높이의 합이 1이 되게 만든다. **서로 다른 데이터끼리 분포를 비교**할 때 쓴다.
- `cumulative=True`는 "전체의 몇 %가 이 값 이하인가"를 읽을 때 쓴다.

---

## 상자 그림

```python
# plt.boxplot() 함수

# 세 학급의 시험 점수 분포
class_A = [70, 72, 75, 78, 80, 82, 85, 88, 90, 92]
class_B = [85, 86, 88, 89, 90, 92, 94, 95, 96, 98]
class_C = [35, 40, 65, 78, 80, 81, 83, 85, 86, 88, 89, 92]

data_to_plot = [class_A, class_B, class_C]
group_names = ["Class A", "Class B", "Class C"]

plt.figure(figsize=(8, 6))

box = plt.boxplot(
    data_to_plot,
    patch_artist=True,      # 상자 내부 채우기
    notch=False,            # True 면 중앙값 신뢰구간 모양으로 오목하게
    sym="ro",               # 이상치는 빨간색(r) 원(o)으로 표시
    tick_labels=group_names,
)

# 개별 상자 색상 커스텀 (patch_artist=True 일 때만 동작)
colors = ["skyblue", "lightgreen", "lightyellow"]
for patch, color in zip(box["boxes"], colors):
    patch.set_facecolor(color)
    patch.set_edgecolor("gray")

plt.title("Score Distribution by Class", fontsize=14, fontweight="bold")
plt.xlabel("Class", fontsize=11), plt.ylabel("Score", fontsize=11)
plt.ylim(25, 105)          # 이상치까지 보이도록 범위 조정
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()
plt.show()
```

![plt.boxplot()로 그린 학급별 점수 상자그림](images/05-09-boxplot.png)

**실행 결과**: `Score Distribution by Class` — Class A(하늘색), Class B(연두색), Class C(연노랑) 세 상자를 나란히 비교했다. Class B가 중앙값 약 91로 가장 높고, Class C는 아래쪽에 35·40점 이상치 두 개가 빨간 점으로 찍혀 있다.

```python
# 반환 객체에서 통계값 꺼내기
print(box["medians"][0].get_ydata())    # 중앙값
print(box["fliers"][0].get_ydata())     # 이상치
```

**포인트**
- 상자 = 25%~75%, 가운데 선 = 중앙값, 수염 = 1.5×IQR, 점 = 이상치.
- `patch_artist=True`를 줘야 상자 안에 색을 넣을 수 있다.
- `ylim`을 넉넉히 잡아야 이상치 점이 잘리지 않는다.

---

## 파이 차트

```python
# plt.pie() 함수

brands = ["Apple", "Samsung", "Xiaomi", "Vivo", "Others"]
shares = [25, 30, 15, 10, 20]

# 가장 지분이 높은 항목만 밖으로 0.1만큼 빼서 강조
explode_setting = [0, 0.1, 0, 0, 0]

color_list = ["skyblue", "lightgreen", "orange", "pink", "lightgray"]

# 원 그래프이므로 1:1 비율에 가까운 정사각형으로
plt.figure(figsize=(6, 6))

plt.pie(
    shares,
    labels=brands,
    autopct="%.1f%%",          # 소수점 첫째자리까지 비율 표시
    startangle=90,             # 12시 방향에서 시작
    counterclock=False,        # 시계 방향으로 배치
    explode=explode_setting,   # 특정 조각 돌출 강조
    colors=color_list,
    wedgeprops={"edgecolor": "white", "linewidth": 2},
    pctdistance=0.75,
)

plt.title("Smartphone Market Share", fontsize=15, fontweight="bold")
plt.show()
```

![plt.pie()로 그린 스마트폰 시장 점유율 파이 차트](images/05-10-pie-chart.png)

**실행 결과**: `Smartphone Market Share` — Samsung 30.0% 조각이 0.1만큼 돌출되어 강조되고, Apple 25.0%, Others 20.0%, Xiaomi 15.0%, Vivo 10.0% 순이다. 조각 사이는 흰 테두리로 구분된다.

**포인트**
- `autopct="%.1f%%"`의 `%%`는 글자 그대로의 `%`를 출력하기 위한 표기다.
- `startangle=90`이 습관에 맞다(12시 방향 시작).
- 조각이 6개를 넘으면 파이 차트보다 **가로 막대**가 읽기 쉽다.
- 도넛 모양은 `wedgeprops={"width": 0.4}`로 안쪽을 비우면 된다.
