# 06. 통계로 요약하기

> 원문: [통계로 요약하기](https://syoungstory.tistory.com/13)

데이터를 한 줄로 요약하는 함수들입니다. pandas의 `Series`/`DataFrame` 메서드와 NumPy 함수가 거의 같은 계산을 하지만,
**분산·표준편차의 기본 자유도(`ddof`)가 다르다**는 점이 실무에서 자주 발목을 잡습니다.

## 목차

- [`DataFrame.describe()`](#dataframedescribe)
- [평균 · 중앙값 · 분위수](#평균--중앙값--분위수)
- [분산 · 표준편차](#분산--표준편차)
- [`Series.mode()`](#seriesmode)
- [pandas vs NumPy 차이 정리](#pandas-vs-numpy-차이-정리)

---

## `DataFrame.describe()`

**기능**: 데이터프레임의 기술통계량(개수, 평균, 표준편차, 최솟값, 사분위수, 최댓값)을 출력한다.

```python
import pandas as pd

df = pd.DataFrame({
    "점수": [60, 70, 80, 90, 100],
    "나이": [20, 21, 22, 23, 24],
})

print(df.describe())
print(df.describe(percentiles=[0.1, 0.5, 0.9]))   # 분위수 직접 지정
print(df.describe(include="all"))                 # 문자열 열까지 포함
print(df.describe(exclude="int64"))               # 특정 타입 제외
```

| 매개변수 | 설명 |
| --- | --- |
| `percentiles` | 출력할 분위수, 0~1 사이 (기본 `[0.25, 0.5, 0.75]`) |
| `include` | 포함할 데이터 타입 (`'all'`, `'number'`, `'object'` 등) |
| `exclude` | 제외할 데이터 타입 |

> `include='all'`을 쓰면 문자열 열의 `count`, `unique`, `top`, `freq`도 함께 나온다.
> 범주형 데이터를 빠르게 훑을 때 유용하다.

---

## 평균 · 중앙값 · 분위수

### `Series.mean()` vs `numpy.mean()`

**기능**: 평균을 계산한다.
**NumPy**: 첫 번째 매개변수로 배열 또는 데이터프레임을 받고, `axis`로 방향을 정한다.

```python
import numpy as np
import pandas as pd

s = pd.Series([1, 2, 3, 4])

print(s.mean())          # 2.5
print(np.mean(s))        # 2.5

df = pd.DataFrame([[1, 2], [3, 4]])
print(np.mean(df, axis=0))   # 열 기준 [2. 3.]
print(np.mean(df, axis=1))   # 행 기준 [1.5 3.5]
```

### `Series.median()` vs `numpy.median()`

**기능**: 중앙값을 찾는다. 이상치가 있을 때 평균보다 데이터를 잘 대표한다.

```python
import numpy as np
import pandas as pd

s = pd.Series([1, 3, 5, 7])

print(s.median())        # 4.0
print(np.median(s))      # 4.0

df = pd.DataFrame([[1, 2], [3, 4]])
print(np.median(df, axis=0))
print(np.median(df, axis=1))
```

### `Series.quantile()` vs `numpy.quantile()`

**기능**: 분위수를 계산한다.

```python
import numpy as np
import pandas as pd

s = pd.Series([1, 2, 3, 4, 5])

print(s.quantile())                          # 0.5 → 중앙값 3.0
print(s.quantile([0.25, 0.5, 0.75]))         # 여러 분위수
print(s.quantile(0.3, interpolation="nearest"))

print(np.quantile(s, 0.5))
print(np.quantile(s, [0.25, 0.75], axis=0))
```

| 매개변수 | 설명 |
| --- | --- |
| `q` | 분위수, 0~1 (기본 `0.5`). 리스트로 여러 개 가능 |
| `interpolation` | `'linear'`(기본), `'lower'`, `'higher'`, `'nearest'`, `'midpoint'` |
| `axis` | (NumPy) `0`은 행 방향, `1`은 열 방향 |

> 25% 분위수는 "작은 쪽에서 25% 지점"이다. `describe()`의 `25%`와 같은 값이다.

---

## 분산 · 표준편차

### `Series.var()` vs `numpy.var()`

**기능**: 분산을 계산한다. **pandas는 `ddof=1`(표본), NumPy는 `ddof=0`(모집단)이 기본값**이다.

```python
import numpy as np
import pandas as pd

s = pd.Series([1, 2, 3, 4])

print(s.var())          # 1.6666...  (ddof=1)
print(np.var(s))        # 1.25       (ddof=0)

print(s.var(ddof=0))    # 1.25
print(np.var(s, ddof=1))  # 1.6666...
```

### `Series.std()` vs `numpy.std()`

**기능**: 표준편차를 계산한다. 같은 `ddof` 차이가 있다.

```python
import numpy as np
import pandas as pd

s = pd.Series([1, 2, 3, 4])

print(s.std())            # 1.2909...
print(np.std(s))          # 1.1180...

print(s.std(ddof=0))      # 1.1180...
print(np.std(s, ddof=1))  # 1.2909...
```

> **같은 데이터인데 값이 다르면 십중팔구 `ddof` 때문이다.**
> 보고서에 수치를 쓸 때는 어느 쪽 자유도를 썼는지 밝혀 두는 것이 좋다.

| 매개변수 | 설명 |
| --- | --- |
| `ddof` | 자유도 차감값. pandas 기본 `1`, NumPy 기본 `0` |
| `axis` | (NumPy) `0`은 행 방향, `1`은 열 방향 |

---

## `Series.mode()`

**기능**: 최빈값(가장 많이 나온 값)을 찾는다. pandas에만 있고 NumPy에는 없다.

```python
import numpy as np
import pandas as pd

s = pd.Series([1, 2, 2, 3, np.nan])

print(s.mode())                 # NaN 제외
print(s.mode(dropna=False))     # NaN도 빈도에 포함
```

| 매개변수 | 설명 |
| --- | --- |
| `dropna` | 기본 `True`면 NaN을 빈도에서 제외 |

> 최빈값이 여러 개면 시리즈로 여러 개가 반환된다.

---

## pandas vs NumPy 차이 정리

| 함수 | 기능 | 주요 매개변수 | 핵심 포인트 | pandas / numpy |
| --- | --- | --- | --- | --- |
| `describe()` | 기술통계 요약 | `percentiles`, `include`, `exclude` | 전체 데이터 요약 | pandas만 |
| `mean()` | 평균 | `axis` (NumPy) | 평균 계산 | 거의 동일 |
| `median()` | 중앙값 | `axis` (NumPy) | 가운데 값 | 거의 동일 |
| `quantile()` | 분위수 | `q`, `interpolation`, `axis` | 분위수 계산 | 기능 동일 |
| `var()` | 분산 | `ddof`, `axis` | 분산 계산 | ⚠️ pandas=1 / numpy=0 |
| `std()` | 표준편차 | `ddof`, `axis` | 퍼짐 정도 | ⚠️ pandas=1 / numpy=0 |
| `mode()` | 최빈값 | `dropna` | 가장 많이 나온 값 | pandas만 |

### 예시: 한 번에 요약표 만들기

```python
import pandas as pd

summary = pd.DataFrame({
    "평균": df.mean(numeric_only=True),
    "중앙값": df.median(numeric_only=True),
    "표준편차": df.std(numeric_only=True),
    "최솟값": df.min(numeric_only=True),
    "최댓값": df.max(numeric_only=True),
})
print(summary.round(2))
```

### 어떤 통계를 언제 볼까

| 질문 | 볼 값 |
| --- | --- |
| 전형적인 값은? | 평균, 중앙값 |
| 이상치에 흔들리지 않는 대표값은? | 중앙값 |
| 값이 얼마나 퍼져 있나? | 표준편차, IQR(75% − 25%) |
| 극단값은? | 최솟값·최댓값, 상자 그림의 이상치 |
| 가장 흔한 항목은? | 최빈값, `value_counts()` |
