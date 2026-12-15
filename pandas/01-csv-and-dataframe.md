# 01. CSV 파일과 데이터프레임 다루기

> 원문: [파이썬으로 CSV 파일과 데이터프레임 다루기](https://syoungstory.tistory.com/8)

데이터 분석의 첫 단계는 파일을 읽는 일입니다. `read_csv()`는 그중에서도 가장 많이 쓰는 함수이고,
`to_csv()`는 결과를 다시 파일로 내보낼 때 씁니다. 두 함수의 매개변수만 제대로 알아도
"파일이 안 열린다 / 한글이 깨진다 / 열 이름이 이상하다"는 문제 대부분이 해결됩니다.

## 목차

- [`pandas.read_csv()`](#pandasread_csv)
- [`DataFrame.head()` / `tail()`](#dataframehead--tail)
- [`DataFrame.to_csv()`](#dataframeto_csv)
- [자주 쓰는 조합](#자주-쓰는-조합)

---

## `pandas.read_csv()`

**기능**: CSV 파일을 읽어 데이터프레임을 만든다.
**첫 번째 매개변수**: CSV 파일 이름(경로).

```python
import pandas as pd

df = pd.read_csv("data.csv")
print(df)
```

**data.csv**

```text
이름,나이,전공
민수,21,AI
지은,22,경영
준호,23,컴퓨터
```

**출력**

```text
   이름  나이   전공
0  민수  21    AI
1  지은  22   경영
2  준호  23  컴퓨터
```

### ① `header` — 열 이름으로 사용할 행 지정

첫 번째 행을 열 이름으로 쓸지, 몇 번째 행을 열 이름으로 쓸지 정한다.
기본값 `'infer'`는 첫 행을 열 이름으로 사용한다. `None`이면 0부터 시작하는 숫자를 열 이름으로 쓴다.

```python
header="infer"                                  # 첫 번째 행을 열 이름으로
df = pd.read_csv("data.csv", header=0)          # 0번째 행을 열 이름으로
df = pd.read_csv("data.csv", header=None)       # 숫자 인덱스를 열 이름으로
```

`header=None`일 때 출력:

```text
   0    1    2
0 번호  이름  나이
1  1   민수  21
2  2   지은  22
```

### ② `names` — 열 이름을 직접 지정

문자열 리스트를 넘기면 `header`를 무시하고 `names` 값을 쓴다. 중복된 열 이름은 지정할 수 없다.

```python
df = pd.read_csv("data.csv", names=["번호", "이름", "나이"])

# 보통은 header=None 과 함께 쓴다
df = pd.read_csv("data.csv", header=None, names=["번호", "이름", "나이"])
```

### ③ `index_col` — 특정 열을 인덱스로 사용

```python
df = pd.read_csv("data.csv", index_col="번호")
```

```text
     이름  나이
번호
1    민수  21
2    지은  22
```

### ④ `encoding` — 파일 인코딩 방식 지정

한국 데이터 분석에서 가장 자주 문제가 되는 부분이다.
기본값 `None`은 대부분의 시스템에서 UTF-8을 쓴다.

```python
df = pd.read_csv("data.csv", encoding="cp949")     # 한글 CSV는 cp949가 흔하다
df = pd.read_csv("data.csv", encoding="utf-8")     # 또는 utf-8
df = pd.read_csv("data.csv", encoding="utf-8-sig") # BOM이 붙은 엑셀 저장 파일
```

### ⑤ `low_memory` — 파일을 나누어 읽을지 결정

`False`로 지정하면 파일을 나눠 읽지 않고 한 번에 읽는다. 나눠 읽으면 열의 데이터 타입을 잘못 추론할 수 있다.

```python
df = pd.read_csv("data.csv", low_memory=False)
```

### ⑥ `dtype` — 열 데이터 타입을 직접 지정

`{열 이름: 타입}` 딕셔너리로 열마다 타입을 강제할 수 있다.

```python
df = pd.read_csv("data.csv", dtype={"번호": str, "나이": int})
# 번호 → 문자열, 나이 → 정수
```

### ⑦ `sep` — 구분자 지정

CSV가 꼭 쉼표만 쓰는 것은 아니다.

```text
이름|나이|전공
민수|21|AI
```

```python
df = pd.read_csv("data.csv", sep="|")
```

### ⑧ `usecols` — 특정 열만 가져오기

필요한 열만 읽으면 속도가 빨라진다.

```python
df = pd.read_csv("data.csv", usecols=["이름", "나이"])
```

### ⑨ `nrows` — 앞에서 몇 줄만 읽기

대용량 파일을 미리 확인할 때 쓴다.

```python
df = pd.read_csv("data.csv", nrows=3)   # 처음 3행만
```

### ⑩ `skiprows` — 특정 행 건너뛰기

```python
df = pd.read_csv("data.csv", skiprows=1)   # 첫 번째 행을 건너뜀
```

### 실제로 많이 쓰는 형태

```python
import pandas as pd

df = pd.read_csv(
    "subway.csv",
    encoding="cp949",
    index_col=0,
    low_memory=False,
)
print(df.head())
```

### 핵심 매개변수 TOP 8

| 매개변수 | 용도 |
| --- | --- |
| `header` | 열 이름 지정 |
| `names` | 열 이름 직접 설정 |
| `index_col` | 인덱스 지정 |
| `encoding` | 파일 인코딩 |
| `sep` | 구분자 |
| `usecols` | 특정 열만 가져오기 |
| `nrows` | 일부 행만 읽기 |
| `dtype` | 데이터 타입 지정 |

---

## `DataFrame.head()` / `tail()`

**기능**: 데이터프레임의 처음(또는 마지막) n개 행을 반환한다. 기본값은 5개.
파일이 매우 클 때 데이터 구조를 빠르게 확인하는 용도로 가장 많이 쓴다.

```python
import pandas as pd

data = {
    "이름": ["민수", "지은", "준호", "서연", "현우", "수진"],
    "나이": [21, 22, 23, 21, 24, 22],
    "전공": ["AI", "경영", "컴퓨터", "수학", "AI", "디자인"],
}

df = pd.DataFrame(data)

print(df.head())     # 앞 5개 행
print(df.head(3))    # 앞 3개 행
print(df.tail())     # 마지막 5개 행
```

```text
   이름  나이   전공
0 민수  21    AI
1 지은  22   경영
2 준호  23  컴퓨터
3 서연  21   수학
4 현우  24    AI
```

---

## `DataFrame.to_csv()`

**기능**: 데이터프레임을 CSV 파일로 저장한다. 분석 결과를 내보낼 때 쓴다.

```python
df.to_csv("student.csv")
```

기본적으로 인덱스도 함께 저장된다.

```text
,이름,나이,전공
0,민수,21,AI
1,지은,22,경영
2,준호,23,컴퓨터
```

### ① `index=False` — 인덱스를 저장하지 않기

```python
df.to_csv("student.csv", index=False)
```

```text
이름,나이,전공
민수,21,AI
지은,22,경영
준호,23,컴퓨터
```

> 데이터 분석에서는 거의 항상 `index=False`를 쓴다.

### ② `encoding` — 엑셀에서 한글 깨짐 방지

```python
df.to_csv("student.csv", index=False, encoding="cp949")
df.to_csv("student.csv", index=False, encoding="utf-8-sig")
```

> 한국에서 엑셀로 열 파일이라면 `utf-8-sig` 또는 `cp949`를 쓴다.

### ③ 특정 열만 저장

```python
df.to_csv("student.csv", columns=["이름", "나이"], index=False)
```

### ④ 구분자 변경

```python
df.to_csv("student.csv", sep="|", index=False)
```

```text
이름|나이|전공
민수|21|AI
지은|22|경영
준호|23|컴퓨터
```

### 가장 많이 쓰는 형태

```python
df.to_csv("result.csv", index=False, encoding="utf-8-sig")
```

### 매개변수 정리

| 매개변수 | 설명 |
| --- | --- |
| `path_or_buf` | 저장할 파일 이름 |
| `index` | 인덱스 저장 여부 |
| `encoding` | 파일 인코딩 |
| `columns` | 저장할 열 선택 |
| `sep` | 구분자 |
| `header` | 열 이름 저장 여부 |

---

## 자주 쓰는 조합

```python
import pandas as pd

df = pd.read_csv("data.csv")

# 데이터 가공
df["나이"] = df["나이"] + 1

# 결과 저장
df.to_csv("result.csv", index=False, encoding="utf-8-sig")
```

```text
CSV 읽기 → head → info → describe → groupby → to_csv
```

이 흐름이 데이터 분석에서 가장 기본이 되는 뼈대다.
