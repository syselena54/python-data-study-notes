# Pandas 강의노트 — 자료구조부터 피벗 테이블까지

`first-repository2` 저장소의 `cc` 파일은 여러 파일이 한 덩어리로 붙어 노트북으로 열리지 않던 원본입니다.
그중 **JSON 노트북 두 개(NumPy 1~2장, Pandas 6~8장)를 걷어내고 남은 텍스트 부분**을 옮겨 정리한 강의노트로,
원본 흐름 그대로 1장(Series·DataFrame)에서 11장(피벗 테이블)까지 이어집니다.
설명 주석은 읽기 좋게 풀어 쓰고, 실행 코드는 원본 그대로 살렸습니다.

> 노션에서 복사한 흔적(`\[`, `&#x20;`, `<# 제목>` 등)은 되돌렸고,
> 실행에 지장을 주는 오타 두 곳(`sep='\\t'` → `sep='\t'`, 쉼표가 겹친 `read_csv('sample.csv',, header=0)` 줄)만 손봤습니다.

| 장 | 내용 |
| --- | --- |
| 1 | 판다스 시작하기 — Series와 DataFrame |
| 2 | 행과 열의 기본 처리 |
| 3 | 파일 불러오기와 저장하기 |
| 4 | 데이터 확인하기 — info() · describe() |
| 5 | 결측치 처리 |
| 6 | 데이터 값 변환 — map · replace · apply · applymap |
| 7 | 데이터 정렬 — sort_values · sort_index |
| 8 | 데이터 병합 — concat · merge · join |
| 9 | 그룹화 및 집계 — groupby · agg |
| 10 | 그룹 기반 변환 및 필터링 — transform · filter |
| 11 | 다차원 데이터 요약과 피벗 테이블 — pivot_table() |

---

## 1. 판다스 시작하기 — Series와 DataFrame

```python
import pandas as pd
```

**Series**

```python
s1 = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
```

### 1.1 Series 객체 만들기

```python
import numpy as np

s3 = pd.Series(np.random.randn(3), index=['a', 'b', 'c'])

print('values:', s3.values), print('='*50)

print('index:', s3.index), print('='*50)

dict_data ={'IVE': 6, 'H2H': 8, 'fromis_9': 5}

s4 = pd.Series(dict_data)

s = pd.Series(np.random.randn(4), index=['a', 'b', 'c', 'd'])

print(s.values), print(s['a']), print(s[0]), print(s[:2]), print(s + 10), print(s > 0), print(s.mean()), print(np.exp(s))
```

### 1.2 DataFrame 만들기

```python
data1 = {'name': ['Wonyoung', 'Hayoung', 'Ian'],
         'age': [22, 29, 17],
         'group': ['IVE', 'fromis_9', 'H2H']}

df1 = pd.DataFrame(data1,index = ['rank1', 'rank2', 'rank3'])

print(df1), print(df1.values), print(df1.columns), print(df1.index)

arr = np.array([[1,2,3],[4,5,6]])

df4 = pd.DataFrame(arr, columns=['A','B','C'], index=['row1','row2'])

data3 = {'one': pd.Series([1, 2, 3], index=['a', 'b', 'c']),
         'two': pd.Series([1, 2, 3], index=['a', 'b', 'c'])}

df3 = pd.DataFrame(data3)

data_columns = {('IVE', 'Liz'): ['Jeju', 22],
                ('IVE', 'Rei'): ['Nagoya', 23],
                ('AESPA', 'Winter'): ['Busan', 26]}

index = ['place', 'age']

df = pd.DataFrame(data_columns, index = index)
```

## 2. 행과 열의 기본 처리

```python
data = {'one': [1, 2, 3],
        'two': [2, 4, 6],
        'thr': [3, 6, 9]}

index = ['a', 'b', 'c']

df = pd.DataFrame(data, index = index)
```

**.loc (label-based location) 속성 -> 라벨 기반 선택**

단일 열 선택 a = df['one'], a = df.loc[:, 'one']

여러 열 선택 b = df[['one', 'thr']], b = df.loc[:, ['one','thr']]

- 라벨로 슬라이싱을 할 경우, 마지막 라벨 포함함

**.iloc (integer-location) 속성 -> 위치 기반 선택 (정수 index)**

```python
c = df.iloc[:, 0]

d = df.iloc[:, [0, 2]]
```

**2-1. .loc 속성을 이용한 행 선택 (라벨 기반)**

단일 행 선택 a = df.loc['a']

(순서 바뀐) 여러 행 선택 b = df.loc[['a', 'c', 'b']]

슬라이싱 (라벨 범위) c = df.loc['a':'b']

특정 행 + 특정 열 선택 d = df.loc['a', ['two', 'thr']]

```python
data = {'name': ['Wonyoung', 'Hayoung', 'Ian'],
        'age': [22, 29, 17],
        'group': ['IVE', 'fromis_9', 'H2H']}

df = pd.DataFrame(data)

print(df['age'] > 25), print(df[df['age'] > 25]  )

print(df[(df['age'] < 25) | (df['group'] == 'fromis_9')])
```

**3. 열 추가**

```python
data = {'one': [1, 2, 3],
        'two': [2, 4, 6],
        'thr': [3, 6, 9]}

df = pd.DataFrame(data)
```

- **3.1 리스트 또는 넘파이 배열을 추가**

```python
df['four'] = [4, 8, 12]
```

- **3.2 시리즈(Series)를 추가**

```python
df['five'] = pd.Series([5, 10, 15], index=[2, 0, 1])
```

- **3.4 기존 열을 연산하여 (새로운 결과를) 추가**

```python
df['sum'] = df['one'] + df['five']
```

- **3.5 조건을 이용해 열 추가**

```python
df['pass'] = df['sum'] >= 7
```

- **3.6 주의) 새로운 열 이름이 기존과 같으면 덮어쓰기(overwrite) 됨**

```python
df['one'] = 1

print(df)
```

- **3.7 df.insert() 메소드**

```python
df.insert(1, 'new_col', [0, 2, 4])
```

**같은 이름의 열이 있을 경우, 에러 발생**

**df.insert(0, 'two', [0, 1, 2])**

allow_duplicates=True로 에러 해결

```python
df.insert(0, 'two', [0, 1, 2], allow_duplicates=True)
```

**4. 행 추가**

단일 행 추가: df.loc[new_index] = values // pd.concat() 사용

**여러 행 추가: pd.concat() 사용**

- **4.1 .loc를 이용해 새로운 index로 추가**

- 새 인덱스가 기존에 없으면 자동으로 새로운 행이 추가

- 새 인덱스가 이미 존재하는 인덱스라면 기존 데이터가 수정됨

```python
df.loc['new1'] = [4, 8, 12]

df.loc[1] = 1

df.loc['1'] = 1
```

- **4.2 딕셔너리를 이용해 행 추가: 딕셔너리 키가 열 이름과 매칭**

```python
df.loc['new2'] = {'one':5, 'thr':15, 'two':10}
```

- **4.3 concat을 이용한 행 추가**

- 단일 행을 DataFrame으로 만들어 추가

```python
new3 = pd.DataFrame({'one':[6], 'two':[12], 'thr': [18]})

df1 = pd.concat([df, new3])

df2 = pd.concat([df, new3], ignore_index = True)
```

- 여러 행을 한 번에 추가

```python
new4 = pd.DataFrame({'one': [7, 8],
                     'two': [14, 16],
                     'thr': [21, 24]})

df = pd.concat([df, new4])
```

**5. 열 삭제**

```python
data = {'name': ['Wonyoung', 'Hayoung', 'Ian'],
        'age': [23, 30, 18],
        'group': ['IVE', 'fromis_9', 'H2H']}

df = pd.DataFrame(data)
```

- **5.1 단일 열 삭제 (axis=0 기본 값을 '1'로 바꿔야 함)**

```python
df1 = df.drop('age', axis=1)
```

- **5.2 여러 열 삭제**

```python
df = pd.DataFrame(data)

df.drop(['age', 'group'], axis=1, inplace = True)
```

- **5.3 columns 파라미터 사용**

```python
df.drop(columns='age', inplace = True)

df.drop(columns=['age', 'group'], inplace = True)
```

**6. 행 삭제 (인덱스 지정시)**

```python
data = {'name': ['Wonyoung', 'Hayoung', 'Ian'],
        'age': [23, 30, 18],
        'group': ['IVE', 'fromis_9', 'H2H']}

index = ['rank1', 'rank2', 'rank3']

df = pd.DataFrame(data, index = index)
```

- **6.1 단일 행 삭제 : axis=0 (기본 값) -> 행 삭제**

```python
df.drop('rank2', inplace = True)
```

- **6.2 여러 행 삭제**

```python
df.drop(['rank2', 'rank3'], inplace = True)
```

- **6.3 index 파라미터 사용**

```python
df.drop(index='rank2', inplace = True)

df.drop(index=['rank2', 'rank3'], inplace = True)
```

- **6.4 단일 행 삭제 : axis=0 (기본 값) -> 행 삭제**

```python
df.drop(0, inplace = True)
```

- **6.5 여러 행 삭제**

```python
df.drop([1, 2], inplace = True)
```

## 3. 파일 불러오기와 저장하기

### 3.1 CSV 파일 불러오기

만약 오류가 난다면...?

```python
import os

print(os.getcwd())      # 현재 작업 폴더

print(os.listdir())     # 현재 폴더 안의 파일 목록
```

```bash
pip install pandas numpy
```

1. header 옵션으로 데이터프레임의 열 이름으로 사용할 행 지정

```python
df = pd.read_csv('sample.csv', header=0) # 기본값 header = 0
```

**헤더 이전 행은 데이터프레임에서 모두 제외됨**

```python
df = pd.read_csv('sample.csv', header=1)
```

**파일에 header가 없을 경우**

```python
df = pd.read_csv('sample.csv', header=None)
```

2. index_col 옵션으로 데이터프레임의 행 인덱스가 되는 열 지정

기본값 index_col=None (인덱스 지정하지 않음)

```python
df = pd.read_csv('sample.csv', index_col=None)

df = pd.read_csv('sample.csv', index_col='c0')
```

**3. 구분자 변경**

```python
df = pd.read_csv('sample_tab.csv', sep='\t')

df = pd.read_csv('sample_space.csv', sep=' ')
```

**4. 열 선택하여 불러오기**

```python
df = pd.read_csv('sample.csv', usecols=['c1','c2'])
```

**사용자가 직접 헤더 (열이름) 설정**

단, 파일의 첫 줄(c0, c1...)을 일반 데이터(첫 번째 행)로 취급

```python
df = pd.read_csv('sample.csv', names=['A','B','C','D'])

df = pd.read_csv('sample.csv', names=['A','B','C','D','E'])
```

names가 실제 데이터 열보다 작을 경우, 오른쪽 열에 몰아주고,

**남는 왼쪽 열들은 인덱스로 밀어버림**

```python
df = pd.read_csv('sample.csv', names=['A','B','C'])
```

인코딩 문제 해결 -> 한글 데이터는 아래 옵션을 자주 사용

```python
df = pd.read_csv('sample_korean.csv', encoding='utf-8')

df = pd.read_csv('sample_korean.csv', encoding='cp949')
```

- usecols 옵션으로 특정 열은 선택 가능하지만,

- 특정 행을 선택해서 읽는 옵션은 없음

다만, 파일을 읽은 (read_csv) 후, Pandas에서 행을 선택할 수 있음

**행 0~1만 선택**

```python
df_rows = df.iloc[0:2]
```

**또는 조건으로 선택**

```python
df_rows = df[df['c1'] > 2]
```

**read_csv에서 "행 관련 옵션"이 있긴 함**

- nrows=  : 위에서부터 몇 행만 읽기

```python
df = pd.read_csv('sample.csv', nrows=2)
```

- skiprows= : 특정 행 건너뛰기 (헤더가 0번째 row로 간주됨)

```python
df = pd.read_csv('sample.csv', skiprows=[0, 2], header=None)
```

### 3.2 Excel 파일 불러오기

만약 오류가 난다면..?

```python
import os

print(os.getcwd())      # 현재 작업 폴더

print(os.listdir())     # 현재 폴더 안의 파일 목록
```

```bash
pip install openpyxl
```

1. sheet_name 옵션: 어떤 시트를 읽을지 지정

- **1.1 기본값: 첫 번째 시트 읽기 (sheet_name=0 이 기본값)**

```python
df = pd.read_excel('남북한발전전력량.xlsx')
```

df = pd.read_excel('남북한발전전력량.xlsx', sheet_name=0)

- **1.2 시트 이름으로 읽기**

```python
df2 = pd.read_excel('남북한발전전력량.xlsx', sheet_name='data2')
```

- **1.3 여러 시트 한 번에 읽기 (딕셔너리 형태로 한꺼번에 가져옴)**

```python
df3 = pd.read_excel('남북한발전전력량.xlsx', sheet_name=['data1', 'data2'])
```

- **1.4 모든 시트 읽기**

```python
df4 = pd.read_excel('남북한발전전력량.xlsx', sheet_name=None)
```

2. header 옵션 : 열 이름 지정 (CSV와 동일하게 적용됨)

- **2.1 기본**

```python
df = pd.read_excel('남북한발전전력량.xlsx', header=0)
```

- **2.2 두 번째 행을 헤더로 사용**

```python
df2 = pd.read_excel('남북한발전전력량.xlsx', header=1)
```

- **2.3 헤더 없는 엑셀**

```python
df3 = pd.read_excel('남북한발전전력량.xlsx', header=None)
```

3. index_col 옵션 : 특정 열을 인덱스로 사용 (CSV와 동일하게 적용됨)

- **3.1 기본**

```python
df = pd.read_excel('남북한발전전력량.xlsx', index_col=None)
```

- **3.2 첫 번째 열을 인덱스로**

```python
df2 = pd.read_excel('남북한발전전력량.xlsx', index_col=0)
```

- **3.3 열 이름으로 지정**

```python
df3 = pd.read_excel('남북한발전전력량.xlsx', index_col='전력량 (억㎾h)')
```

4. usecols 옵션 : 특정 열만 선택해서 불러오기 (CSV와 동일하게 적용됨)

```python
df = pd.read_excel('남북한발전전력량.xlsx')
```

- **4.1 열 위치 기반 접근**

```python
df = pd.read_excel('남북한발전전력량.xlsx', usecols=['1991','1992'])
```

- **4.2 엑셀 열 범위를 슬라이싱으로 지정**

- 엑셀의 열은 실제로 A, B, C 와 같은 "열 레터(column letter)"로 존재함

- 하지만, csv는 단순 문자 파일로 열 레터 개념이 없음

```python
df2 = pd.read_excel('남북한발전전력량.xlsx', usecols='D:F')
```

- **4.3 엑셀 열 범위를 콤마로 지정**

```python
df3 = pd.read_excel('남북한발전전력량.xlsx', usecols='D, F, G')
```

### 3.3 CSV 파일로 저장하기

```python
df = pd.read_csv('sample.csv')
```

1. 기본 저장: 기본 인덱스(index)가 함께 저장됨

```python
df.to_csv('output1.csv')
```

**2. index 제거하고 저장하기**

```python
df.to_csv('output2.csv', index=False)
```

**3. 열 구분자 변경하기**

```python
df.to_csv('output_tab.csv', sep='\t')   # 탭 구분

df.to_csv('output_space.csv', sep=' ')  # 공백 구분
```

**4. 원하는 열만 저장하기**

```python
df.to_csv('output4.csv', columns=['c1', 'c2'])
```

**5. 헤더(header) 없이 저장하기**

```python
df.to_csv('output_no_header.csv', header=False)
```

**인코딩 설정 (한글 데이터에서 매우 중요)**

```python
df2 = pd.read_excel('남북한발전전력량.xlsx')

df2.to_csv('output_noEncoder.csv')

df2.to_csv('output_utf8.csv', encoding='utf-8-sig')  # 권장

df2.to_csv('output_cp949.csv', encoding='cp949') # Windows에서 흔함
```

### 3.4 Excel 파일로 저장하기

```python
df = pd.read_excel('남북한발전전력량.xlsx')
```

1. 기본 저장: 기본 인덱스(index)가 함께 저장, 기본 시트 이름은 "Sheet1"

```python
df.to_excel('xlsx_output1.xlsx')
```

**2. index 제거하고 저장하기**

```python
df.to_excel('xlsx_output2.xlsx', index=False)
```

**3. 시트 이름 지정하기**

```python
df.to_excel('xlsx_output3.xlsx', index=False, sheet_name='Data')
```

**4. 원하는 열만 저장하기**

```python
df.to_excel('xlsx_output4.xlsx', columns=['1991','1992'])
```

**5. 헤더(header) 없이 저장하기**

```python
df.to_excel('xlsx_output5.xlsx', header=False)
```

6. 여러 시트를 가진 Excel 파일 저장하기 -> ExcelWriter 사용

```python
dfs = pd.read_excel('남북한발전전력량.xlsx', sheet_name=None)

print(dfs.items())

with pd.ExcelWriter('xlsx_output6.xlsx') as writer:

    for sheet_name, df in dfs.items():

        df.to_excel(writer, sheet_name=sheet_name, index=False)
```

## 4. 데이터 확인하기 — info() · describe()

- DataFrame의 전체 구조를 요약해서 보여주는 함수

    - 데이터가 어떤 형태인지, 무슨 타입인지, 결측치가 얼마나 있는지

    - 빠르게 확인할 때 가장 먼저 사용하는 함수

**df.info()**

```python
df2 = pd.read_csv('sample_data_up.csv')

print(df2.info())
```

**df.describe()**

- DataFrame의 수치형 (numeric) 열에 대한 기본 통계를 자동으로 요약

- 데이터 분포, 범위, 평균, 이상치 여부 등을 빠르게 파악

```python
df2 = pd.read_csv('sample_data_up.csv')

print(df2.describe()) # 결측치(NaN)를 자동으로 제외하고 계산
```

**사분위수 대신 10%, 90% 같은 커스텀 백분위 출력**

```python
print(df2.describe(percentiles=[0.1, 0.9])) # 사분위수 대신 10%, 90% 같은 커스텀 백분위 출력
```

include = 'object' -> 문자열 (범주형) 데이터만 요약

```python
print(df2.describe(include='object'))
```

include = 'all' -> 수치형, 범주형 모든 컬럼을 한꺼번에 요약

```python
print(df2.describe(include='all'))
```

exclude = 'object' -> 문자열 데이터만 빼고 나머지 요약

```python
print(df2.describe(exclude='object'))
```

## 5. 결측치 처리

**결측치를 포함한 예시 DataFrame 생성**

```python
data = {'name':  ['Karina', 'Wonhee', None, 'Ian'],
        'age':   [27,         None,     23,  None],
        'group': ['aespa',   'illit', None, 'H2H']}

df = pd.DataFrame(data)

missing_df = df.isna()

missing_df2 = df.isnull()

valid_df = df.notna()

valid_df2 = df.notnull()
```

- **1.2 결측치가 있는지 여부만 빠르게 확인하기**

```python
data = {'name':  ['Karina', 'Wonhee', 'Yuna', 'Ian'],
        'age':   [    None,     None,   None,  None],
        'group': [ 'aespa',  'illit',   None, 'H2H']}

df = pd.DataFrame(data)
```

df.isna().any() : '각 열'에 결측치가 하나라도 있으면 True

```python
missing_df_col = df.isna().any()
```

df.isna().any(axis=1) : '각 행'에 결측치가 하나라도 있으면 True

```python
missing_df_row = df.isna().any(axis=1)
```

df.isna().all() : '열 전체'가 결측치일 때만 True

```python
missing_df_all_col = df.isna().all()
```

df.isna().all(axis=1) : '행 전체'가 결측치일 때만 True

```python
missing_df_all_row = df.isna().all(axis=1)
```

df.isna().any().any() :

- 'DataFrame 전체'에 결측치가 하나라도 있으면 True

```python
missing_df_anyCell = df.isna().any().any()
```

- **1.3 결측치 개수 확인**

사용법:

df.isna().sum(): '각 열 (column)별' 결측치 개수

```python
missing_df_col_num = df.isna().sum()
```

df.isna().sum(axis=1): '각 행 (row)별' 결측치 개수

```python
missing_df_row_num = df.isna().sum(axis=1)
```

df.isna().sum().sum(): DataFrame 전체 결측치 개수

```python
missing_df_num = df.isna().sum().sum()
```

- **2.1 결측치가 하나라도 있는 '행' 삭제 (axis=0) : 기본값**

```python
data = {'name':  ['Karina', 'Wonhee', 'Yuna', 'Ian'],
        'age':   [      27,     None,     24,  None],
        'group': [ 'aespa',  'illit',   None, 'H2H'],
        'weight':[    None,     None,   None,  None]}

df = pd.DataFrame(data)

df_row_drop = df.dropna(axis=0)

df_row_drop2 = df.dropna() # axis=0이 기본값
```

- **2.2 결측치가 하나라도 있는 '열' 삭제 (axis=1)**

```python
df_col_drop = df.dropna(axis=1)
```

- **2.3 모든 값이 NaN인 열만 삭제**

```python
df_col_all_drop = df.dropna(axis=1, how='all')

df2 = df.copy()

df2.loc[4] = [None, None, None, None] # 4번째 행 전체가 NaN
```

- **2.4 모든 값이 NaN인 행만 삭제**

```python
df_row_all_drop = df2.dropna(how='all')
```

- **2.5 특정 열이 비어있는 경우만 행 삭제**

```python
df_subset = df.dropna(subset=['group'])
```

- **2.6 데이터가 최소 3개는 제대로 있는 행만 남기기**

```python
print(df.dropna(thresh=3)), print("="*30)
```

- **2.7 데이터가 최소 3개는 제대로 있는 열만 남기기**

```python
print(df.dropna(thresh=3, axis=1))
```

**3. 결측치 대체 (채우기)**

- **3.1 결측치를 단일 값으로 채우기**

```python
data = {'name':  ['Tom', 'Ann', None, 'Bob'],
        'age':   [20,     None, 25,    None],
        'score': [90,      85,  None,  75]}

df = pd.DataFrame(data)
```

**모든 결측치를 0으로 채우기**

```python
df1 = df.fillna(0)
```

**문자열 열은 문자열로 채우기**

```python
df2 = df.fillna({'name': 'Unknown'})
```

- **3.2 열 (column)마다 다른 값으로 채우기 (추천)**

```python
df3 = df.fillna({'name': 'Unknown',
                 'age': 0,
                 'score': -1})
```

- **3.3 결측치를 평균 / 중앙값 / 최빈값으로 채우기**

**평균 (mean)으로 채우기**

```python
age_mean = df4['age'].mean()

df4['age'] = df4['age'].fillna(age_mean)
```

**중앙값 (median)으로 채우기**

```python
age_median = df4['score'].median()

df4['score'] = df4['score'].fillna(age_median)
```

**최빈값 (mode)으로 채우기**

```python
data = {'color': ['red', 'blue', 'red', None, 'blue'],
        'age':   [10,      20,     10,   30,   None],
        'score': [1,       2,       2,    3,     2]}

df = pd.DataFrame(data)
```

각 열의 최빈값 확인: [0]은 중복되는 최빈값 중 첫 번째 값 사용

```python
print("color 최빈값:", df['color'].mode()[0])

print("age   최빈값:", df['age'].mode()[0])

print("score 최빈값:", df['score'].mode()[0])
```

**color 열만 채우기**

```python
df1 = df.copy()

mode_color = df1['color'].mode()[0]

df1['color'] = df1['color'].fillna(mode_color)
```

**전체 열을 각자의 최빈값으로 한 번에 채우기**

```python
df2 = df.copy()

for col in df2.columns:

    df2[col] = df2[col].fillna(df2[col].mode()[0])

print(df2)
```

- **3.4 앞/뒤 값으로 채우기 (시계열 데이터에서 중요)**

날짜 인덱스 생성 (2026-05-10 ~ 2026-05-16)

```python
dates = pd.date_range(start='2026-05-10', periods=7, freq='D')

data = {'temp': [None, 22, None, 28, None, 30, 31],   # 온도
        'humid': [50, None, 65, None, 50, 45, None]}  # 습도

df = pd.DataFrame(data, index=dates)
```

- **3.4.1 앞의 값으로 채우기 (ffill: forward fill)**

- 이전 날짜의 값을 "앞에서 끌고 와서" 채우는 방식

df_ffill = df.fillna(method='ffill')

```python
df_ffill = df.ffill()
```

- **3.4.2 뒤의 값으로 채우기 (bfill: backward fill)**

- 다음 날짜의 값을 "뒤에서 끌어와서" 채우는 방식

```python
df_bfill = df.bfill()
```

3. 결측치 채우기 (위의 시계열 데이터에서 추가로..)

방법1) temp 열 평균과 humid 열 평균으로 결측치 채우기

```python
df2 = df.copy()
```

- temp와 humid 각각의 평균 계산

```python
temp_mean = df2['temp'].mean()

humid_mean = df2['humid'].mean()

print("temp 평균값:", temp_mean)

print("humid 평균값:", humid_mean)
```

- 각 열별로 평균값으로 결측치 채우기

```python
df2['temp'] = df2['temp'].fillna(temp_mean)

df2['humid'] = df2['humid'].fillna(humid_mean)

print(df2)
```

**방법2) 더 간결한 버전**

```python
df3 = df.copy()

df3 = df3.fillna({'temp': df['temp'].mean(),
                            'humid': df['humid'].mean()})
```

## 6. 데이터 값 변환 — map · replace · apply · applymap

데이터 값 변환하기: map(), replace(), apply(), applymap()

- 간단한 매핑은 map()

- 결측 없이 치환은 replace()

- 논리 기반 변환은 apply()

- 데이터프레임 매핑은 applymap()

**map(): 간단한 매핑**

```python
df = pd.DataFrame({
    'name':  ['Ian', 'Jin', 'Yuna', 'Alien'],
    'gender':[  'F',   'M',    'F', 'Unknown'],
    'age':   [   18,    35,     24,  None]})
```

**dictionary를 이용한 map**

- map은 매핑되지 않은 값을 NaN으로 변환

```python
df['gender_num'] = df['gender'].map({'F':1, 'M':0})
```

**gender 컬럼 삭제**

```python
df.drop('gender', axis=1, inplace=True)
```

**일반 함수를 이용한 map**

```python
def age_plus_one(x):
```

return x + 1

```python
df['age2'] = df['age'].map(age_plus_one)

print(df), print('='*40)
```

**lambda 함수를 이용한 map**

```python
df['age3'] = df['age'].map(lambda x: x+1)

print(df)
```

**map(): 간단한 매핑**

```python
df = pd.read_csv('sample_data_up.csv')

print(df.info()), print('='*40)

print(df.describe(include='object')), print('='*40)

print(df['Survival_Status']), print('='*40)

dict_map = {'Deceased':0, 'Alive':1, 'Lost to Follow-up':2}

df['Survival_Status_num'] = df['Survival_Status'].map(dict_map)

print(df['Survival_Status_num']), print('='*40)
```

**Survival_Status 컬럼 삭제**

```python
df2 = df.drop('Survival_Status', axis=1)

print(df2.info())
```

**replace() 함수**

**숫자형 값 치환**

```python
df = pd.DataFrame({
    'name': ['A', 'B', 'C', 'D'],
    'score': [80, -1, 90, -1]})

print(df), print("="*40)
```

- 1을 0으로 치환 (예: 결측 또는 오류 코드를 0점 처리)

```python
df.replace(-1, 0, inplace=True)
```

**dictionary를 이용한 map**

- map(): 매핑되지 않은 값을 NaN으로 변환하지만

- replace(): 매핑되지 않은 값은 원래 값 그대로

```python
df = pd.DataFrame({
    'name':  ['Ian', 'Jin', 'Yuna', 'Alien'],
    'gender':[  'F',   'M',    'F', 'Unknown'],
    'age':   [   18,    35,     24,  None]})

print(df), print('='*40)

df['gender_num'] = df['gender'].replace({'F':1, 'M':0})

print(df)
```

**리스트 기반 치환**

```python
df = pd.DataFrame({
    'name':  ['Ian', 'Jin', 'Yuna', '-'],
    'gender':[  'F',   'M',    'F', 'Unknown'],
    'age':   [   18, 'N/A',     24,  '?']})

print(df), print('='*20)

df2 = df.copy()
```

- 1:1 치환: '?'를 None으로 변경

```python
df.replace('?', None, inplace=True)

print(df), print('='*20)
```

- N:1 치환: 여러 형태의 결측 신호를 None으로 통일

```python
df.replace(['-', 'N/A', 'Unknown'], None, inplace=True)

print(df)
```

**딕셔너리 기반 치환**

```python
df = pd.DataFrame({
    'name':  ['Ian', 'Jin', 'Yuna', '-'],
    'gender':[  'F',   'M',    'F', 'Unknown'],
    'age':   [   18, 'N/A',     24,  '?']})

print(df), print('='*20)

df2 = df.copy()
```

- N:1 치환: {'찾을값': '바꿀값'} 형태로 작성

```python
replace_dict = {'?': None,
                '-': None,
                'N/A': None,
                'Unknown': None}

df.replace(replace_dict, inplace=True)

print(df), print('='*20)
```

- N:1 치환: {'컬럼명': {'찾을값':'바꿀값' }} 형태 -> 중첩 딕셔너리

```python
replace_dict2 = {'name': {'-': None},
                 'gender': {'Unknown': None},
                 'age': {'N/A': None, '?': None}}

df2.replace(replace_dict2, inplace=True)

print(df2)
```

만약 map 함수로 N:1 치환을 한다면... 에러 발생

왜냐하면, map은 기본적으로 Series만 입력받음

'''

```python
map_dict = {'-': None, 'N/A': None, 'Unknown': None}

df2 = df2.map(map_dict)
```

'''

**정규 표현식 기반 치환**

```python
data = {
    'patient': ['Ian', 'Jin', 'Yuna'],
    'weight': ['50kg', '65 kg', '52.5kg'],  # 단위가 붙어 있음
    'bp': ['120/80mmHg', '110/70', '130/85 mmHg'] # 단위 혼용
}

df = pd.DataFrame(data)

print(df), print('='*40)
```

**정규 표현식 활용**

1. weight 컬럼에서 숫자가 아닌 것([^0-9.])을 모두 지우기

2. bp 컬럼에서 'mmHg' 문자열(공백 포함) 지우기

```python
df.replace({
    'weight': {r'[^0-9.]': ''}, # 숫자와 마침표(.)만 남기고 모두 삭제
    'bp': {r'\\s?mmHg': ''}      # 공백(\\s)이 있을 수도, 없을 수도(?) 있는 mmHg 삭제
}, regex=True, inplace=True)    # regex=True: 이 옵션을 반드시 켜야 판다스가
```

**입력값을 단순 문자열이 아닌 '패턴'으로 인식**

**숫자형으로 변환**

```python
df['weight'] = pd.to_numeric(df['weight'])

print(df), print('='*40)

print(df.dtypes) # weight가 float64로 변한 것 확인 가능
```

**apply(): 논리 기반 변환**

**기본 사용법1: Series.apply + lambda**

```python
df = pd.DataFrame({'name': ['Liz', 'Jin', 'Ian', 'Alien'],
                   'gender': ['F', 'M', 'F', 'Unknown']})

print(df), print('='*40)
```

'F' -> 1, 'M' -> 0, 나머지 모든 값은 -1

lambda는 단일표현식만 허용해서 if-elif-else 형태로 넣을 수 없음

- > else 뒤에 다시 if-else를 중첩하는 문법을 사용

```python
df['gender_num'] = df['gender'].apply(
    lambda x: 1 if x == 'F' else (0 if x == 'M' else -1))

print(df), print('='*40)
```

가독성을 위해 명시적인 함수 정의 (if-elif-else 사용 가능)

```python
def gender_to_num(x):

    if x == 'F': return 1

    elif x == 'M': return 0
```

else: return -1

함수 이름 자체를 인자로 전달 (괄호 ()는 붙이지 않음!)

```python
df['gender_num2'] = df['gender'].apply(gender_to_num)

print(df), print('='*40)

df['gender_num3'] = df['gender'].map(gender_to_num)

print(df), print('='*40)
```

df['gender_num3'] = df['gender'].replace(gender_to_num) # 에러

```python
df['name_len'] = df['name'].apply(lambda x: len(x))

df['name_len2'] = df['name'].map(lambda x: len(x))

print(df)
```

기본 사용법2: DataFrame.apply() – 행/열 단위 연산

```python
df = pd.DataFrame({'name': ['Liz', 'Ian', 'Yuna'],
                   'math': [80, 90, 75],
                   'eng':  [85, 70, 95],
                   'sci':  [90, 88, 82]})

print(df), print('='*40)
```

1. 열 단위 apply – axis=0 (기본값)

- 수치형 열만 따로 선택한 뒤,위에서 아래로(세로 방향) 함수를 적용

- 람다 함수의 인자 'col'에는 각 과목별 '열(Series)'이 하나씩 통째로 전달됨

```python
col_mean = df[['math', 'eng', 'sci']].apply(lambda col: col.mean(), axis=0)

print(col_mean), print('='*40)
```

2. 행 단위 apply – axis=1

- 왼쪽에서 오른쪽으로(가로 방향) 한 사람의 성적을 훑으며 함수를 적용

- 람다 함수의 인자 'row'는 한 사람(행)의 전체 정보가 담긴 Series 객체임

- 각 행에 대해 math + eng + sci 합계를 구해서 'total' 열로 추가

```python
df['total'] = df.apply(lambda row: row['math'] + row['eng'] + row['sci'], axis=1)

print(df)
```

기본 사용법2: DataFrame.apply() – 행/열 단위 연산

```python
df_health = pd.DataFrame({
    'name': ['Kim', 'Lee', 'Park'],
    'height': [175, 160, 180],
    'weight': [65, 70, 55]
})

print(df_health), print('='*40)
```

**여러 열을 조합하여 계산하는 함수 정의**

여기서 인자로 들어오는 'row'는 데이터프레임의 '한 행(Row)'을 의미

```python
def calculate_bmi_status(row):
```

**cm 단위를 m 단위로 변환하여 BMI 계산**

```python
    height_m = row['height'] / 100

    bmi = row['weight'] / (height_m ** 2)

    if bmi >= 25:
```

return 'Overweight'

```python
    elif bmi >= 18.5:
```

return 'Normal'

else:

return 'Underweight'

DataFrame에 apply 적용 (가로 방향으로 한 행씩 함수에 투입)

```python
df_health['status'] = df_health.apply(calculate_bmi_status, axis=1)

print(df_health)

df = pd.DataFrame({
    'A': [1.234, 5.678],
    'B': [9.012, 3.456]
})
```

실행 시 "FutureWarning: DataFrame.applymap has been deprecated" 경고가 뜸

```python
df_old = df.applymap(lambda x: int(x))

print(df_old), print('='*10)
```

**추천 방식)**

map 함수를 데이터프레임 전체에 적용할 때는 주로 함수 (lambda 등)를 사용함

```python
df_new = df.map(lambda x: int(x))

print(df_new)
```

## 7. 데이터 정렬 — sort_values · sort_index

- 값 기준 정렬: df.sort_values()

- 인덱스 기준 정렬: df.sort_index()

df.sort_values(by, ascending=True, inplace=False, na_position='last')

```python
data = {'name':  ['Tom', 'Ann', None, 'Bob'],
        'age':   [20,     None, 25,    None],
        'score': [90,      85,  None,  75]}

df = pd.DataFrame(data)
```

- **7.1.1 오름차순 정렬 (기본값)**

```python
print(df.sort_values(by='age'))
```

- **7.1.2 내림차순 정렬**

```python
print(df.sort_values(by='name', ascending=False))
```

- **7.1.3 여러 열 기준으로 정렬**

```python
print(df.sort_values(by=['age', 'score']))
```

- **7.1.4 여러 열 각각 정렬 방향 다르게**

```python
print(df.sort_values(by=['age', 'score'], ascending=[True, False]))
```

- **7.1.5 결측치 (NaN) 위치 조절 (na_position='last' 기본값)**

```python
print(df.sort_values(by='age', na_position='last'))

print(df.sort_values(by='age', na_position='first'))
```

- **7.2 인덱스 (index) 기준 정렬**

```python
data = {'name':  ['Tom', 'Ann', None, 'Bob'],
        'age':   [20,     None, 25,    None],
        'score': [90,      85,  None,  75]}

index = [2, 3, 1, 0]

df = pd.DataFrame(data, index = index)
```

- **7.2.1 행 인덱스 오름차순 (기본값)**

```python
print(df.sort_index()), print("="*20)
```

- **7.2.2 행 인덱스 내림차순**

```python
print(df.sort_index(ascending=False)), print("="*20)
```

- **7.2.3 열(column) 인덱스 정렬**

name - age - score ==> age - name - score 순으로 정렬

```python
print(df.sort_index(axis=1))
```

- 가장 높은 점수 TOP 2

```python
df1 = df.sort_values(by='score', ascending=False).head(2)
```

- 나이 적은 순 + 점수 높은 순 정렬

```python
df2 = df.sort_values(by=['age','score'], ascending=[True, False])
```

- 시간순 정렬 (시계열)

```python
df3 = df.sort_index()
```

- **7.4 sort_values, sort_index()는 기본적으로 원본을 변경하지 않음**

```python
data = {'name':  ['Tom', 'Ann', None, 'Bob'],
        'age':   [20,     None, 25,    None],
        'score': [90,      85,  None,  75]}

df = pd.DataFrame(data)
```

**원본 유지**

```python
print(df.sort_values(by='age'))
```

원본 변경 (inplace=True)

```python
df2 = df.copy()

print(df2), print('='*20)
```

inplace=True는 "원본만 수정하고 반환값은 None"

```python
print(df2.sort_values(by='age', inplace=True)), print('='*20)

print(df2)
```

## 8. 데이터 병합 — concat · merge · join

pd.concat([df1, df2]): 물리적인 '이어 붙이기'

pd.concat(objs, axis=0, join='outer', ignore_index=False)

pd.merge(df1, df2): SQL 스타일의 '논리적 병합'

df1.join(df2): 인덱스 (index) 기준의 '간편 merge'

### 8.1 pd.concat()

- 여러 DataFrame / Series를 하나로 이어 붙이는 함수

- 특정 키를 기준으로 값을 매칭하는 merge와 달리, 오직 행/열의 위치와 이름 (인덱스)만을 기준으로 이어 붙임

**기본 구조**

pd.concat(objs, axis=0, join='outer', ignore_index=False)

- objs : 리스트 또는 딕셔너리 형태

  - 결합할 판다스 객체들을 대괄호로 묶어서 전달 -> 예) [df1, df2, df3]

- axis=0 (기본값): 위 + 아래 (세로 방향)로 쌓아서 행을 늘림

- axis=1 : 왼쪽 + 오른쪽 (가로 방향)으로 붙여서 열을 늘림

- join='outer' (기본값): 결합되는 객체들의 합집합

  - 서로 축의 이름이 맞지 않아도 모두 살리고, 비는 곳은 NaN으로 채움

- join='inner' : 결합되는 객체들의 교집합

  - 서로 공통으로 존재하는 일치하는 이름의 축만 남기고 나머지는 버림

- ignore_index = False (기본값)

  - True로 설정하면 기존 데이터프레임들이 가지고 있던 인덱스를 무시하고, 합쳐진 최종 결과물에 0부터 새로 시작하는 깔끔한 인덱스를 부여함

행 방향 연결 (axis=0): 아래로 붙이기

- index가 지정되어 있지 않을 때

```python
dic1 = {'A': [1, 2],
        'B': [3, 4]}

dic2 = {'A': [5, 6],
        'B': [7, 8]}
```

**df1, df2의 컬럼 이름이 'A', 'B' 임**

```python
df_12 = pd.concat([df1, df2], axis=0)
```

**df3의 컬럼 이름이 'C', 'D' 임**

```python
dic3 = {'C': [5, 6],
        'D': [7, 8]}

df_13 = pd.concat([df1, df3], axis=0)
```

concat의 옵션으로 ignore_index=True

```python
df_13_idx = pd.concat([df1, df3], axis=0, ignore_index=True)
```

- index가 지정되어 있을 때

```python
dic1 = {'A': [1, 2],
        'B': [3, 4]}

index1 = [0, 3]

dic2 = {'A': [5, 6],
        'B': [7, 8]}

index2 = [1, 2]

df_12 = pd.concat([df1, df2], axis=0)
```

**index 정렬**

```python
df_12_sorted = pd.concat([df1, df2], axis=0).sort_index()
```

열 방향 연결 (axis=1): 옆으로 붙이기

- index가 지정되어 있지 않을 때

```python
dic1 = {'A': [1, 2],
        'B': [3, 4]}

dic2 = {'A': [5, 6],
        'B': [7, 8]}
```

**df1, df2의 컬럼 이름이 'A', 'B' 임**

```python
df_12 = pd.concat([df1, df2], axis=1)

dic3 = {'C': [5, 6],
        'D': [7, 8]}
```

**df3의 컬럼 이름이 'C', 'D' 임**

```python
df_13 = pd.concat([df1, df3], axis=1)
```

- index가 지정되어 있을 때

```python
dic1 = {'A': [1, 2],
        'B': [3, 4]}

index1 = [0, 3]

dic2 = {'A': [5, 6],
        'B': [7, 8]}

index2 = [1, 2]

df_12 = pd.concat([df1, df2], axis=1)

dic3 = {'C': [5, 6],
        'D': [7, 8]}

index3 = [3, 4]

df3 = pd.DataFrame(dic3, index = index3)

df_13 = pd.concat([df1, df3], axis=1)
```

join = 'inner': 결합되는 객체들의 교집합

```python
dic1 = {'A': [1, 2],
        'B': [3, 4]}

index1 = [0, 1]

dic2 = {'A': [5, 6],
        'C': [7, 8]}

index2 = [1, 2]
```

pd.concat(..., axis=0, join='inner')에서 axis=0 -> 컬럼 기준 교집합

```python
df_12_axis0 = pd.concat([df1, df2], join = 'inner')
```

pd.concat(..., axis=1, join='inner')에서 axis=1 -> 인덱스 기준 교집합

```python
df_12_axis1 = pd.concat([df1, df2], axis=1, join = 'inner')
```

### 8.2 pd.merge()

- on (기준 열의 이름이 같을 때 사용)

  - 병합의 기준이 되는 공통 컬럼들의 이름을 지정

  - df1, df2에 동일한 이름의 컬럼이 존재해야 함

  - on=None일 때, 공통되는 컬럼을 자동 merge key로 사용

  - 단일 컬럼: on = 'key_column'

  - 복수 컬럼: on = ['key_column_1', 'key_column_2']

- left_on, right_on (기준 열의 이름이 다를 때 사용)

  - 두 데이터프레임의 연결고리 데이터 내용은 같지만, 컬럼명이 서로 다르게 저장되어 있을 때 사용

  - 예) left_on='사원번호', right_on='사번'

- how (병합 방식을 결정)

  - 매칭되지 않는 데이터를 어떻게 처리할지 결정

  - how = 'inner' (기본값): 공통 키만 병합 (교집합)

  - how = 'left' : df1 기준으로 병합 (df1 전체 + df2의 교집합)

  - how = 'right': df2 기준으로 병합 (df2 전체 + df1의 교집합)

  - - how = 'outer': 전체 키 병합 (합집합)

- 기본 예제: 조인별 결과

```python
dic1 = {'name': ['Liz', 'Ian', 'Wonhee'],
        'age': [23, 18, 20]}

dic2 = {'name': ['Liz', 'Moka', 'Ian'],
        'group': ['IVE', 'illit', 'H2H']}
```

inner join (기본값): 공통 컬럼 (name)의 '값'을 기준으로 교집합

```python
df_inner = pd.merge(df1, df2, on='name')
```

on=None일 때, 공통되는 컬럼을 자동 merge key로 사용

```python
df_inner2 = pd.merge(df1, df2)
```

left join: df1 기준 전체 + df2 매칭되는 값 (df2에 없는 값은 NaN)

```python
df_left = pd.merge(df1, df2, on='name', how='left')
```

right join: df2 기준 전체 + df1 매칭되는 값 (df1에 없는 값은 NaN)

```python
df_right = pd.merge(df1, df2, on='name', how='right')
```

**outer join: 합집합**

```python
df_outer = pd.merge(df1, df2, on='name', how='outer')
```

- 공통 컬럼 이름이 서로 다를 때

```python
df1 = pd.DataFrame({'id': [1, 2, 3],
                    'name': ['Tom', 'Ann', 'Bob']})

df2 = pd.DataFrame({'user_id': [2, 3, 4],
                    'age': [25, 30, 35]})
```

**서로 다른 컬럼명을 기준으로 merge**

```python
df_12 = pd.merge(df1, df2, left_on='id', right_on='user_id', how='inner')
```

- 여러 key(복합 키)로 병합 (on=['col1','col2'])

```python
df3 = pd.DataFrame({'year': [2023, 2023, 2024],
                    'month': [1, 2, 1],
                    'sales': [100, 150, 120]})

df4 = pd.DataFrame({'year': [2023, 2023, 2024],
                    'month': [1, 3, 1],
                    'temperature': [5, 10, 2]})

df_34 = pd.merge(df3, df4, on=['year', 'month'], how='inner')

df_auto = pd.merge(df3, df4, how='inner') # 공통 컬럼이 2개임
```

- Key로 지정하지 않은 다른 컬럼들의 이름이 서로 중복되는 경우, 중복된 컬럼을 구분하기 위해서 접미사를 사용

두 데이터프레임 모두 공통 키를 제외한, score라는 동일한 컬럼을 가짐

  - > 기본값 (왼쪽 df에는 _x, 오른쪽 df에는 _y)

  - > 또는 suffixes=( , )로 접미사를 부여해 줌

```python
df1 = pd.DataFrame({'id': [1, 2, 3],
                    'score': [80, 90, 85]})

df2 = pd.DataFrame({'id': [3, 2, 4],
                    'score': [70, 95, 88]})

df_merge1 = pd.merge(df1, df2, on='id')

df_merge2 = pd.merge(df1, df2, on='id', suffixes=('_midterm', '_final'))
```

- 기본적으로 pd.merge( )는 컬럼을 기준으로 삼지만, 한쪽 또는 양쪽 데이터프레임의 인덱스 (행 주소)를

Key로 삼아 병합해야 할 수도 있음

- 두 df 인덱스를 기준으로 병합할 때 -> left_index=True, right_index=True

  - 뒤이어 배울 df.join( )과 완전히 동일하게 작동함

**각 데이터프레임의 index가 key 역할을 할 때**

```python
df1 = pd.DataFrame({'value1': [10, 20, 30]}, index=['A', 'B', 'C'])

df2 = pd.DataFrame({'value2': [100, 200, 300]}, index=['A', 'C', 'D'])

df_merge = pd.merge(df1,
                    df2,
                    left_index=True,
                    right_index=True,
                    how='outer')
```

- 기본적으로 pd.merge( )는 컬럼을 기준으로 삼지만, 한쪽 또는 양쪽 데이터프레임의 인덱스 (행 주소)를

Key로 삼아 병합해야 할 수도 있음

- 왼쪽은 컬럼, 오른쪽은 인덱스를 기준으로 병합할 때

  - > left_on='컬럼명', right_index=True

```python
df_orders = pd.DataFrame({
    'order_id': [101, 102, 103, 104],
    'item_id': ['p01', 'p03', 'p01', 'p02'],  # 일반 컬럼
    'quantity': [2, 1, 1, 3]
})

df_items = pd.DataFrame({
    'item_name': ['Notebook', 'Mouse', 'Keyboard'],
    'price': [1200000, 30000, 50000]
}, index=['p01', 'p02', 'p03']) # item_id를 인덱스로 지정

print(df_orders), print('='*50), print(df_items), print('='*50)
```

컬럼 (left)과 인덱스 (right)를 기준으로 병합 수행

왼쪽은 'item_id' 컬럼을 보고, 오른쪽은 '인덱스 자체'를 매칭

```python
df_pr_merged = pd.merge(
    df_orders,
    df_items,
    left_on='item_id',
    right_index=True,
    how='left'
)
```

### 8.3 df.join()

df1.join(df2)은 오직 인덱스 (index)를 기준으로 두 데이터프레임을 결합

pd.merge(..., left_index=True, right_index=True)의 간편 버전

**기본 구조**

df1.join(df2, on=None, how='left', lsuffix='', rsuffix='')

- df2 : df1 데이터프레임 뒤에 붙여 결합할 오른쪽 데이터프레임

- how : 조인 방식을 지정

  - how = 'left' (기본값):

왼쪽 조인으로 df1의 모든 인덱스를 유지하고, df2에서 매칭되는 행 추가

  - how = 'right':

오른쪽 조인으로 df2의 모든 인덱스를 유지하고, df1에서 매칭되는 행 추가

  - how = 'outer':

외부 조인으로 양쪽 DataFrame의 모든 인덱스의 합집합을 유지

  - how = 'inner':

내부 조인으로 양쪽 DataFrame에 공통으로 존재하는 인덱스만 유지

- on : df1의 '특정 컬럼'을 기준으로 df2를 결합할 때 사용

  - None (기본값): df1의 인덱스를 기준으로 조인

  - 문자열 or 문자열 리스트: 왼쪽 df1에서 인덱스 대신 사용할 컬럼을 지정하는 옵션

  - df1.join(df2, on='컬럼명')은

pd.merge(df1, df2, left_on='컬럼명', right_index=True)와 동일함

- lsuffix, rsuffix

  - 두 df에 인덱스 외에 이름이 겹치는 일반 컬럼이 존재할 때 붙여줄 접미사

  - pd.merge와 달리, join은 이름이 겹치는 컬럼이 있을 때 이 옵션을 지정하지 않으면, 자동 생성되지 않고 즉시 에러(ValueError)를 발생

how='left' (기본값): 왼쪽 df 전체 + 오른쪽 df 매칭

```python
df1 = pd.DataFrame({'A':[10,20,30]}, index = [1,2,3])

df2 = pd.DataFrame({'B':[100,300,400]}, index = [1,3,4])

print(df1), print('='*20), print(df2), print('='*20)

print(df1.join(df2)), print('='*20)
```

how='right': 오른쪽 df 전체 + 왼쪽 df 매칭

```python
print(df1.join(df2, how='right')), print('='*20)
```

how='inner': df1과 df2의 교집합

```python
print(df1.join(df2, how='inner')), print('='*20)
```

how='outer': df1과 df2의 합집합(전체)

```python
print(df1.join(df2, how='outer'))
```

on : df1의 '특정 컬럼'을 기준으로 df2를 결합할 때 사용

- None (기본값): df1의 인덱스를 기준으로 조인

- 문자열 or 문자열 리스트: 왼쪽 df1에서 인덱스 대신 사용할 컬럼을 지정

- df1.join(df2, on='컬럼명')은

pd.merge(df1, df2, left_on='컬럼명', right_index=True)와 동일함

```python
df1 = pd.DataFrame({'A': ['A0', 'A1', 'A2', 'A3'],
                    'B': ['B0', 'B1', 'B2', 'B3'],
                    'Z': ['Z0', 'Z1', 'Z2', 'Z3']})

df2 = pd.DataFrame({'C': ['C0', 'C1'],
                    'D': ['D0', 'D1']}, index=['Z0', 'Z1'])

df12 = df1.join(df2, on='Z')

df1 = pd.DataFrame({'id1':[1,2,3], 'A':[10,20,30]})

df2 = pd.DataFrame({'id2':[1,3,4], 'B':[100,300,400]})
```

df1의 id1 컬럼을 인덱스처럼 사용하고, df2의 index를 기준으로 조인

```python
df_join1 = df1.join(df2, on='id1')

df_student = pd.DataFrame({'name': ['Liz', 'Ian'],
                           'dept': ['CS', 'AI']},
                          index=['s01', 's02'])

df_contact = pd.DataFrame({'name': ['Prof.Kim', 'Prof.Lee'],
                           'phone': ['1111', '2222']},
                          index=['s01', 's02'])
```

**접미사 없이 그냥 join 시도 -> 에러가 발생**

result_error = df_student.join(df_contact)

**lsuffix와 rsuffix로 해결**

lsuffix='_student': 왼쪽 테이블의 중복 컬럼 뒤에 붙임

rsuffix='_staff'  : 오른쪽 테이블의 중복 컬럼 뒤에 붙임

```python
result_fixed = df_student.join(df_contact, lsuffix='_student', rsuffix='_staff')

print(result_fixed)
```

## 9. 그룹화 및 집계 — groupby · agg

### 9.1 groupby()

- 데이터를 특정 기준에 따라 그룹으로 묶어서 통계를 내는 함수

**기본 문법**

- df.groupby('기준 열')['계산할 열'].집계함수()

  - 기준 열 : 자동으로 결과 df의 인덱스 (index)가 됨

만약 자동 인덱스를 원하지 않고, 일반 데이터프레임 형태로 유지하고 싶다면 as_index=False 옵션을 사용함

예) df.groupby('기준열', as_index = False)['계산할 열'].집계함수()

여러 개의 열을 기준으로 그룹화할 수도 있음

df.groupby(['기준열1','기준열2',...])['계산할 열'].집계함수()

**집계함수**

- 여러 개의 데이터 (값)를 더하거나 평균을 내서, 단 하나의 대표적인 숫자로 요약해 주는 함수

```python
df = pd.DataFrame({'class': ['A','A','B','B','C'],
                   'name': ['Jang','Ann','Kim','Lee','Park'],
                   'score': [95, 85, 70, 88, 90]})

print(df), print('='*30)
```

**class별 평균 점수 (아래 결과는 Series)**

```python
cls_mean = df.groupby('class')['score'].mean()

print(cls_mean), print('='*30)
```

**기준열을 '인덱스가 아닌' 일반 df의 열로 유지할 때**

```python
cls_mean_df = df.groupby('class', as_index=False)['score'].mean()

print(cls_mean_df), print('='*30)
```

여러 기준으로 그룹화 (Multi-Index Grouping) (아래 결과는 Series)

```python
multi_index_mean = df.groupby(['class', 'name'])['score'].mean()

print(multi_index_mean), print('='*30)

multi_index_df = df.groupby(['class', 'name'], as_index=False)['score'].mean()

print(multi_index_df)
```

**1. 그룹의 내용을 직접 보고 싶을 때**

```python
for key, group in df.groupby('class'):

    print("그룹명:", key)

    print(group), print("="*30)
```

2. SAC 모델은, 집계를 안 하면 결과가 보이지 않음

```python
print(df.groupby('class'))           # groupby만 수행

print(df.groupby('class')['score'])  # groupby -> 'score'열만 선택

print('='*30)
```

3. 반환 형태가 Series인지 DataFrame인지 구분 필요

```python
ser_groupby = df.groupby('class')['score'].mean()

print(ser_groupby), print('='*30)
```

- 대괄호 2개 -> DataFrame

```python
df_groupby = df.groupby('class')[['score']].mean()

print(df_groupby)

df = pd.DataFrame({'class': ['A','A','B','B','C'],
                   'name': ['Jang','Ann','Kim','Lee','Park'],
                   'score': [90, 85, 70, 88, 95]})

print(df), print('='*30)
```

**class별 점수 합**

```python
cls_sum = df.groupby('class', as_index=False)['score'].sum()

print(cls_sum), print('='*30)
```

**class별 중앙값**

```python
cls_median = df.groupby('class', as_index=False)['score'].median()

print(cls_median), print('='*30)
```

**class별 최소/최대 점수**

```python
cls_min = df.groupby('class', as_index=False)['score'].min()

print(cls_min), print('='*30)

cls_max = df.groupby('class', as_index=False)['score'].max()

print(cls_max), print('='*30)
```

**class별 분산 / 표준편차**

```python
cls_var = df.groupby('class', as_index=False)['score'].var()

print(cls_var), print('='*30)

cls_std = df.groupby('class', as_index=False)['score'].std()

print(cls_std)

df = pd.DataFrame({'class': ['A','A','B','B','C'],
                   'name': ['Jang','Ann','Kim','Lee','Park'],
                   'score': [90, None, 70, 88, 95]})

print(df), print('='*30)
```

**class별 개수 (count)**

- df or series 반환. NaN은 제외

```python
cls_cnt = df.groupby('class')['score'].count()

print(cls_cnt), print('='*30)
```

**class별 행개수 (size)**

- series 반환. NaN 상관없이 행 개수 반환

```python
cls_size = df.groupby('class')['score'].size()

print(cls_size), print('='*30)
```

count()에서 열 선택을 하지 않으면, 모든 열에 대해서 count 함

df.groupby('class')['score'].count()는 'score'열만 count

```python
cls_cnt = df.groupby('class').count()

print(cls_cnt), print('='*30)
```

size()는 열 선택이 필요 없음

**결과는 완전히 동일하며, 코드가 더 간결해짐**

```python
cls_size = df.groupby('class').size()

print(cls_size)
```

### 9.2 agg()

- aggregation (집계)의 줄임말로, 여러 개의 집계 연산을 한 번에 처리하는 함수

- groupby( )와 함께 자주 사용되며, 다음과 같은 상황에서 유용함

  - "평균 + 표준편차 + 개수" 등을 한번에 계산하고 싶을 때

  - "math는 평균, eng는 합계, sci는 최대값"처럼 "열마다 다른 집계"를 하고 싶을 때

  - 사용자 정의 함수 (custom function)로 집계하고 싶을 때

**기본 문법**

groupby와 함께 사용시:

- df.groupby('기준 열')['계산할 열'].agg('집계함수')

  - 1. 단일 열에 여러 함수 적용할 때 (리스트 형태)

df.groupby('기준 열')['계산할 열'].agg(['함수1','함수2',...])

  - 2. 열마다 서로 다른 함수를 적용할 때 (딕셔너리 형태)

df.groupby('기준 열').agg({'열1':'함수1','열2':'함수2',...})

  - 3. 집계와 동시에 결과 열 이름을 바꾸고 싶을 때

df.groupby('기준 열').agg(새이름1=('열1':'함수1'),새이름2=('열2':'함수2'),...)

agg 단독 사용시:

- df.agg(집계함수)

  - 1. 전체 데이터에 여러 함수 적용하기 (리스트 형태)

df.agg(['함수1','함수2',...])

  - 2. 열마다 서로 다른 함수 적용하기 (딕셔너리 형태)

df.agg({'열1':'함수1','열2':'함수2',...})

  - 3. 열마다 여러 개의 서로 다른 함수 적용하기 (딕셔너리 + 리스트 혼합)

df.agg({'열1':['함수1', '함수2'],'열2':['함수3','함수4'],...})

**agg() 함수: groupby + agg**

```python
df = pd.DataFrame({
    'class': ['A', 'A', 'A', 'B', 'B', 'B'],
    'name': ['원이', '이안', '리나', '유진', '원영', '원희'],
    'math': [85, 95, 70, 60, 95, 88],
    'eng':  [90, 80, 85, 70, 100, 95]
})

print(df), print('='*40)
```

**Case1: 단일 열에 여러 함수 적용**

- 함수 이름들을 리스트 [' ', ' ']로 묶어서 전달

```python
result1 = df.groupby('class')['math'].agg(['mean', 'max', 'min'])

print(result1), print('='*40)
```

**Case2: 열마다 서로 다른 함수 적용**

- agg() 함수 안에 딕셔너리 { '열이름': '함수이름' } 형태로 매핑

```python
result2 = df.groupby('class').agg({'math': 'mean', 'eng': 'sum'})

print(result2), print('='*40)
```

**Case3: 집계와 동시에 결과 열 이름 바꾸기**

- agg(새로운_열_이름=('계산할_열','집계_함수')) ->튜플() 구조 사용

```python
result3 = df.groupby('class').agg(
            math_avg = ('math', 'mean'),
            eng_sum = ('eng', 'sum'),
            class_cnt = ('name', 'count')
)

print(result3)

data_dic = {'class': ['A','A','A','B','B','C','C','C','C'],
           'math':  [85, 90, 88, 70, 75, 95, 92, 88, 90],
           'eng':   [80, 85, 82, 78, 74, 90, 88, 85, 87]}

df = pd.DataFrame(data_dic)

print(df), print('='*40)
```

**'여러 열'에 대해 '여러 집계' 적용**

- 계층적 컬럼이 생김

```python
result1 = df.groupby('class')[['math','eng']].agg(['mean','std'])

print(result1), print('='*40)
```

- dictionary + 여러 집계를 한 열에 넣을 수도 있음

```python
result2 = df.groupby('class').agg({
    'math': ['mean', 'max', 'min'],
    'eng': 'mean'})

print(result2)
```

**agg() 함수: agg 단독 사용**

```python
df = pd.DataFrame({
    'class': ['A', 'A', 'A', 'B', 'B', 'B'],
    'name': ['원이', '이안', '리나', '유진', '원영', '원희'],
    'math': [85, 95, 70, 60, 95, 88],
    'eng':  [90, 80, 85, 70, 100, 95]})

print(df), print('='*40)
```

**Case1: 전체 데이터에 여러 함수 적용**

- groupby 없이 df 바로 뒤에 .agg()를 붙이고 리스트를 전달

주의: df의 class/name 열은 문자열로, mean, std, var, sum 적용안됨

result1 = df.agg('mean')

```python
result1 = df.agg(['count', 'max'])

print(result1), print('='*40)

result2 = df[['math', 'eng']].agg(['mean', 'max', 'min'])

print(result2), print('='*40)
```

Case2: 전체 데이터에서 열마다 서로 다른 함수 적용

- agg() 함수 안에 딕셔너리 {'열이름': '함수이름'} 형태로 매핑

```python
result3 = df.agg({'math':'mean', 'eng':'sum', 'name':'count'})

print(result3), print('='*40)
```

Case3: 열마다 여러 개의 서로 다른 함수 적용 (딕셔너리 + 리스트 혼합)

- 딕셔너리의 Value 자리에 복수 개의 함수를 리스트 [' ', ' ']로 넣음

```python
result4 = df.agg({'math': ['mean', 'min'], # 수학: 평균과 최소값
                  'eng': 'max'})           # 영어: 최대값

print(result4)

df = pd.DataFrame({'class': ['A','A','B','B','C'],
                   'name': ['Jang','Ann','Kim','Lee','Park'],
                   'score': [90, 85, 70, 88, 95]})

print(df), print('='*30)

result1 = df.groupby('class')['score'].agg('mean')   # 대괄호 1개 -> Series

result2 = df.groupby('class')['score'].mean()

result3 = df.groupby('class')[['score']].agg('mean') # 대괄호 2개 -> DataFrame

print(result1), print('='*30)

print(result2), print('='*30)

print(result3), print('='*30)
```

**사용자 정의 함수 (custom function) 적용**

- 각 반의 (최고점 - 최저점) 점수 격차

**method 1: def 함수 사용**

```python
def get_range(x):
```

여기서 x는 각 class의 'score' 열 데이터 (series)임

return x.max() - x.min()

```python
result4 = df.groupby('class')['score'].agg(['mean', get_range])

print(result4), print('='*30)
```

method 2: labmda 사용 -> 커스텀 함수 이름이 자동으로 <lambda>로 표시됨

```python
result5 = df.groupby('class')['score'].agg(['mean', lambda x: x.max()-x.min()])

print(result5), print('='*30)

result6 = df.groupby('class').agg(   # 집계와 동시에 결과 열 이름을 바꿈
    mean_val = ('score', 'mean'),
    range_val = ('score', lambda x: x.max() - x.min()))

print(result6)
```

## 10. 그룹 기반 변환 및 필터링 — transform · filter

### 10.1 transform()

- 그룹별로 계산된 값을 "원본 데이터의 형태 (행의 개수)를 유지"한 채

채워 넣어주는 변환기

- groupby()는 "집계 결과가 그룹 수만큼 줄어들지만", transform()은 원래 행 개수를 유지

**transform() 작동 방식**

- 예) class별 평균을 계산하고, 각 학생에게 본인의 class 평균을 다시 붙여줌

  - Split (class별로 나눔) -> Apply (각 class에서 평균 계산)

  - > Combine (평균값을 원래 각 행 위치에 맞게 복원)

**transform( ) 함수 vs. agg( ) 함수**

- 결정적인 차이는 결과를 반환할 때, "데이터의 형태가 변하는가?"에 있음

- agg( ) 함수 : 데이터 압축

  - 그룹별로 계산된 단 하나의 대표 숫자만 남김

- transform( ) 함수 : 데이터 유지 및 확장

  - 각 행이 속한 그룹의 통계치를 구한 뒤, 원본 데이터의 모든 행에 그대로 복사해서 채워줌

기본 문법:

- groupby( ) + transform( ) 사용 시

df.groupby('기준 열')['계산할 열'].transform('집계함수')

df.groupby('기준 열').transform('집계함수')

**보통 아래와 같은 형태로 많이 사용함**

df['새로운_열_이름'] = df.groupby('기준 열')['계산할 열'].transform('집계함수')

**transform 단독 사용시 -> 비추천**

```python
df = pd.DataFrame({'class': ['A','A','A','B','B','C','C','C','C'],
                   'math':  [85, 90, 88, 70, 75, 95, 92, 88, 90],
                   'eng':   [80, 85, 82, 78, 74, 90, 88, 85, 87]})

print(df), print('='*40)
```

**agg() vs. transform()**

```python
agg_result = df.groupby('class')['math'].agg('mean')

print(agg_result), print('='*40)

transform_result = df.groupby('class')['math'].transform('mean')

print(transform_result), print('='*40)
```

**df.groupby('기준 열').transform()**

class열을 기준으로 math와 eng의 평균을 계산 후, 원본 모양으로 반환

```python
transform_df = df.groupby('class').transform('mean')

print(transform_df), print('='*40)
```

**그룹별 평균을 각 데이터에 추가**

```python
df['math_mean'] = df.groupby('class')['math'].transform('mean')

print(df), print('='*40)
```

**파생 변수 생성: 그룹별 평균과 차이 계산**

```python
df['math_diff'] = df['math'] - df['math_mean']

print(df)
```

### 10.2 filter()

- 조건에 맞는 그룹만 남기고, 그렇지 않은 그룹은 통째로 제거함

- 개별 행의 값이 아닌, '그룹의 통계치'를 기준으로 그룹의 생존 여부를 결정할 때 사용

**일반 필터링 vs. 그룹 기반 filter() 함수**

- 일반 필터링 (예: df[df['score'] >= 80])

  - 각 행 (학생)의 점수를 하나씩 검사

  - > 소속 반에 상관없이 개인 점수가 80점 이상인 학생만 남김

- 그룹 기반 filter() 함수 (예:df.groupby('class').filter(...))

  - 그룹 (class) 전체의 요약 통계치 (예: 반 평균)를 먼저 계산

  - > "class 평균이 80점 이상" 이라는 조건을 걸면, 개인 점수와 상관없이 해당 그룹 전체가 통째로 살아남거나 제거됨

- 예시

  - 학생 수가 3명 이상인 class만 남기기

  - 평균 점수가 80점 이상인 class만 남기기

- 기본 문법:

df.groupby('기준 열').filter(lambda x: 조건식)

df.groupby('기준 열').filter(일반 함수)

- .filter(조건을 판별할 함수) 형태로, 주로 lambda 나 def 함수를 사용

  - 이 함수는 함수 내부에서 각 그룹을 심사한 뒤, 반드시 True / False를 반환해야 함

- 매개변수 x : groupby()에 의해 쪼개진

각 그룹의 데이터프레임 전체가 x에 전달됨

- 조건식 작성 규칙

  - x가 데이터프레임 구조이므로, 반드시 x['score'].mean()>80 또는

x['name'].count()>=3 처럼 그룹의 통계치를 반환하는 조건식 사용

- 최종 반환 형태

  - 조건을 통과한 그룹의 원본 행(row)들이 그대로 유지됨

  - 즉, 조건에 따라 전채 행의 개수는 줄어들지만, 원본 데이터프레임의 컬럼 구조와 형태를 그대로 유지

**filter() 함수: lambda 함수**

```python
df = pd.DataFrame({
    'class': ['A','A','A','B','B','C'],
    'name':  ['Jang','Lee','Park','Kim','Jung','Han'],
    'score': [90,   85,   70,   60,   75,   95]})

print(df), print('='*30)
```

**1. 그룹 크기가 2명 이상인 class만 남기기**

```python
result1 = df.groupby('class').filter(lambda x: len(x) >= 2)

print(result1), print('='*30)
```

**2. 평균 점수가 80 이상인 class만 남기기**

```python
result2 = df.groupby('class').filter(lambda x: x['score'].mean()>=80)

print(result2), print('='*30)
```

3. 그룹 내 최소 점수가 60 이상인 class만 남기기

```python
result3 = df.groupby('class').filter(lambda x: x['score'].min()>=60)

print(result3)
```

**filter() 함수: def 함수**

```python
df = pd.DataFrame({
    'class': ['A','A','A','B','B','C'],
    'name':  ['Jang','Lee','Park','Kim','Jung','Han'],
    'score': [90,   85,   70,   60,   75,   95]})

print(df), print('='*30)
```

**1. 그룹 크기가 2명 이상인 class만 남기기**

```python
def check_size(x):

    return len(x) >= 2

result1 = df.groupby('class').filter(check_size)

print(result1), print('='*30)
```

**2. 평균 점수가 80 이상인 class만 남기기**

```python
def check_mean(x):

    return x['score'].mean() >= 80

result2 = df.groupby('class').filter(check_mean)

print(result2), print('='*30)
```

3. 그룹 내 최소 점수가 60 이상인 class만 남기기

```python
def check_min(x):

    return x['score'].min() >= 60

result3 = df.groupby('class').filter(check_min)
```

## 11. 다차원 데이터 요약과 피벗 테이블 — pivot_table()

**pivot_table()함수**

- 수많은 행으로 이루어진 데이터셋을 내가 원하는

가로축 (column)과 세로축 (index)을 기준으로 교차 분석하여

격자형 요약 표 (2차원 행렬 형태)로 재구성하는 함수임

- groupby().agg(): 세로형 요약

  - 데이터를 요약할 때 기준들을 무조건 세로로만 길게 쌓아서 보여줌

  - 한눈에 정보를 파악하기에는 가독성이 떨어짐

- pivot_table(): 바둑판형 입체 요약

  - 기준 하나는 세로(행)에 배치하고, 또 다른 기준 하나는 가로(열)에

배치하여 바둑판 모양의 격자 표를 만듦

  - 행과 열이 만나는 교차점마다 요약 통계치가 채워져서 가독성이 좋음

- 기본 문법

df.pivot_table(index=′세로축′, columns=′가로축′, values=′계산할열′, aggfunc=′집계함수′)

- index (세로축 기준): 표의 가장 왼쪽에 행 이름으로 내려올 기준 열을 지정함

- columns (가로축 기준): 표의 가장 위쪽에 열 이름으로 나열될 기준 열을 지정함

- values (계산할 열): 행과 열이 교차하는 칸에 집계하고 싶은 숫자 열을 지정함

- aggfunc (집계 방식): 어떤 수학적 계산을 할지 지정함

  - 기본값: 'mean'

  - agg() 함수에서 사용했던 집계 함수나 사용자 정의 함수 등을 사용할 수 있음

**pivot_table() 함수**

**class와 gender가 섞여 있는 성적 데이터**

```python
df = pd.DataFrame({
    'class': ['A', 'A', 'A', 'A', 'B', 'B', 'B', 'B'],
    'gender': ['남', '남', '여', '여', '남', '여', '남', '여'],
    'score': [85, 95, 90, 80, 70, 100, 60, 80]
})

print(df), print('='*30)
```

**groupby 방식 -> 세로로 길게 출력됨**

```python
groupby_result = df.groupby(['class', 'gender'])['score'].mean()

print(groupby_result), print('='*30)
```

pivot_table 방식 -> 엑셀 같은 격자 표로 출력됨

```python
pivot_result = df.pivot_table(index='class', columns='gender',
                              values='score', aggfunc='mean')

print(pivot_result), print('='*30)
```

pivot_table의 margins=True 옵션

margins=True를 넣으면, 엑셀처럼 가로/세로의 총합계(All)를 자동으로 계산해 줌

```python
pivot_total = df.pivot_table(index='class', columns='gender',
                 values='score', aggfunc='mean', margins=True)

print(pivot_total)
```

**데이터에 B반 여성 데이터가 하나도 없다고 가정**

```python
df_nan = df.drop(index=[5, 7]) # B반 여학생 데이터 2명을 의도적으로 삭제

print(df_nan), print('='*30)

pivot_nan = df_nan.pivot_table(index='class', columns='gender',
                               values='score', aggfunc='mean')

print(pivot_nan), print('='*30)
```

fill_value 옵션 -> 결측치(NaN)를 다른 값으로 처리

```python
pivot_nan_fill_value = df_nan.pivot_table(index='class', columns='gender',
                               values='score', aggfunc='mean',
                               fill_value=0) # NaN 대신 0으로 채우기

print(pivot_nan_fill_value), print('='*30)
```

aggfunc=['mean', 'count'] 처럼 리스트로 묶어주면 2중 컬럼 격자 표가 완성

```python
pivot_multi = df_nan.pivot_table(index='class', columns='gender',
                             values='score', aggfunc=['mean', 'count'])

print(pivot_multi)
```
