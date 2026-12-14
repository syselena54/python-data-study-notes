# 04. 선 그래프와 막대 그래프 그리기

> 원문: [선 그래프와 막대 그래프 그리기](https://syoungstory.tistory.com/16)

`plot()`과 `bar()`는 가장 많이 쓰는 두 함수입니다.
여기에 제목·축 이름·눈금·주석을 붙이는 방법과, 이미지 파일을 읽고 저장하는 함수까지 함께 정리했습니다.

## 목차

- [`matplotlib.pyplot.plot()`](#matplotlibpyplotplot)
- [제목·축 이름](#제목축-이름)
- [`matplotlib.pyplot.xticks()`](#matplotlibpyplotxticks)
- [`matplotlib.pyplot.annotate()`](#matplotlibpyplotannotate)
- [`bar()` / `barh()`](#bar--barh)
- [이미지 읽기·출력·저장](#이미지-읽기출력저장)
- [함수 요약](#함수-요약)

---

## `matplotlib.pyplot.plot()`

**기능**: 선 그래프를 그린다.
**첫 번째·두 번째 매개변수**: x축 값, y축 값.
**세 번째 매개변수**: 포맷 문자열(마커 + 선 스타일 + 색).

```python
import matplotlib.pyplot as plt

x = [1, 2, 3]
y = [10, 20, 15]

plt.plot(x, y, "o--r")
plt.show()
```

| 매개변수 | 설명 |
| --- | --- |
| `marker` | 점 모양 (`'o'`, `'^'`, `'.'`, `'s'`) |
| `linestyle` (`ls`) | `'-'`실선, `'--'`파선, `'-.'`쇄선, `':'`점선 |
| `color` (`c`) | `'red'`, `'#0EA5E6'`, `'r'` |
| `linewidth` (`lw`) | 선 두께 |
| `markersize` (`ms`) | 마커 크기 |
| `label` | 범례에 표시될 이름 |

### 포맷 문자열

`'o:y'`는 **동그라미 마커 + 노란색 점선**이라는 뜻이다. 순서는 `[marker][linestyle][color]`.

```python
plt.plot([1, 2, 3], [10, 20, 30], "o:y")
```

### 자주 쓰는 조합

```python
plt.plot(x, y, "o-",
         color="#0EA5E6",
         linewidth=2.5,
         markersize=8,
         markerfacecolor="white",
         markeredgewidth=2,
         label="revenue")
plt.legend()
```

---

## 제목·축 이름

| 함수 | 역할 |
| --- | --- |
| `plt.title()` | 그래프 제목 |
| `plt.xlabel()` | x축 이름 |
| `plt.ylabel()` | y축 이름 |

```python
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [10, 20, 30])

plt.title("그래프 제목", fontsize=15, fontweight="bold", pad=15)
plt.xlabel("X축", labelpad=10)
plt.ylabel("Y축", labelpad=10)

plt.show()
```

- `pad` : 제목과 그래프 영역 사이 여백
- `labelpad` : 축 이름과 눈금 숫자 사이 여백
- `loc` : `plt.title(..., loc="left")`처럼 제목 위치 지정

---

## `matplotlib.pyplot.xticks()`

**기능**: x축의 눈금 위치와 레이블을 지정한다.

- **첫 번째 매개변수**: 눈금 위치 리스트. 빈 리스트 `[]`를 주면 눈금을 모두 지운다.
- **두 번째 매개변수**: 눈금에 표시할 레이블. 생략하면 첫 번째 값이 레이블이 된다.

```python
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [10, 20, 30])

plt.xticks([1, 2, 3], ["A", "B", "C"])
plt.show()
```

```python
plt.xticks(rotation=0)     # 글자를 눕히지 않고 세우기
plt.xticks([])             # 눈금 숨기기
plt.yticks([0, 50, 100])   # y축 눈금
```

---

## `matplotlib.pyplot.annotate()`

**기능**: 지정한 좌표에 텍스트를 출력한다. 최댓값·최솟값을 강조할 때 유용하다.

- **첫 번째 매개변수**: 표시할 문자열
- **두 번째 매개변수**: 텍스트가 가리킬 데이터 포인트 `(x, y)`

| 매개변수 | 설명 |
| --- | --- |
| `xytext` | 텍스트를 표시할 좌표. 생략하면 `xy`와 같은 위치 |
| `xycoords` | `xy`의 좌표계 (기본 `'data'`). `'figure points'`, `'figure pixels'` 등 |
| `textcoords` | `xytext`의 좌표계 (기본은 `xycoords` 값). `'offset points'`, `'offset pixels'` |
| `fontsize` | 글자 크기 |
| `ha` | 수평 정렬 (`'right'` 기본, `'center'`, `'left'`) |
| `va` | 수직 정렬 (`'baseline'` 기본, `'center'`, `'top'`, `'bottom'`) |
| `color` | 글자 색 |
| `arrowprops` | 화살표 표시 |

```python
import matplotlib.pyplot as plt

x = [1, 2, 3]
y = [10, 20, 15]

plt.plot(x, y)

plt.annotate(
    "최대값",
    (2, 20),                    # 가리킬 점
    xytext=(2, 25),             # 글자를 놓을 위치
    xycoords="data",
    textcoords="data",
    fontsize=12,
    ha="center",
    va="bottom",
    color="blue",
    arrowprops=dict(arrowstyle="->", color="gray"),
)

plt.show()
```

---

## `bar()` / `barh()`

### `matplotlib.pyplot.bar()`

**기능**: 세로 막대 그래프.
**첫 번째 매개변수**: x 좌표. **두 번째 매개변수**: 막대의 높이.

| 매개변수 | 설명 |
| --- | --- |
| `width` | 막대 두께 (기본 0.8) |
| `color`, `edgecolor`, `linewidth` | 색·테두리 |
| `label` | 범례 이름 |
| `bottom` | 누적 그래프의 시작 높이 |

```python
import matplotlib.pyplot as plt

x = ["A", "B", "C"]
y = [10, 20, 15]

plt.bar(x, y, width=0.5, color="green", edgecolor="black", linewidth=1.2)
plt.show()
```

### `matplotlib.pyplot.barh()`

**기능**: 가로 막대 그래프.
**첫 번째 매개변수**: y 좌표. **두 번째 매개변수**: 막대의 길이.

| 매개변수 | 설명 |
| --- | --- |
| `height` | 막대 두께 (기본 0.8) |
| `color` | 막대 색 |

```python
plt.barh(x, y, height=0.5, color="orange")
plt.show()
```

> 가로 막대는 항목 이름이 길 때 훨씬 읽기 좋다.
> 범주가 8개를 넘으면 `barh()`로 바꾸는 것을 권한다.

### 누적 막대 그래프

```python
plt.bar(x, y1, label="2025")
plt.bar(x, y2, bottom=y1, label="2026")
plt.legend()
```

---

## 이미지 읽기·출력·저장

### `matplotlib.pyplot.imread()`

**기능**: 이미지 파일을 NumPy 배열로 읽는다.
**첫 번째 매개변수**: 이미지 파일 이름.

### `matplotlib.pyplot.imshow()`

**기능**: 이미지를 출력한다.
**첫 번째 매개변수**: NumPy 배열 또는 Pillow 이미지 객체.
**`aspect`**: 기본 `'equal'`은 원본 비율 유지, `'auto'`는 피겨에 맞춰 조정.

```python
import matplotlib.pyplot as plt

img = plt.imread("example.png")
plt.imshow(img, aspect="auto")
plt.axis("off")
plt.show()
```

### `matplotlib.pyplot.imsave()`

**기능**: NumPy 배열을 이미지 파일로 저장한다. 확장자에 따라 포맷이 결정된다.

```python
import matplotlib.pyplot as plt
import numpy as np

data = np.random.rand(10, 10)
plt.imsave("test.png", data)
```

### `matplotlib.pyplot.savefig()`

**기능**: 현재 그린 그래프를 이미지로 저장한다.
**첫 번째 매개변수**: 저장할 파일 이름. **`dpi`**: 저장 해상도(기본은 피겨의 dpi).

```python
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [10, 20, 30])
plt.savefig("graph.png", dpi=200, bbox_inches="tight")
plt.show()
```

> `savefig()`는 `show()`보다 **먼저** 호출해야 한다. `show()` 뒤에는 피겨가 비워져 빈 파일이 저장된다.

---

## 함수 요약

| 함수 | 기능 | 주요 매개변수 | 핵심 포인트 |
| --- | --- | --- | --- |
| `plot()` | 선 그래프 | `marker`, `linestyle`, `color` | 포맷 문자열 중요 |
| `title()` | 제목 | 문자열, `pad` | 그래프 제목 |
| `xlabel()` | x축 이름 | 문자열, `labelpad` | 축 이름 |
| `ylabel()` | y축 이름 | 문자열, `labelpad` | 축 이름 |
| `xticks()` | 눈금 설정 | 위치, 라벨, `rotation` | 커스텀 눈금 |
| `annotate()` | 주석 추가 | `xy`, `xytext`, `ha`, `va` | 위치/정렬 중요 |
| `bar()` | 세로 막대 | `width`, `color` | 막대 두께 |
| `barh()` | 가로 막대 | `height`, `color` | 가로 막대 |
| `imread()` | 이미지 읽기 | 파일명 | 배열 반환 |
| `imshow()` | 이미지 출력 | `aspect` | 비율 조정 |
| `imsave()` | 이미지 저장 | 파일명, 데이터 | 배열 → 이미지 |
| `savefig()` | 그래프 저장 | `dpi`, `bbox_inches` | `show()` 전에 호출 |
