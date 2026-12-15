# 03. 파이썬으로 API 사용하기

> 원문: [파이썬으로 API 사용하기](https://syoungstory.tistory.com/9)

공공데이터포털 같은 곳은 CSV 파일 대신 **API**로 데이터를 제공합니다.
API 응답은 대부분 JSON 또는 XML이므로, "JSON ↔ 파이썬 객체" 변환과 XML 파싱, HTTP 요청 함수를 알아 두면 됩니다.

## 목차

- [JSON 다루기](#json-다루기)
- [XML 다루기](#xml-다루기)
- [HTTP 요청](#http-요청)
- [전체 흐름 예시](#전체-흐름-예시)

---

## JSON 다루기

### `json.dumps()`

**기능**: 파이썬 객체를 JSON 문자열로 변환한다.
**첫 번째 매개변수**: 변환할 파이썬 객체.
**`ensure_ascii`**: 기본값 `True`는 아스키 외 문자를 `\uXXXX`로 이스케이프한다.
한글을 그대로 보고 싶으면 `False`.

```python
import json

data = {"이름": "민수", "나이": 21}

print(json.dumps(data))                      # {"\uc774\ub984": "\ubbfc\uc218", "\ub098\uc774": 21}
print(json.dumps(data, ensure_ascii=False))  # {"이름": "민수", "나이": 21}
print(json.dumps(data, ensure_ascii=False, indent=2))   # 보기 좋게 들여쓰기
```

### `json.loads()`

**기능**: JSON 문자열을 파이썬 객체로 변환한다.
**첫 번째 매개변수**: 변환할 JSON 문자열(또는 파일 경로).

```python
import json

text = '{"이름": "민수", "나이": 21, "취미": ["코딩", "독서"]}'
data = json.loads(text)

print(data["이름"])      # 민수
print(data["취미"][0])   # 코딩
print(type(data))        # <class 'dict'>
```

### `pandas.read_json()`

**기능**: JSON 문자열(또는 파일 경로)을 판다스 시리즈나 데이터프레임으로 변환한다.

```python
import pandas as pd

df = pd.read_json("data.json")
# 또는 문자열에서 바로
df = pd.read_json(text)
```

> 중첩이 깊은 JSON은 `pd.json_normalize(data)`로 펼치는 편이 편하다.
> `read_json`은 최상위가 리스트/딕셔너리로 깔끔할 때 잘 동작한다.

### JSON 정리

| 함수 | 방향 | 결과 |
| --- | --- | --- |
| `json.dumps(obj)` | 파이썬 → 문자열 | `str` |
| `json.loads(text)` | 문자열 → 파이썬 | `dict` / `list` |
| `pd.read_json(...)` | JSON → 표 | `DataFrame` |

---

## XML 다루기

### `xml.etree.ElementTree.fromstring()`

**기능**: XML 문자열을 분석해 `Element` 객체로 반환한다.
**첫 번째 매개변수**: 변환할 XML 문자열.

```python
import xml.etree.ElementTree as ET

xml_text = """
<items>
  <item><name>사과</name><price>1000</price></item>
  <item><name>바나나</name><price>2500</price></item>
</items>
"""

root = ET.fromstring(xml_text)
print(root.tag)          # items
```

### `Element.findtext()`

**기능**: 지정한 태그 이름과 맞는 **첫 번째** 자식 엘리먼트의 텍스트를 반환한다.
**첫 번째 매개변수**: 찾으려는 태그 이름.

```python
first = root.find("item")
print(first.findtext("name"))      # 사과
```

### `Element.findall()`

**기능**: 지정한 태그 이름과 맞는 **모든** 자식 엘리먼트를 리스트로 반환한다.

```python
for item in root.findall("item"):
    name = item.findtext("name")
    price = int(item.findtext("price"))
    print(name, price)
```

```text
사과 1000
바나나 2500
```

> 실제 공공데이터 API 응답은 태그 앞에 `{http://...}` 같은 네임스페이스가 붙는다.
> 그럴 때는 `root.findall(".//item")` 이나 `iter()`로 전체를 훑는 편이 간단하다.

---

## HTTP 요청

### `requests.get()`

**기능**: HTTP GET 방식으로 URL을 호출하고 `Response` 객체를 반환한다.
**첫 번째 매개변수**: 호출할 URL.

```python
import requests

resp = requests.get("https://api.example.com/data")
print(resp.status_code)   # 200 이면 정상
```

`params`를 쓰면 쿼리 문자열을 직접 만들지 않아도 된다.

```python
params = {
    "serviceKey": "발급받은_인증키",
    "pageNo": 1,
    "numOfRows": 100,
    "type": "json",
}
resp = requests.get("https://apis.data.go.kr/.../getList", params=params)
resp.raise_for_status()     # 4xx·5xx 면 예외를 발생시킨다
```

### `Response.json()`

**기능**: 응답받은 JSON 문자열을 파이썬 객체로 변환해 반환한다.

```python
data = resp.json()
print(data.keys())

items = data["response"]["body"]["items"]["item"]
print(len(items), "건")
```

### HTTP 요청 정리

| 함수 | 기능 |
| --- | --- |
| `requests.get(url)` | GET 요청 |
| `Response.status_code` | 응답 코드 |
| `Response.text` | 응답 본문(문자열) |
| `Response.json()` | JSON 응답 → 파이썬 객체 |

---

## 전체 흐름 예시

JSON API를 호출해 데이터프레임으로 만드는 가장 흔한 형태입니다.

```python
import pandas as pd
import requests

URL = "https://api.example.com/items"

resp = requests.get(URL, params={"page": 1, "size": 100}, timeout=10)
resp.raise_for_status()

data = resp.json()

# 응답 구조: {"items": [{"name": ..., "price": ...}, ...]}
df = pd.DataFrame(data["items"])
print(df.head())
print(df.dtypes)

df["price"] = df["price"].astype(int)
df.to_csv("items.csv", index=False, encoding="utf-8-sig")
```

XML API라면 마지막 부분만 이렇게 바뀝니다.

```python
import xml.etree.ElementTree as ET

root = ET.fromstring(resp.text)
rows = [
    {"name": e.findtext("name"), "price": e.findtext("price")}
    for e in root.findall(".//item")
]
df = pd.DataFrame(rows)
```

### 체크리스트

- 인증키는 코드에 그대로 넣지 말고 환경변수(`os.environ`)로 빼 두기
- 호출 제한(일일 트래픽) 확인 — `time.sleep()`으로 간격 두기
- `resp.raise_for_status()`로 실패를 조용히 넘기지 않기
- 응답 구조를 모를 때는 `print(resp.text[:1000])`으로 먼저 눈으로 확인
