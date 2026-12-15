# 02. 분포 요약하기

> 원문: [분포 요약하기](https://syoungstory.tistory.com/14)

평균 하나로는 데이터의 모양이 보이지 않습니다.
산점도(관계), 히스토그램(분포), 상자 수염 그림(요약과 이상치)을 함께 쓰면 "어디에 몰려 있고, 얼마나 퍼져 있고,
어떤 값이 튀는지"가 한눈에 들어옵니다.

## 목차

- [`Matplotlib.pyplot.scatter()`](#matplotlibpyplotscatter)
- [`Matplotlib.pyplot.hist()`](#matplotlibpyplothist)
- [`Matplotlib.pyplot.boxplot()`](#matplotlibpyplotboxplot)
- [`xscale()` / `yscale()`](#xscale--yscale)
- [난수 생성](#난수-생성)
- [함수 요약](#함수-요약)

---

## `Matplotlib.pyplot.scatter()`

**기능**: 2차원 평면에 산점도를 그린다.
**첫 번째 매개변수**: x 좌표(리스트·NumPy 배열·pandas 시리즈).
**두 번째 매개변수**: y 좌표.
**`alpha`**: 점의 투명도(0~1). 0에 가까울수록 투명하다.

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 15, 25]

plt.scatter(x, y, alpha=0.5)
plt.show()
```

```python
# 점이 많아 겹칠 때 - 투명도 + 작은 크기
plt.scatter(x, y, s=10, alpha=0.3)
```

---

## `Matplotlib.pyplot.hist()`

**기능**: 히스토그램을 그린다.
**첫 번째 매개변수**: 데이터(리스트·NumPy 배열·pandas 시리즈).

| 매개변수 | 설명 |
| --- | --- |
| `bins` | 구간 개수 (기본 10) |
| `log` | `True`면 y축을 로그 스케일로 |
| `density` | `True`면 빈도 대신 확률밀도 |
| `cumulative` | `True`면 누적 분포 |
| `range` | 최솟값·최댓값 지정 |

```python
import matplotlib.pyplot as plt

data = [1, 2, 2, 3, 3, 3, 4, 5]

plt.hist(data, bins=5, log=True)
plt.show()
```

```python
# 빈도 대신 확률밀도
plt.hist(data, bins=5, density=True, edgecolor="white")

# 누적 분포 - "몇 %가 이 값 이하인가"
plt.hist(data, bins=5, cumulative=True)
```

> `bins`를 크게 하면 세밀해지지만 노이즈도 같이 보인다. 20~100 사이에서 몇 번 바꿔 보는 것이 좋다.

---

## `Matplotlib.pyplot.boxplot()`

**기능**: 상자 수염 그림을 그린다. 최솟값·1/4·중앙값·3/4·최댓값과 이상치를 보여준다.
**첫 번째 매개변수**: 데이터(NumPy 배열, pandas 시리즈·데이터프레임).

| 매개변수 | 설명 |
| --- | --- |
| `vert` | `True`(기본)는 수직, `False`는 수평 |
| `whis` | 수염 길이. 기본 `1.5`는 1.5×IQR까지. 백분위수 튜플도 가능 |
| `showfliers` | `False`면 이상치 점을 그리지 않는다 |
| `labels` (또는 `tick_labels`) | 그룹 이름 |
| `patch_artist` | `True`면 상자 안을 색으로 채운다 |

```python
import matplotlib.pyplot as plt

data = [1, 2, 2, 3, 4, 10]

plt.boxplot(data, vert=False, whis=(0, 100))
plt.show()
```

```python
# 두 그룹 비교
plt.boxplot([january, august], labels=["1월", "8월"])
```

> `plt.boxplot(a)`를 두 번 호출하면 **하나의 상자**에 겹쳐 그려진다.
> 나란히 비교하려면 `plt.boxplot([a, b])`처럼 리스트에 담아 한 번에 넘긴다.

---

## `xscale()` / `yscale()`

**기능**: 축의 스케일을 지정한다. `'log'`를 주면 로그 스케일이 된다.

```python
import matplotlib.pyplot as plt

x = [1, 10, 100, 1000]
y = [1, 2, 3, 4]

plt.plot(x, y)
plt.xscale("log")
plt.yscale("log")
plt.show()
```

> 값의 범위가 수십 배씩 벌어질 때(매출, 인구, 트래픽) 로그 스케일이 패턴을 보여 준다.

---

## 난수 생성

### `numpy.random.seed()`

**기능**: 시드 값을 고정해 난수를 재현 가능하게 만든다. 결과를 비교하려면 반드시 고정한다.

```python
import numpy as np

np.random.seed(42)
print(np.random.randn(3))
```

### `numpy.random.randn()`

**기능**: 표준정규분포(평균 0, 표준편차 1)를 따르는 난수를 생성한다.
**첫 번째 매개변수**: 반환될 배열의 차원.

```python
import numpy as np

np.random.seed(42)
data = np.random.randn(2, 3)
print(data)
```

```text
[[ 0.49671415 -0.1382643   0.64768854]
 [ 1.52302986 -0.23415337 -0.23413696]]
```

```python
# 균등분포가 필요하면 rand()
np.random.rand(100)          # 0~1
np.random.randint(1, 7, 10)  # 1~6 정수 10개 (주사위)
```

---

## 함수 요약

| 함수 | 기능 | 주요 매개변수 | 핵심 포인트 |
| --- | --- | --- | --- |
| `scatter()` | 산점도 | `alpha`, `s`, `c` | 점 투명도 |
| `hist()` | 히스토그램 | `bins`, `log`, `density` | 구간 개수, 로그 |
| `boxplot()` | 상자 수염 | `vert`, `whis`, `showfliers` | 방향, 수염 범위 |
| `xscale()` | x축 스케일 | `'log'` | 로그 변환 |
| `yscale()` | y축 스케일 | `'log'` | 로그 변환 |
| `seed()` | 난수 고정 | 시드 값 | 결과 재현 |
| `randn()` | 정규분포 난수 | 차원 | 평균 0, 분산 1 |

### 세 그래프를 나란히 놓고 보기

```python
import matplotlib.pyplot as plt
import numpy as np

np.random.seed(0)
data = np.random.randn(500)

fig, axes = plt.subplots(1, 3, figsize=(15, 4))

axes[0].scatter(range(len(data)), data, s=8, alpha=0.5)
axes[0].set_title("scatter")

axes[1].hist(data, bins=30, edgecolor="white")
axes[1].set_title("hist")

axes[2].boxplot(data)
axes[2].set_title("boxplot")

plt.tight_layout()
plt.show()
```
