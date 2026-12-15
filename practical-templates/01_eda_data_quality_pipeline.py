"""01. EDA · 데이터 품질 점검 파이프라인 (실무 템플릿)

새 데이터를 받았을 때 **가장 먼저 5분 안에 하는 점검**을 함수로 묶었습니다.
노트북에서 셀을 하나씩 돌려 확인하던 일을, 매번 같은 기준으로 돌아가는 코드로 만드는 것이 목적입니다.

    python 01_eda_data_quality_pipeline.py                 # data/orders.csv 로 실행
    python 01_eda_data_quality_pipeline.py --path 내파일.csv --key order_id

점검 항목
    1. 로딩          읽기 옵션 + 메모리 최적화(downcast, category) + 청크 읽기
    2. 프로파일링    컬럼별 타입·결측·고유값·메모리
    3. 결측치        개수·비율 + "같은 행에서 함께 비는" 패턴
    4. 중복          완전 중복 행 / 업무 키 중복
    5. 이상치        IQR(1.5·IQR) 과 Z-score(±3σ) 두 기준 비교
    6. 표기 불일치   앞뒤 공백·대소문자·유사 표기(alias) 탐지
    7. 품질 게이트   기준을 넘으면 경고를 모아 한 줄로 보고 (자동화·CI 연결용)

실무 포인트
    - 결측·이상치를 **지우기 전에** 왜 생겼는지 먼저 본다. 숫자만 보고 지우면 표본 편향이 생긴다.
    - IQR 은 극단값에, Z-score 는 정규분포 가정에 강하다. 두 결과가 다르면 분포를 의심한다.
    - 품질 점검은 사람이 눈으로 하는 게 아니라 **매 실행마다 같은 기준으로** 돌아가야 한다.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"

# 실무에서 자주 쓰는 품질 기준선. 팀·도메인에 맞게 바꿔 쓴다.
QUALITY_RULES = {
    "max_null_ratio": 0.05,        # 컬럼 결측률 5% 초과 시 경고
    "max_duplicate_ratio": 0.01,   # 키 중복률 1% 초과 시 경고
    "max_outlier_ratio": 0.02,     # IQR 기준 이상치 2% 초과 시 경고
}


# ──────────────────────────────────────────────────────────────────────────────
# 1. 로딩
# ──────────────────────────────────────────────────────────────────────────────
def load_csv(
    path: str | Path,
    *,
    usecols: list[str] | None = None,
    parse_dates: list[str] | None = None,
    encoding: str = "utf-8-sig",
    chunksize: int | None = None,
) -> pd.DataFrame:
    """메모리를 아끼는 CSV 로더.

    - `usecols` 로 필요한 컬럼만 읽는다(가장 효과가 큰 최적화).
    - 수치형은 int64/float64 → 작은 타입으로 downcast, 반복 문자열은 category 로 바꾼다.
    - 파일이 메모리보다 크면 `chunksize` 로 나눠 읽고 이어 붙인다.
    """
    read_kwargs = dict(encoding=encoding, parse_dates=parse_dates, low_memory=False)
    if usecols is not None:
        read_kwargs["usecols"] = usecols

    if chunksize is None:
        df = pd.read_csv(path, **read_kwargs)
    else:
        parts = [chunk for chunk in pd.read_csv(path, chunksize=chunksize, **read_kwargs)]
        df = pd.concat(parts, ignore_index=True)

    return optimize_dtypes(df)


def optimize_dtypes(df: pd.DataFrame, category_threshold: float = 0.5) -> pd.DataFrame:
    """수치형 downcast + 저카디널리티 문자열을 category 로 변환해 메모리를 줄인다."""
    out = df.copy()

    for col in out.select_dtypes(include=["integer"]).columns:
        out[col] = pd.to_numeric(out[col], downcast="integer")
    for col in out.select_dtypes(include=["floating"]).columns:
        out[col] = pd.to_numeric(out[col], downcast="float")

    n_rows = max(len(out), 1)
    for col in out.select_dtypes(include=["object", "string"]).columns:
        ratio = out[col].nunique(dropna=True) / n_rows
        if ratio < category_threshold:
            out[col] = out[col].astype("category")

    return out


def memory_usage_report(df: pd.DataFrame) -> pd.DataFrame:
    """컬럼별 메모리 사용량(내림차순). 어디를 줄여야 하는지 바로 보인다."""
    usage = df.memory_usage(deep=True).drop("Index", errors="ignore")
    report = pd.DataFrame(
        {
            "dtype": df.dtypes.astype(str),
            "memory_MB": (usage / 1024**2).round(2),
        }
    )
    report["memory_pct"] = (report["memory_MB"] / report["memory_MB"].sum() * 100).round(1)
    return report.sort_values("memory_MB", ascending=False)


# ──────────────────────────────────────────────────────────────────────────────
# 2. 프로파일링
# ──────────────────────────────────────────────────────────────────────────────
def profile_columns(df: pd.DataFrame) -> pd.DataFrame:
    """컬럼별 타입·결측·고유값·대표값을 한 표로."""
    return pd.DataFrame(
        {
            "dtype": df.dtypes.astype(str),
            "non_null": df.notna().sum(),
            "null": df.isna().sum(),
            "null_ratio(%)": (df.isna().mean() * 100).round(2),
            "unique": df.nunique(dropna=True),
            "sample": [df[c].dropna().iloc[0] if df[c].notna().any() else None for c in df.columns],
        }
    )


# ──────────────────────────────────────────────────────────────────────────────
# 3. 결측치
# ──────────────────────────────────────────────────────────────────────────────
def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    """결측 개수·비율과 함께, '같은 행에서 함께 비는' 결측 패턴을 찾는다."""
    null = df.isna()
    report = pd.DataFrame(
        {
            "null": null.sum(),
            "null_ratio(%)": (null.mean() * 100).round(2),
        }
    )
    # 결측이 있는 행만 놓고 보면, 어떤 컬럼끼리 같이 비는지 알 수 있다.
    rows_with_null = null.sum(axis=1)
    report["rows_missing_together"] = [
        int((null[col] & (rows_with_null > 1)).sum()) for col in df.columns
    ]
    report["suggestion"] = [
        "행 삭제 또는 대체 검토" if r > 0.2 else ("평균·중앙값·최빈값 대체 검토" if r > 0 else "-")
        for r in report["null_ratio(%)"] / 100
    ]
    return report.sort_values("null_ratio(%)", ascending=False)


# ──────────────────────────────────────────────────────────────────────────────
# 4. 중복
# ──────────────────────────────────────────────────────────────────────────────
def duplicate_report(df: pd.DataFrame, key: str | list[str] | None = None) -> dict[str, float]:
    """완전 중복 행과 업무 키 중복을 구분해서 센다.

    완전 중복은 수집 오류가 많고, 키 중복은 업무상 정상(재결제·재로그 등)일 수 있다.
    """
    n = len(df)
    full_dup = int(df.duplicated().sum())
    result = {
        "rows": n,
        "full_duplicate_rows": full_dup,
        "full_duplicate_ratio(%)": round(full_dup / n * 100, 2),
    }
    if key is not None:
        key_dup = int(df.duplicated(subset=key).sum())
        result["key"] = key if isinstance(key, str) else ",".join(key)
        result["key_duplicate_rows"] = key_dup
        result["key_duplicate_ratio(%)"] = round(key_dup / n * 100, 2)
    return result


# ──────────────────────────────────────────────────────────────────────────────
# 5. 이상치
# ──────────────────────────────────────────────────────────────────────────────
def outliers_iqr(series: pd.Series, k: float = 1.5) -> pd.Series:
    """1사분위·3사분위에서 1.5·IQR 을 벗어난 값을 True 로 표시."""
    clean = series.dropna()
    if clean.empty:
        return pd.Series(False, index=series.index)
    q1, q3 = clean.quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - k * iqr, q3 + k * iqr
    return (series < lower) | (series > upper)


def outliers_zscore(series: pd.Series, threshold: float = 3.0) -> pd.Series:
    """평균에서 표준편차 threshold 배 이상 떨어진 값을 True 로 표시."""
    clean = series.dropna()
    if clean.empty or clean.std(ddof=0) == 0:
        return pd.Series(False, index=series.index)
    z = (series - clean.mean()) / clean.std(ddof=0)
    return z.abs() > threshold


def outlier_report(df: pd.DataFrame, columns: list[str] | None = None) -> pd.DataFrame:
    """수치형 컬럼별로 IQR·Z-score 두 기준의 이상치 개수를 나란히 비교한다."""
    cols = columns or df.select_dtypes(include="number").columns.tolist()
    rows = []
    for col in cols:
        s = df[col].dropna()
        if s.empty:
            continue
        q1, q3 = s.quantile([0.25, 0.75])
        iqr_mask = outliers_iqr(df[col])
        z_mask = outliers_zscore(df[col])
        rows.append(
            {
                "column": col,
                "Q1": round(q1, 1),
                "Q3": round(q3, 1),
                "IQR_lower": round(q1 - 1.5 * (q3 - q1), 1),
                "IQR_upper": round(q3 + 1.5 * (q3 - q1), 1),
                "min": round(s.min(), 1),
                "max": round(s.max(), 1),
                "outlier_iqr": int(iqr_mask.sum()),
                "outlier_iqr(%)": round(iqr_mask.mean() * 100, 2),
                "outlier_z": int(z_mask.sum()),
                "outlier_z(%)": round(z_mask.mean() * 100, 2),
            }
        )
    return pd.DataFrame(rows)


# ──────────────────────────────────────────────────────────────────────────────
# 6. 표기 불일치
# ──────────────────────────────────────────────────────────────────────────────
def categorical_issues(df: pd.DataFrame, columns: list[str] | None = None) -> pd.DataFrame:
    """범주형 컬럼의 표기 문제를 찾는다.

    '패션' / ' 패션 ' / 'digital' / '디지털' 처럼 사람이 보기엔 같은 값이
    코드에서는 다른 값이 되어 집계가 틀어지는 경우를 잡아낸다.
    """
    cols = columns or df.select_dtypes(include=["object", "string", "category"]).columns.tolist()
    rows = []
    for col in cols:
        s = df[col].dropna().astype(str)
        if s.empty:
            continue
        stripped = s.str.strip()
        lowered = stripped.str.lower()
        whitespace = int((s != stripped).sum())          # 앞뒤 공백이 있는 행 수
        case_issue = int(stripped.nunique() - lowered.nunique())   # 대소문자·표기 차이로 갈라진 값 수
        empty_like = int(stripped.isin(["", "-", "N/A", "NA", "null", "None", "nan"]).sum())
        rows.append(
            {
                "column": col,
                "unique_raw": s.nunique(),
                "unique_normalized": stripped.str.lower().nunique(),
                "whitespace": whitespace,
                "case_or_alias": case_issue,
                "placeholder_like": empty_like,
            }
        )
    return pd.DataFrame(rows)


def normalize_category(series: pd.Series, mapping: dict[str, str] | None = None) -> pd.Series:
    """공백 제거 → 소문자화 → (선택) alias 매핑으로 범주를 정규화한다."""
    out = series.astype("string").str.strip().str.lower()
    if mapping:
        out = out.replace({k.lower(): v for k, v in mapping.items()})
    return out.astype("category")


# ──────────────────────────────────────────────────────────────────────────────
# 7. 품질 게이트
# ──────────────────────────────────────────────────────────────────────────────
def quality_gate(
    df: pd.DataFrame,
    *,
    key: str | list[str] | None = None,
    rules: dict[str, float] | None = None,
) -> list[dict[str, object]]:
    """기준선을 넘은 항목을 모아 돌려준다. 비어 있으면 '통과'."""
    rules = {**QUALITY_RULES, **(rules or {})}
    issues: list[dict[str, object]] = []

    for col, ratio in df.isna().mean().items():
        if ratio > rules["max_null_ratio"]:
            issues.append(
                {
                    "severity": "WARN",
                    "check": "결측률",
                    "column": col,
                    "value": round(ratio * 100, 2),
                    "limit": rules["max_null_ratio"] * 100,
                }
            )

    dup = duplicate_report(df, key)
    if dup["full_duplicate_ratio(%)"] > rules["max_duplicate_ratio"] * 100:
        issues.append(
            {"severity": "WARN", "check": "완전 중복", "column": "(전체 행)",
             "value": dup["full_duplicate_ratio(%)"], "limit": rules["max_duplicate_ratio"] * 100}
        )

    for _, row in outlier_report(df).iterrows():
        if row["outlier_iqr(%)"] > rules["max_outlier_ratio"] * 100:
            issues.append(
                {"severity": "WARN", "check": "이상치(IQR)", "column": row["column"],
                 "value": row["outlier_iqr(%)"], "limit": rules["max_outlier_ratio"] * 100}
            )

    return issues


def run(path: str | Path, key: str | None = None, top_n: int = 5) -> dict[str, object]:
    """점검 전체를 한 번에 돌리고 화면에 보고서를 찍는다."""
    path = Path(path)
    if not path.exists():
        raise SystemExit(
            f"파일이 없습니다: {path}\n먼저 `python data/make_sample_data.py` 로 샘플 데이터를 만드세요."
        )

    print(f"\n{'=' * 78}\n■ 데이터 품질 점검: {path.name}\n{'=' * 78}")

    # 1) 로딩 전후 메모리 비교
    raw_bytes = path.stat().st_size / 1024**2
    header = pd.read_csv(path, nrows=0, encoding="utf-8-sig").columns
    date_cols = [c for c in ("order_date", "event_time", "date") if c in header]
    df = load_csv(path, parse_dates=date_cols)
    optimized = optimize_dtypes(df)
    print(f"\n[1] 로딩  {len(df):,}행 × {df.shape[1]}열 · 원본 {raw_bytes:.2f}MB → "
          f"DataFrame {optimized.memory_usage(deep=True).sum() / 1024**2:.2f}MB")
    print("\n컬럼별 메모리 상위:")
    print(memory_usage_report(df).head(top_n).to_string())

    # 2) 프로파일
    print("\n[2] 컬럼 프로파일")
    print(profile_columns(df).to_string())

    # 3) 결측
    print("\n[3] 결측치")
    missing = missing_report(df)
    print(missing[missing["null"] > 0].to_string() if missing["null"].sum() else "  결측 없음")

    # 4) 중복
    print("\n[4] 중복")
    for name, value in duplicate_report(df, key).items():
        print(f"  {name}: {value}")

    # 5) 이상치
    print("\n[5] 이상치 (IQR 1.5배 / Z-score ±3)")
    outlier_tbl = outlier_report(df)
    print(outlier_tbl.to_string(index=False))
    degenerate = outlier_tbl.loc[outlier_tbl["Q1"] == outlier_tbl["Q3"], "column"].tolist()
    if degenerate:
        print(f"  ※ {', '.join(degenerate)}: Q1 = Q3 (한쪽으로 몰린 분포) → IQR 기준은 과하게 잡힌다. "
              "Z-score 나 업무 임계값을 같이 볼 것.")

    # 6) 표기 불일치
    print("\n[6] 범주형 표기 점검")
    print(categorical_issues(df).to_string(index=False))

    # 예시: 정규화 후 값의 개수가 줄어드는 것을 확인
    if "category" in df.columns:
        before = df["category"].nunique(dropna=True)
        normalized = normalize_category(df["category"])
        mapped = normalize_category(df["category"], {"digital": "디지털"})
        print(f"  → category 정규화: {before}개 → 공백·대소문자 정리 {normalized.nunique()}개 "
              f"→ alias 매핑 {mapped.nunique()}개")

    # 7) 품질 게이트
    print("\n[7] 품질 게이트")
    issues = quality_gate(df, key=key)
    if not issues:
        print("  ✅ 모든 기준 통과")
    else:
        for issue in issues:
            print(f"  ⚠️  {issue['check']:<10} {issue['column']:<16} "
                  f"{issue['value']} (기준 {issue['limit']})")

    return {"dataframe": df, "profile": profile_columns(df), "missing": missing,
            "outliers": outlier_report(df), "issues": issues}


def main() -> None:
    parser = argparse.ArgumentParser(description="EDA · 데이터 품질 점검")
    parser.add_argument("--path", default=str(DATA_DIR / "orders.csv"), help="점검할 CSV 경로")
    parser.add_argument("--key", default="order_id", help="업무 키 컬럼(중복 점검용)")
    parser.add_argument("--top", type=int, default=5, help="메모리 상위 몇 개 컬럼을 볼지")
    args = parser.parse_args()

    run(args.path, key=args.key, top_n=args.top)


if __name__ == "__main__":
    main()
