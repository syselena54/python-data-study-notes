# 04. 불필요한 데이터 삭제하기

> 원문: [불필요한 데이터 삭제하기](https://syoungstory.tistory.com/11)

분석에 필요 없는 행·열을 지우고, 중복을 확인하고, 그룹으로 묶는 단계입니다.
삭제 계열 함수는 대부분 `axis`(행/열)와 `inplace`(원본 변경 여부)를 함께 기억해 두면 헷갈리지 않습니다.

## 목차

- [`DataFrame.drop()`](#dataframedrop)
- [`DataFrame.dropna()`](#dataframedropna)
- [`DataFrame.duplicated()`](#dataframeduplicated)
- [`DataFrame.groupby()`](#dataframegroupby)
- [`DataFrame.sum()`](#dataframesum)
- [`DataFrame.set_index()` / `reset_index()`](#dataframeset_index--reset_index)
- [`DataFrame.update()` / `equals()`](#dataframeupdate--equals)
- [핵심 함수 요약표](#핵심-함수-요약표)

---

## `DataFrame.drop()`

**기능**: 데이터프레임의 행이나 열을 삭제한다.
**첫 번째 매개변수**: 삭제할 행 인덱스 또는 열 이름. 리스트로 여러 개를 한꺼번에 넘길 수 있다.

```python
import pandas as pd

df = pd.DataFrame({
    "이름": ["철수", "영희", "민수"],
    "점수": [80, 90, 70],
})

print(df.drop(1))                  # 인덱스 1 행 삭제
print(df.drop("점수", axis=1))      # '점수' 열 삭제
```

| 매개변수 | 설명 |
| --- | --- |
| `axis` | 기본값 `0`은 행, `1`은 열 삭제 |
| `inplace` | `False`(기본)면 결과를 반환, `True`면 원본을 바꾼다 |

> `df.drop(1)`의 결과는 **반환값**일 뿐 원본은 그대로다.
> 원본을 바꾸려면 `df = df.drop(1)` 또는 `df.drop(1, inplace=True)`.

```python
df = df.drop(columns=["비고", "메모"])      # 열 삭제는 columns= 를 쓰면 더 명확하다
df = df.drop(index=[0, 1])                  # 행 삭제
```

---

## `DataFrame.dropna()`

**기능**: 누락된 값(NaN)이 포함된 행이나 열을 삭제한다.

```python
import pandas as pd

df = pd.DataFrame({
    "이름": ["철수", "영희", None],
    "점수": [80, None, 70],
})

print(df.dropna())                 # NaN이 하나라도 있는 행 삭제
print(df.dropna(how="all"))        # 모든 값이 NaN인 행만 삭제
```

| 매개변수 | 설명 |
| --- | --- |
| `axis` | `0`(기본)은 행, `1`은 열 삭제 |
| `how` | `'any'`(기본)면 하나라도 NaN인 경우 삭제, `'all'`이면 전부 NaN일 때만 삭제 |
| `thresh` | NaN이 아닌 값이 최소 몇 개는 있어야 남길지. 지정하면 `how`보다 우선 |
| `subset` | 어느 열(행)을 기준으로 볼지 |
| `inplace` | 원본 변경 여부 |

```python
# '매출' 열이 비어 있는 행만 지우기 - 실무에서 가장 많이 쓰는 형태
df = df.dropna(subset=["매출"])

# NaN이 아닌 값이 3개 미만인 행 삭제
df = df.dropna(thresh=3)
```

> 열 전체가 NaN인 경우(`axis=1`)를 지우면 "데이터가 아예 없는 열"을 정리할 수 있다.
> `df.dropna(axis=1, how="all")`

---

## `DataFrame.duplicated()`

**기능**: 중복된 행을 불리언 값으로 표시한 배열을 반환한다.

```python
import pandas as pd

df = pd.DataFrame({
    "이름": ["철수", "영희", "철수"],
    "점수": [80, 90, 80],
})

print(df.duplicated())
```

```text
0    False
1    False
2     True
dtype: bool
```

| 매개변수 | 설명 |
| --- | --- |
| `subset` | 중복 검사에 고려할 열. 지정하지 않으면 전체 열 |
| `keep` | `'first'`(기본)는 처음 행을 남기고 나머지를 True, `'last'`는 마지막을 남김, `False`는 중복 전부 True |

```python
# 중복 행 개수 확인
print(df.duplicated().sum())

# 중복 행만 보기
print(df[df.duplicated(keep=False)])

# 중복 제거
df = df.drop_duplicates(subset=["이름"], keep="first")
```

> `duplicated()`는 표시만 하고, 실제로 지우려면 `drop_duplicates()`를 쓴다.

---

## `DataFrame.groupby()`

**기능**: 데이터프레임의 행을 그룹으로 모은다.

```python
import pandas as pd

df = pd.DataFrame({
    "반": ["A", "A", "B"],
    "점수": [80, 90, 70],
})

print(df.groupby("반").mean())
```

```text
    점수
반
A   85.0
B   70.0
```

| 매개변수 | 설명 |
| --- | --- |
| `by` | 그룹 기준 열(또는 열 이름 리스트) |
| `dropna` | 기본 `True`면 기준 열이 NaN인 행을 제외, `False`면 포함 |

```python
df.groupby("반")["점수"].mean()             # 특정 열만 집계
df.groupby(["지역", "연도"])["매출"].sum()   # 여러 열로 묶기
df.groupby("반").agg({"점수": ["mean", "max", "count"]})   # 여러 통계 한 번에
df.groupby("반")["점수"].mean().reset_index()              # 결과를 다시 표로
```

---

## `DataFrame.sum()`

**기능**: 행 또는 열 기준으로 합계를 계산한다.

```python
import pandas as pd

df = pd.DataFrame({"수학": [80, 90], "영어": [70, 60]})

print(df.sum())           # 열마다 합계 (axis=0, 기본)
print(df.sum(axis=1))     # 행마다 합계 (axis=1)
```

| 매개변수 | 설명 |
| --- | --- |
| `axis` | `0`(기본)은 열 기준, `1`은 행 기준 |
| `skipna` | 기본 `True`면 NaN을 제외하고 계산, `False`면 NaN이 있으면 NaN 반환 |

---

## `DataFrame.set_index()` / `reset_index()`

### `set_index()`

**기능**: 지정한 열을 인덱스로 설정한다.
**첫 번째 매개변수**: 인덱스로 쓸 열 또는 열 리스트.

```python
df = pd.DataFrame({"이름": ["철수", "영희"], "점수": [80, 90]})
print(df.set_index("이름"))
```

```text
     점수
이름
철수   80
영희   90
```

| 매개변수 | 설명 |
| --- | --- |
| `drop` | 기본 `True`면 그 열을 삭제하고 인덱스로 옮긴다. `False`면 열로 남긴다 |
| `append` | `True`면 기존 인덱스에 덧붙인다 |
| `inplace` | 원본 변경 여부 |

### `reset_index()`

**기능**: 인덱스를 재설정한다. 인덱스가 열로 돌아온다.

```python
df = pd.DataFrame({"이름": ["철수", "영희"], "점수": [80, 90]}).set_index("이름")
print(df.reset_index())
```

| 매개변수 | 설명 |
| --- | --- |
| `level` | 제거할 인덱스 이름/순서. 생략하면 전체 |
| `drop` | `True`면 열로 되돌리지 않고 버린다 |
| `inplace` | 원본 변경 여부 |

```python
# groupby 결과를 표로 되돌릴 때 가장 자주 쓴다
summary = df.groupby("지역")["매출"].sum().reset_index()
```

---

## `DataFrame.update()` / `equals()`

### `update()`

**기능**: 다른 데이터프레임의 값으로 원본을 업데이트한다. **다른 쪽의 NaN은 업데이트에서 제외**된다.

```python
df1 = pd.DataFrame({"점수": [80, 90]})
df2 = pd.DataFrame({"점수": [100, None]})

df1.update(df2)
print(df1)
```

```text
    점수
0  100
1   90
```

**`overwrite`**: 기본 `True`면 모든 값을 덮어쓴다. `False`면 원본이 NaN인 자리만 채운다.

```python
df1.update(df2, overwrite=False)   # 빈칸만 채우기
```

### `equals()`

**기능**: 다른 데이터프레임과 원소가 완전히 같은지 비교한다. 같으면 `True`.

```python
import pandas as pd

df1 = pd.DataFrame({"a": [1, 2]})
df2 = pd.DataFrame({"a": [1, 2]})

print(df1.equals(df2))     # True
```

> `==`는 같은 모양의 불리언 데이터프레임을 돌려주고, `equals()`는 True/False 하나를 돌려준다.

---

## 핵심 함수 요약표

| 함수 | 기능 | 주요 포인트 | 자주 쓰는 옵션 |
| --- | --- | --- | --- |
| `drop()` | 행/열 삭제 | `axis=0`(행), `axis=1`(열) | `inplace=True`, `columns=` |
| `dropna()` | NaN 포함 행/열 삭제 | 기본: 하나라도 NaN이면 삭제 | `how='all'`, `thresh`, `subset` |
| `duplicated()` | 중복 행 확인 | 중복이면 True | `keep='first'/'last'/False` |
| `groupby()` | 데이터 그룹화 | 같은 값끼리 묶기 | `by=['열1','열2']` |
| `sum()` | 합계 | `axis=0`(열), `axis=1`(행) | `skipna=True` |
| `set_index()` | 열을 인덱스로 | 기존 열 → 인덱스 | `drop=False`, `inplace=True` |
| `reset_index()` | 인덱스 초기화 | 인덱스 → 다시 열 | `drop=True` |
| `update()` | 값 업데이트 | NaN은 업데이트 안 됨 | `overwrite=False` |
| `equals()` | 데이터 동일 비교 | 완전히 같으면 True | – |

### 실무 정리 순서

```python
df = pd.read_csv("data.csv")

df = df.drop(columns=["비고"])                 # 1. 필요 없는 열
df = df.dropna(subset=["매출"])                # 2. 핵심 열이 빈 행
df = df.drop_duplicates(subset=["주문번호"])    # 3. 중복 주문
df = df.set_index("주문번호")                   # 4. 인덱스 정리

summary = df.groupby("지역")["매출"].sum().reset_index()
```
