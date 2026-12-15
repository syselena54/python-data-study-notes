# 02. 웹 스크래핑에 쓰는 함수들

> 원문: [파이썬으로 웹 스크래핑 사용하기](https://syoungstory.tistory.com/10)

웹 페이지에서 표를 긁어오면 대개 **"필요한 행만 고르고(`loc`) → 태그에서 글자만 뽑고(`find`, `get_text`) →
값을 가공하고(`apply`) → 다른 표와 합치는(`merge`)"** 순서로 작업합니다.
여기서 쓰는 함수들을 한 번에 정리했습니다.

## 목차

- [`loc` — 조건으로 행·열 선택](#loc--조건으로-행열-선택)
- [`BeautifulSoup.find()`](#beautifulsoupfind)
- [`BeautifulSoup.find_all()`](#beautifulsoupfind_all)
- [`BeautifulSoup.get_text()`](#beautifulsoupget_text)
- [`DataFrame.apply()`](#dataframeapply)
- [`pandas.merge()`](#pandasmerge)
- [한눈에 정리](#한눈에-정리)

---

## `loc` — 조건으로 행·열 선택

레이블(이름) 또는 불리언 배열로 데이터프레임의 행과 열을 선택한다.
정수로 지정하면 인덱스의 레이블로 간주하고, 불리언 배열은 길이가 행·열 전체 길이와 같아야 한다.

```python
import pandas as pd

df = pd.DataFrame({
    "이름": ["철수", "영희", "민수"],
    "점수": [80, 90, 70],
})

# 점수가 80 이상인 행만 선택
result = df.loc[df["점수"] >= 80]
print(result)
```

```text
   이름  점수
0 철수  80
1 영희  90
```

```python
# 행과 열을 함께 지정
df.loc[df["점수"] >= 80, ["이름", "점수"]]
```

---

## `BeautifulSoup.find()`

**기능**: 현재 태그 아래 자식 태그 중 지정한 이름에 맞는 **첫 번째** 태그를 찾는다. 없으면 `None`.

```python
from bs4 import BeautifulSoup

html = "<div><p id='a'>안녕</p><p>반가워</p></div>"
soup = BeautifulSoup(html, "html.parser")

tag = soup.find("p", id="a")
print(tag)          # <p id="a">안녕</p>
print(tag.get_text())   # 안녕
```

| 매개변수 | 설명 |
| --- | --- |
| `id` | 찾으려는 태그의 id |
| `attrs` | 찾으려는 태그의 속성을 딕셔너리로 |
| `class_` | 찾으려는 태그의 class 속성 (파이썬 예약어라 밑줄을 붙인다) |

```python
soup.find("table", attrs={"class": "type_2"})
soup.find("td", class_="title")
```

---

## `BeautifulSoup.find_all()`

**기능**: 지정한 이름에 맞는 **모든** 태그를 찾아 리스트로 반환한다. 없으면 빈 리스트.
`find()`와 같은 매개변수를 지원하며, 뷰티풀수프 객체를 함수처럼 호출하면 자동으로 `find_all()`이 호출된다.

```python
from bs4 import BeautifulSoup

html = "<div><p>1</p><p>2</p><p>3</p></div>"
soup = BeautifulSoup(html, "html.parser")

tags = soup.find_all("p")
for t in tags:
    print(t)
```

```text
<p>1</p>
<p>2</p>
<p>3</p>
```

---

## `BeautifulSoup.get_text()`

**기능**: 태그 안의 텍스트를 반환한다. 태그가 섞여 있어도 글자만 남는다.

```python
from bs4 import BeautifulSoup

html = "<p>안녕하세요!</p>"
soup = BeautifulSoup(html, "html.parser")

print(soup.find("p").get_text())   # 안녕하세요!
```

표를 긁을 때는 보통 이렇게 쓴다.

```python
rows = []
for tr in soup.find_all("tr")[1:]:        # 첫 행(헤더)은 제외
    cells = [td.get_text(strip=True) for td in tr.find_all("td")]
    if cells:
        rows.append(cells)

df = pd.DataFrame(rows, columns=["날짜", "항목", "값"])
```

---

## `DataFrame.apply()`

**기능**: 데이터프레임의 행 또는 열에 지정한 함수를 적용한다.
**첫 번째 매개변수**: 적용할 함수.
**`axis`**: `0`이면 각 열에(기본값), `1`이면 각 행에 적용한다.

```python
import pandas as pd

df = pd.DataFrame({"숫자": [1, 2, 3]})

df["결과"] = df["숫자"].apply(lambda x: x * 2)
print(df)
```

```text
   숫자  결과
0   1    2
1   2    4
2   3    6
```

```python
# 행 단위로 여러 열을 함께 쓰는 함수
df.apply(lambda row: row["국어"] + row["영어"], axis=1)
```

> 문자열 전처리에는 `df["열"].str.replace()` 같은 `.str` 접근자가 더 빠르고 편하다.
> `apply`는 열 간 계산처럼 행 전체가 필요할 때 쓴다.

---

## `pandas.merge()`

**기능**: 두 데이터프레임(또는 시리즈)을 공통 열 기준으로 합친다.
**첫 번째·두 번째 매개변수**: 합칠 데이터프레임.

```python
import pandas as pd

df1 = pd.DataFrame({"이름": ["철수", "영희"], "나이": [20, 22]})
df2 = pd.DataFrame({"이름": ["철수", "영희"], "점수": [90, 95]})

result = pd.merge(df1, df2, on="이름", how="inner")
print(result)
```

```text
   이름  나이  점수
0 철수  20  90
1 영희  22  95
```

| 매개변수 | 설명 |
| --- | --- |
| `on` | 합칠 기준 열 |
| `how` | `inner`(교집합), `left`, `right`, `outer`(합집합) |
| `left_on`, `right_on` | 기준 열 이름이 서로 다를 때 각각 지정 |
| `left_index`, `right_index` | 인덱스를 기준으로 합칠 때 |

```python
# 열 이름이 다를 때
pd.merge(orders, customers, left_on="고객번호", right_on="id", how="left")
```

> `how`를 지정하지 않으면 `inner`가 되어, 한쪽에만 있는 행이 사라진다.
> 데이터가 줄었다면 십중팔구 이것 때문이다.

---

## 한눈에 정리

| 함수 | 기능 | 핵심 포인트 | 예시 |
| --- | --- | --- | --- |
| `loc` | 조건으로 데이터 선택 | 조건식으로 행/열 선택 | `df.loc[df["점수"] > 80]` |
| `find()` | 태그 하나 찾기 | 첫 번째 요소만 반환 | `soup.find("p")` |
| `find_all()` | 태그 여러 개 찾기 | 리스트로 반환 | `soup.find_all("p")` |
| `get_text()` | 텍스트 추출 | 태그 안 내용만 | `tag.get_text()` |
| `apply()` | 함수 적용 | 행/열 또는 값에 함수 적용 | `df["점수"].apply(lambda x: x*2)` |
| `merge()` | 데이터 합치기 | 공통 열 기준 결합 | `pd.merge(df1, df2, on="이름")` |

### 스크래핑 기본 순서

```python
import requests
import pandas as pd
from bs4 import BeautifulSoup

resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
resp.encoding = "euc-kr"                  # 사이트에 따라 필요
soup = BeautifulSoup(resp.text, "html.parser")

rows = []
for tr in soup.select("table tbody tr"):
    cells = [td.get_text(strip=True) for td in tr.find_all("td")]
    if cells:
        rows.append(cells)

df = pd.DataFrame(rows)
df = df.loc[df[2] != ""]                  # 필요 없는 행 걸러내기
df[2] = df[2].apply(lambda v: v.replace(",", "")).astype(int)
print(df.head())
```
