# 05. 잘못된 데이터 수정하기

> 원문: [잘못된 데이터 수정하기](https://syoungstory.tistory.com/12)

실제 데이터는 숫자가 문자열로 들어와 있거나, 빈칸이 `NaN`/`None`/`-`/`0`으로 섞여 있습니다.
"먼저 상태를 확인하고(`info`, `isna`) → 타입을 바로잡고(`astype`, `replace`) → 빈칸을 채운다(`fillna`)"
순서로 정리합니다.

## 목차

- [`DataFrame.info()`](#dataframeinfo)
- [`DataFrame.isna()`](#dataframeisna)
- [`DataFrame.astype()`](#dataframeastype)
- [`DataFrame.fillna()`](#dataframefillna)
- [`DataFrame.replace()`](#dataframereplace)
- [`Series.str.contains()`](#seriesstrcontains)
- [`DataFrame.gt()`](#dataframegt)
- [핵심 함수 요약표](#핵심-함수-요약표)

---

## `DataFrame.info()`

**기능**: 데이터프레임의 요약 정보(열 이름, 타입, NaN이 아닌 값 개수, 메모리 사용량)를 출력한다.
데이터를 처음 받으면 가장 먼저 실행하는 함수다.

```python
import pandas as pd

df = pd.DataFrame({
    "이름": ["철수", "영희", None],
    "점수": [80, 90, 70],
})

df.info()
df.info(memory_usage="deep", show_counts=False)
```

```text
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 3 entries, 0 to 2
Data columns (total 2 columns):
 #   Column  Non-Null Count  Dtype
---  ------  --------------  -----
 0   이름      2 non-null      object
 1   점수      3 non-null      int64
```

| 매개변수 | 설명 |
| --- | --- |
| `memory_usage` | 기본 `True`(추정치), `'deep'`이면 실제 사용량, `False`면 출력 안 함 |
| `show_counts` | `False`면 Non-Null 개수를 숨긴다 |

---

## `DataFrame.isna()`

**기능**: 값이 `None`이나 `NaN`이면 `True`인 데이터프레임을 반환한다.(`isnull()`과 같다)

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "이름": ["철수", None],
    "점수": [80, np.nan],
})

print(df.isna())
print(df.isna().sum())     # 열별 결측 개수 - 실무 필수 확인
```

```text
   이름     점수
0  False  False
1   True   True

이름    1
점수    1
dtype: int64
```

```python
# 결측이 있는 행만 보기
print(df[df.isna().any(axis=1)])

# 결측 비율
print(df.isna().mean() * 100)
```

> `''`(빈 문자열)은 `isna()`가 True로 잡지 않는다.
> 공백이 섞여 있다면 `df.replace("", np.nan)`으로 먼저 바꿔 준다.

---

## `DataFrame.astype()`

**기능**: 데이터 타입을 지정한다.
**첫 번째 매개변수**: 타입을 주면 모든 열에 적용, 딕셔너리를 주면 해당 열만 바꾼다.

```python
import pandas as pd

df = pd.DataFrame({
    "점수": ["80", "90"],
    "나이": ["20", "22"],
})

print(df.astype(int))                  # 전체를 정수로
print(df.astype({"점수": int}))         # 특정 열만
```

```python
df["날짜"] = pd.to_datetime(df["날짜"])     # 날짜는 astype보다 to_datetime
df["번호"] = df["번호"].astype(str)         # 앞자리 0 유지
```

> 콤마가 들어간 숫자(`"1,234"`)는 `astype(int)`가 실패한다.
> `df["값"].str.replace(",", "").astype(int)` 처럼 먼저 문자열을 정리한다.

---

## `DataFrame.fillna()`

**기능**: 누락된 값을 채운다.

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({"A": [1, np.nan, 3], "B": [np.nan, 5, 6]})

df.fillna(0)                          # 1. 특정 값으로
df.fillna({"A": 100, "B": 200})       # 2. 열마다 다른 값으로
df.fillna(method="ffill", axis=0)     # 3. 앞 값으로 (행 방향)
df.fillna(method="bfill", axis=1)     # 4. 뒤 값으로 (열 방향)
df.fillna(0, inplace=True)            # 5. 원본 변경
```

**첫 번째 매개변수**의 형태에 따라 동작이 다르다.

- 스칼라: 모든 NaN을 그 값으로
- `{열 이름: 값}` 딕셔너리: 열마다 지정한 값으로
- 시리즈: 인덱스에 해당하는 값으로
- 데이터프레임: 같은 위치의 값으로

첫 번째 매개변수를 주지 않으면 `method`로 앞뒤 값을 채운다.

| 매개변수 | 설명 |
| --- | --- |
| `method` | `'ffill'`/`'pad'`는 앞 값, `'bfill'`/`'backfill'`은 뒤 값 |
| `axis` | `0`(기본)은 행 방향, `1`은 열 방향 |
| `inplace` | 원본 변경 여부 |

```python
df.ffill()          # == df.fillna(method='ffill')
df.bfill()          # == df.fillna(method='bfill')
```

> 시계열 데이터에서 `ffill()`은 아주 유용하지만, **원래 비어 있던 값**을 채우는 것이므로
> 분석 결과에 영향을 준다는 점을 기록해 둬야 한다.

---

## `DataFrame.replace()`

**기능**: 데이터프레임의 값을 다른 값으로 바꾼다.

```python
import pandas as pd

df = pd.DataFrame({"A": [1, 2, 3], "B": ["a", "b", "c"]})

df.replace(1, 100)                      # 1. 값 하나 변경
df.replace([1, 2], [10, 20])            # 2. 리스트로 변경
df.replace({"A": 1}, 999)               # 3. 열별 변경
df.replace({"A": {2: 200}})             # 4. 딕셔너리로 상세 변경
df.replace("a", "z", regex=True)        # 5. 정규표현식 사용
```

**첫 번째 매개변수**의 형태:

- 값이 정수·문자열·정규식이면 그 값을 찾아 두 번째 매개변수 값으로 바꾼다
- 리스트면 각각 대응되는 값으로 바꾼다
- `{열 이름: 찾을 값}` 이면 지정한 열에서만 찾는다
- `{열 이름: {찾을 값: 새 값}}` 이면 열 안에서 세밀하게 바꾼다

| 매개변수 | 설명 |
| --- | --- |
| `inplace` | 원본 변경 여부 |
| `regex` | `True`면 정규표현식 사용 (기본 `False`) |

```python
# 자주 쓰는 정리 패턴
df = df.replace({"-": np.nan, "": np.nan, "N/A": np.nan})
df["전화번호"] = df["전화번호"].replace(r"[^0-9]", "", regex=True)
```

---

## `Series.str.contains()`

**기능**: 시리즈나 인덱스의 문자열이 패턴을 포함하는지 검사한다.

```python
import pandas as pd
import numpy as np

s = pd.Series(["Apple", "banana", None])

print(s.str.contains("a"))                        # 대소문자 구분
print(s.str.contains("a", case=False))            # 대소문자 무시
print(s.str.contains("a", na=False))              # NaN은 False로
print(s.str.contains("^a", case=False, regex=True))  # 정규표현식
```

| 매개변수 | 설명 |
| --- | --- |
| `case` | 기본 `True`는 대소문자 구분 |
| `na` | NaN 자리에 채울 값 (기본 `NaN`) |
| `regex` | 정규표현식 사용 여부 (기본 `True`) |

```python
# 특정 단어가 들어간 행만 고르기
df[df["주소"].str.contains("서울", na=False)]
```

---

## `DataFrame.gt()`

**기능**: 데이터프레임의 원소보다 큰 값을 검사한다(`> `연산자와 같다). `lt`, `ge`, `le`, `eq`, `ne` 도 같은 방식.

```python
import pandas as pd

df = pd.DataFrame({"A": [1, 5, 3], "B": [4, 2, 6]})

print(df.gt(3))                    # 스칼라와 비교
print(df.gt([2, 3], axis=1))       # 행 기준으로 각 값과 비교
print(df.gt([2, 3, 4], axis=0))    # 열 기준으로 각 값과 비교
```

| 매개변수 | 설명 |
| --- | --- |
| 첫 번째 | 비교할 값(스칼라·리스트·시리즈·데이터프레임) |
| `axis` | `1`(기본)은 열 방향, `0`은 행 방향 |

---

## 핵심 함수 요약표

| 함수 | 기능 | 주요 매개변수 | 핵심 포인트 |
| --- | --- | --- | --- |
| `info()` | 데이터 요약 | `memory_usage`, `show_counts` | 전체 구조 확인 |
| `isna()` | NaN 확인 | – | NaN이면 True |
| `astype()` | 타입 변환 | `dtype` / `dict` | 특정 열만 변경 가능 |
| `fillna()` | NaN 채우기 | `value`, `method`, `axis`, `inplace` | `ffill`/`bfill` 중요 |
| `replace()` | 값 변경 | 값, 리스트, dict, `regex` | 다양한 방식 존재 |
| `str.contains()` | 문자열 포함 검사 | `case`, `na`, `regex` | 문자열 필터링 |
| `gt()` | 크기 비교 | 값, `axis` | True/False 반환 |

### 데이터 정리 기본 순서

```python
import numpy as np
import pandas as pd

df = pd.read_csv("data.csv", encoding="cp949")

df.info()                                        # 1. 구조 확인
df = df.replace({"": np.nan, "-": np.nan})        # 2. 이상한 결측 표기 통일
df = df.dropna(subset=["매출"])                    # 3. 핵심 열 결측 행 제거
df["매출"] = df["매출"].str.replace(",", "").astype(float)   # 4. 타입 정리
df["지역"] = df["지역"].fillna("미상")             # 5. 남은 빈칸 채우기
df.info()                                        # 6. 다시 확인
```
