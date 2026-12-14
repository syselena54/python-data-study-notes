# 03. 맷플롯립 기본 요소 알아보기

> 원문: [맷플롯립 기본 요소 알아보기](https://syoungstory.tistory.com/15)

Matplotlib의 그림은 **Figure(도화지)** 와 **Axes(그래프 한 칸)** 로 이루어집니다.
`plt.xxx()` 방식은 "현재 Axes에 그리기"의 축약이고, `ax.set_xxx()` 방식은 "이 Axes에 직접 설정"입니다.
여러 그래프를 다룰 때는 `subplots()` + `axes[]` 쪽이 훨씬 명확합니다.

## 목차

- [`matplotlib.pyplot.figure()`](#matplotlibpyplotfigure)
- [`matplotlib.pyplot.subplots()`](#matplotlibpyplotsubplots)
- [`Axes.set_xscale()` / `set_yscale()`](#axesset_xscale--set_yscale)
- [`Axes.set_title()`](#axesset_title)
- [`Axes.set_xlabel()` / `set_ylabel()`](#axesset_xlabel--set_ylabel)
- [함수 요약](#함수-요약)

---

## `matplotlib.pyplot.figure()`

**기능**: 피겨(도화지) 객체를 만들어 반환한다.

| 매개변수 | 설명 |
| --- | --- |
| `figsize` | (너비, 높이) 튜플, **단위는 인치**. 기본값 `(6, 4)` |
| `dpi` | 해상도. 기본값 `72` |

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 4), dpi=100)

plt.plot([1, 2, 3], [10, 20, 30])
plt.title("Figure Example")

plt.show()
```

> 화면에서 볼 때는 `figsize`가, 저장할 때는 `dpi`가 품질을 좌우한다.
> `dpi=300`으로 저장하면 인쇄·보고서용으로 충분하다.

```python
# 저장까지 함께
fig = plt.figure(figsize=(8, 4), dpi=100)
plt.plot([1, 2, 3], [10, 20, 30])
fig.savefig("output.png", dpi=300, bbox_inches="tight")
```

---

## `matplotlib.pyplot.subplots()`

**기능**: 피겨와 서브플롯(Axes)을 한 번에 만들어 반환한다.

| 매개변수 | 설명 |
| --- | --- |
| 첫 번째 | 행 개수 |
| 두 번째 | 열 개수 |
| `figsize` | 피겨 크기 (인치) |
| `sharex` / `sharey` | 축을 공유 |
| `squeeze` | `False`면 1행·1열일 때도 배열로 반환 |

```python
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(8, 4))

axes[0].plot([1, 2, 3], [1, 4, 9])
axes[0].set_title("제곱")

axes[1].plot([1, 2, 3], [9, 4, 1])
axes[1].set_title("역순")

plt.tight_layout()
plt.show()
```

```python
# 2행 2열이면 axes 가 2차원 배열이 된다
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
axes[0][0].plot(x, y1)
axes[0][1].plot(x, y2)
axes[1][0].bar(labels, y3)
axes[1][1].hist(y4, bins=20)
```

---

## `Axes.set_xscale()` / `set_yscale()`

**기능**: 서브플롯의 x축·y축 스케일을 지정한다. `'log'`를 주면 로그 스케일.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()

ax.plot([1, 10, 100], [1, 2, 3])
ax.set_xscale("log")

plt.show()
```

```python
# 두 축 모두 로그
ax.set_xscale("log")
ax.set_yscale("log")
```

---

## `Axes.set_title()`

**기능**: 서브플롯의 제목을 설정한다.
**첫 번째 매개변수**: 제목 문자열.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [10, 20, 30])

ax.set_title("그래프 제목", fontsize=14, fontweight="bold", pad=12)

plt.show()
```

> 여러 서브플롯 전체의 제목은 `fig.suptitle("전체 제목")`으로 단다.

---

## `Axes.set_xlabel()` / `set_ylabel()`

**기능**: 서브플롯의 축 이름을 지정한다.
**첫 번째 매개변수**: 축 이름 문자열.

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3], [10, 20, 30])

ax.set_xlabel("X축", labelpad=8)
ax.set_ylabel("Y축", labelpad=8)

plt.show()
```

> `labelpad`는 축 이름과 눈금 숫자 사이의 여백이다.
> 제목·축 이름이 잘리면 `plt.tight_layout()` 또는 `bbox_inches="tight"`를 쓴다.

---

## 함수 요약

| 함수 | 기능 | 주요 매개변수 | 핵심 포인트 |
| --- | --- | --- | --- |
| `figure()` | 전체 그림 생성 | `figsize`, `dpi` | 그래프 전체 크기 설정 |
| `subplots()` | 여러 그래프 생성 | 행, 열, `figsize` | `fig` + `axes` 반환 |
| `set_xscale()` | x축 스케일 변경 | `'log'` | 로그 스케일 |
| `set_yscale()` | y축 스케일 변경 | `'log'` | 로그 스케일 |
| `set_title()` | 제목 설정 | 문자열 | 그래프 제목 |
| `set_xlabel()` | x축 이름 | 문자열 | 축 이름 지정 |
| `set_ylabel()` | y축 이름 | 문자열 | 축 이름 지정 |

### pyplot 방식과 Axes 방식 비교

```python
# pyplot 방식 - 현재 Axes 에 그린다
plt.figure(figsize=(8, 4))
plt.plot(x, y)
plt.title("제목")
plt.xlabel("X")
plt.show()

# Axes 방식 - 여러 그래프를 다룰 때 명확하다
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, y)
ax.set_title("제목")
ax.set_xlabel("X")
plt.show()
```

| pyplot | Axes |
| --- | --- |
| `plt.title()` | `ax.set_title()` |
| `plt.xlabel()` | `ax.set_xlabel()` |
| `plt.xlim()` | `ax.set_xlim()` |
| `plt.xticks()` | `ax.set_xticks()` |
| `plt.legend()` | `ax.legend()` |
| `plt.xscale()` | `ax.set_xscale()` |
