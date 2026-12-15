"""실습용 샘플 데이터 생성기 (재현 가능)

실무 템플릿 01~05 는 회사 데이터를 바로 쓸 수 없으므로, **같은 스키마의 샘플 데이터**를
고정 시드(seed=42)로 만들어 씁니다. 언제 다시 실행해도 같은 파일이 나오므로
노트북의 출력·수치가 그대로 재현됩니다.

    python data/make_sample_data.py            # data/ 폴더에 CSV 4개 생성
    python data/make_sample_data.py --rows 5000 # 규모를 키워서 생성

만들어지는 파일
    orders.csv      이커머스 주문 (02 RFM·코호트, 01 EDA 품질 점검)
    events.csv      퍼널 이벤트 (05 SQL 퍼널 전환율)
    daily_kpi.csv   일별 방문자·가입·매출 KPI (04 시계열 이상탐지)
    ab_test.csv     A/B 테스트 사용자 단위 결과 (03 통계 검정)

⚠️ 모든 값은 난수로 만든 가상 데이터입니다. 실제 회사·사람과 관계가 없습니다.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
DATA_DIR = Path(__file__).resolve().parent

CATEGORIES = ["패션", "뷰티", "식품", "디지털", "리빙"]
CATEGORY_PRICE = {"패션": 45000, "뷰티": 28000, "식품": 18000, "디지털": 120000, "리빙": 35000}
CHANNELS = ["검색", "SNS", "이메일", "제휴", "직접유입"]
CHANNEL_W = [0.34, 0.26, 0.12, 0.14, 0.14]
REGIONS = ["서울", "경기", "인천", "부산", "대구", "광주", "대전"]
REGION_W = [0.32, 0.26, 0.09, 0.12, 0.08, 0.07, 0.06]
EVENTS = ["view", "add_to_cart", "checkout_start", "purchase"]


def _customers(rng: np.random.Generator, n_customers: int, start, end) -> pd.DataFrame:
    """고객 마스터. 가입일과 '구매 성향(활성도)'을 먼저 정해 둔다."""
    signup = pd.to_datetime(start) + pd.to_timedelta(
        rng.integers(0, (pd.Timestamp(end) - pd.Timestamp(start)).days, n_customers), unit="D"
    )

    # 고객 세그먼트: 헤비(10%) / 미들(30%) / 라이트(60%)
    seg = rng.choice(["heavy", "middle", "light"], size=n_customers, p=[0.10, 0.30, 0.60])

    # 가입 후 '살아 있는' 기간(개월). 실제 서비스처럼 대부분은 몇 달 안에 이탈하고,
    # 소수(헤비)가 오래 남는다. 이 구조가 코호트 리텐션 곡선의 모양을 만든다.
    lifetime_params = {"heavy": (14.0, 6.0), "middle": (7.0, 3.0), "light": (2.5, 1.5)}
    lifetime_months = np.array(
        [max(0.5, rng.gamma(*lifetime_params[s])) for s in seg]
    )

    return pd.DataFrame(
        {
            "customer_id": [f"C{idx:05d}" for idx in range(1, n_customers + 1)],
            "signup_date": signup,
            "region": rng.choice(REGIONS, size=n_customers, p=REGION_W),
            "segment_true": seg,
            "_lifetime_days": (lifetime_months * 30.4).round().astype(int),
        }
    )


def make_orders(rng: np.random.Generator, n_customers: int, n_orders: int, start, end) -> pd.DataFrame:
    """주문 데이터 + 실무에서 흔한 '더러운 데이터'를 일부러 섞는다."""
    customers = _customers(rng, n_customers, start, end)
    days = pd.date_range(start, end, freq="D")
    end_date = days[-1]

    # 주문일 후보: 가입일 ~ min(마지막 날짜, 가입일 + 활동 기간)
    signup_arr = customers["signup_date"].to_numpy()
    lifetime_arr = customers["_lifetime_days"].to_numpy()
    cust_ids = customers["customer_id"].to_numpy()
    regions = customers["region"].to_numpy()

    customer_idx = rng.integers(0, n_customers, n_orders)
    order_days = []
    for idx in customer_idx:
        active_end = min(signup_arr[idx] + np.timedelta64(int(lifetime_arr[idx]), "D"), end_date.to_datetime64())
        if active_end <= signup_arr[idx]:
            continue
        span = (active_end - signup_arr[idx]).astype("timedelta64[D]").astype(int)
        offset = int(rng.beta(1.3, 1.6) * span)      # 가입 직후가 조금 더 활발하다
        order_days.append(signup_arr[idx] + np.timedelta64(min(offset, span), "D"))

    rows = []
    for order_day, idx in zip(order_days, customer_idx):
        category = rng.choice(CATEGORIES, p=[0.28, 0.24, 0.2, 0.16, 0.12])
        base = CATEGORY_PRICE[category]
        unit_price = int(max(3900, rng.lognormal(np.log(base), 0.45)))
        quantity = int(rng.choice([1, 1, 1, 2, 2, 3], p=[0.55, 0.15, 0.1, 0.1, 0.06, 0.04]))
        discount = round(float(rng.choice([0, 0, 0.05, 0.1, 0.15, 0.2, 0.3], p=[0.4, 0.1, 0.15, 0.15, 0.1, 0.07, 0.03])), 2)
        rows.append(
            {
                "order_id": f"O{len(rows) + 1:06d}",
                "customer_id": cust_ids[idx],
                "order_date": pd.Timestamp(order_day).strftime("%Y-%m-%d"),
                "category": category,
                "channel": rng.choice(CHANNELS, p=CHANNEL_W),
                "quantity": quantity,
                "unit_price": unit_price,
                "discount_rate": discount,
            }
        )

    df = pd.DataFrame(rows)
    df["amount"] = (df["quantity"] * df["unit_price"] * (1 - df["discount_rate"])).round(0)
    df["status"] = rng.choice(["완료", "완료", "완료", "완료", "취소", "반품"], size=len(df), p=[0.55, 0.15, 0.1, 0.05, 0.1, 0.05])

    # ── 일부러 넣는 품질 문제 (01번 EDA 템플릿이 잡아내는 대상) ──────────────
    df = df.sample(frac=1.0, random_state=SEED).reset_index(drop=True)   # 순서 섞기

    # (1) 결측: 채널 3%, 할인율 2% 를 비운다
    df.loc[df.sample(frac=0.03, random_state=1).index, "channel"] = np.nan
    df.loc[df.sample(frac=0.02, random_state=2).index, "discount_rate"] = np.nan

    # (2) 중복 주문: 같은 주문이 두 번 찍힌 경우 20건
    dup = df.sample(20, random_state=3)
    df = pd.concat([df, dup], ignore_index=True)

    # (3) 표기 불일치: 카테고리 앞뒤 공백·대소문자·유사 표기
    dirty_idx = df.sample(frac=0.02, random_state=4).index
    df.loc[dirty_idx, "category"] = df.loc[dirty_idx, "category"].map(
        lambda v: f" {v} " if isinstance(v, str) else v
    )
    alias_idx = df.sample(frac=0.01, random_state=5).index
    df.loc[alias_idx, "category"] = "digital"

    # (4) 단위 오입력: 수량이 999 인 주문 3건, 금액 자릿수 오류 2건
    df.loc[df.sample(3, random_state=6).index, "quantity"] = 999
    df.loc[df.sample(2, random_state=7).index, "amount"] = df["amount"] * 100

    df["amount"] = df["amount"].round(0)
    return df.reset_index(drop=True)


def make_events(rng: np.random.Generator, n_sessions: int, start, end) -> pd.DataFrame:
    """퍼널 이벤트: 세션마다 view → add_to_cart → checkout_start → purchase 로 이어진다."""
    steps = [
        ("view", 1.00),
        ("add_to_cart", 0.32),
        ("checkout_start", 0.55),
        ("purchase", 0.62),
    ]
    days = pd.date_range(start, end, freq="D")
    day_choice = rng.choice(days, size=n_sessions)
    devices = rng.choice(["mobile", "desktop", "tablet"], size=n_sessions, p=[0.68, 0.27, 0.05])

    rows = []
    for session_idx in range(n_sessions):
        user_id = f"U{int(rng.integers(1, n_sessions // 2 + 1)):05d}"
        session_id = f"S{session_idx + 1:06d}"
        # 모바일 전환율을 살짝 낮춰 기기별 차이를 만든다
        device = devices[session_idx]
        penalty = 0.85 if device == "mobile" else 1.0
        base_time = pd.Timestamp(day_choice[session_idx]) + pd.to_timedelta(int(rng.integers(0, 86400)), unit="s")

        reached = True
        offset = 0
        for step_name, rate in steps:
            if not reached:
                break
            offset += int(rng.integers(5, 240))
            rows.append(
                {
                    "event_id": f"E{len(rows) + 1:07d}",
                    "user_id": user_id,
                    "session_id": session_id,
                    "event_time": (base_time + pd.to_timedelta(offset, unit="s")).strftime("%Y-%m-%d %H:%M:%S"),
                    "event_name": step_name,
                    "device": device,
                }
            )
            if rng.random() > rate * penalty:
                reached = False

    return pd.DataFrame(rows)


def make_daily_kpi(rng: np.random.Generator, start, end) -> pd.DataFrame:
    """일별 KPI: 추세 + 요일 계절성 + 명절 효과 + 이상치 2개."""
    days = pd.date_range(start, end, freq="D")
    n = len(days)
    dow = days.day_of_week.to_numpy()

    trend = np.linspace(3800, 5600, n)                       # 완만한 성장
    weekly = np.where(dow >= 5, 0.86, 1.0)                   # 주말은 방문자가 적다
    seas = 1 + 0.10 * np.sin(2 * np.pi * np.arange(n) / 365.25)
    noise = rng.normal(0, 0.035, n)
    visitors = trend * weekly * seas * (1 + noise)

    # 설·추석 같은 연휴 효과 (해당 주는 매출이 줄고, 다음 주에 회복)
    holiday_boost = np.zeros(n)
    for anchor in ["2024-02-09", "2024-09-16", "2025-01-28", "2025-10-05"]:
        pos = int(np.argmin(np.abs((days - pd.Timestamp(anchor)).days)))
        holiday_boost[max(0, pos - 2) : pos + 1] -= 0.18

    visitors = visitors * (1 + holiday_boost)

    # 이상치 2개: 프로모션으로 방문자가 2배 튄 날, 트래킹 장애로 0.45배로 떨어진 날
    visitors[int(n * 0.42)] *= 2.1
    visitors[int(n * 0.78)] *= 0.45

    visitors = visitors.round().astype(int)
    signup_rate = 0.041 + rng.normal(0, 0.004, n)
    order_rate = 0.028 + rng.normal(0, 0.003, n)
    aov = 58000 + rng.normal(0, 4200, n)

    df = pd.DataFrame(
        {
            "date": days.strftime("%Y-%m-%d"),
            "visitors": visitors,
            "signups": (visitors * signup_rate).round().astype(int),
            "orders": (visitors * order_rate).round().astype(int),
        }
    )
    df["revenue"] = (df["orders"] * aov).round(0)
    df["ad_spend"] = (df["revenue"] * rng.uniform(0.08, 0.12, n)).round(0)
    return df


def make_ab_test(rng: np.random.Generator, n_users: int) -> pd.DataFrame:
    """A/B 테스트: 대조군 전환율 10.5%, 실험군 12.3% 로 설계."""
    group = rng.choice(["control", "treatment"], size=n_users, p=[0.5, 0.5])
    base_rate = np.where(group == "control", 0.105, 0.123)
    converted = (rng.random(n_users) < base_rate).astype(int)
    revenue = np.where(
        converted == 1,
        rng.lognormal(np.log(42000), 0.45, n_users).round(0),
        0.0,
    )
    session_minutes = np.where(
        group == "control",
        rng.gamma(2.2, 2.6, n_users),
        rng.gamma(2.4, 2.7, n_users),
    ).round(1)

    return pd.DataFrame(
        {
            "user_id": [f"U{idx:06d}" for idx in range(1, n_users + 1)],
            "group": group,
            "device": rng.choice(["mobile", "desktop"], size=n_users, p=[0.62, 0.38]),
            "converted": converted,
            "revenue": revenue.round(0),
            "session_minutes": session_minutes,
        }
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="실무 템플릿용 샘플 데이터 생성")
    parser.add_argument("--rows", type=int, default=6000, help="주문 건수 (기본 6000)")
    parser.add_argument("--customers", type=int, default=1200, help="고객 수 (기본 1200)")
    parser.add_argument("--users", type=int, default=40000, help="A/B 테스트 사용자 수 (기본 40000)")
    parser.add_argument("--start", default="2024-01-01")
    parser.add_argument("--end", default="2025-12-31")
    args = parser.parse_args()

    rng = np.random.default_rng(SEED)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    orders = make_orders(rng, args.customers, args.rows, args.start, args.end)
    events = make_events(rng, n_sessions=args.rows // 3, start=args.start, end=args.end)
    kpi = make_daily_kpi(rng, args.start, args.end)
    ab = make_ab_test(rng, args.users)

    for name, frame in [
        ("orders.csv", orders),
        ("events.csv", events),
        ("daily_kpi.csv", kpi),
        ("ab_test.csv", ab),
    ]:
        path = DATA_DIR / name
        frame.to_csv(path, index=False, encoding="utf-8-sig")
        print(f"{path.relative_to(DATA_DIR.parent)}  {len(frame):>7,}행 × {frame.shape[1]}열")

    print("\n샘플 데이터 생성 완료 (seed=42, 재실행해도 동일)")


if __name__ == "__main__":
    main()
