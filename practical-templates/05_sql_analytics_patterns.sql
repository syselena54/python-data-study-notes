-- ============================================================================
-- 05. 실무 SQL 분석 패턴 (SQLite 기준 · PostgreSQL / BigQuery / MySQL 대응 주석 포함)
-- ============================================================================
-- 이 파일의 모든 쿼리는 practical-templates/data 의 샘플 데이터로 **실제 실행 검증**했습니다.
--   python data/build_sqlite.py --run 05_sql_analytics_patterns.sql
--
-- 쓰는 법: 분석 요청이 오면 "이 패턴 중 무엇인가"를 먼저 고른 뒤 컬럼만 바꿔 씁니다.
--   1. 퍼널 전환율            2. 단계별 이탈 · 소요 시간
--   3. 기기별 퍼널 비교       4. 일별 KPI · WoW · 이동평균
--   5. 월별 MoM · YoY         6. 코호트 리텐션
--   7. RFM 세그먼트(NTILE)    8. 중복 제거(ROW_NUMBER)
--   9. 세션 구간 나누기(gaps and islands)  10. 재구매 간격(LAG)
--
-- ── 방언(dialect) 차이 메모 ────────────────────────────────────────────────
--   월 자르기   SQLite/MySQL/PostgreSQL: substr(order_date, 1, 7)
--               PostgreSQL: date_trunc('month', order_date)::date
--               BigQuery  : DATE_TRUNC(order_date, MONTH)
--   일수 차이   SQLite: CAST(julianday(a) - julianday(b) AS INTEGER)
--               PostgreSQL: a::date - b::date        MySQL: DATEDIFF(a, b)
--               BigQuery  : DATE_DIFF(a, b, DAY)
--   나누기 0    NULLIF(분모, 0) 은 4개 모두 지원
--   타입 캐스팅 CAST(x AS INTEGER) 는 공통, PostgreSQL 은 x::int 도 가능
-- ============================================================================


-- ============================================================================
-- 1. 퍼널 전환율 — 세션 기준 단계별 도달률
-- ============================================================================
-- 포인트: 세션 단위로 '각 단계에 도달했는가'를 0/1 플래그로 먼저 만들고,
--         그 다음 SUM 으로 한 번에 비율을 계산한다. 단계마다 COUNT(DISTINCT) 를
--         여러 번 돌리는 것보다 읽기 쉽고 빠르다.
-- ============================================================================
SELECT
    COUNT(*)                                                        AS sessions,
    SUM(has_view)                                                   AS step1_view,
    ROUND(100.0 * SUM(has_view) / COUNT(*), 1)                      AS view_pct,
    SUM(has_cart)                                                   AS step2_add_to_cart,
    ROUND(100.0 * SUM(has_cart) / NULLIF(SUM(has_view), 0), 1)      AS cart_pct_of_view,
    SUM(has_checkout)                                               AS step3_checkout,
    ROUND(100.0 * SUM(has_checkout) / NULLIF(SUM(has_cart), 0), 1)  AS checkout_pct_of_cart,
    SUM(has_purchase)                                               AS step4_purchase,
    ROUND(100.0 * SUM(has_purchase) / NULLIF(SUM(has_checkout), 0), 1) AS purchase_pct_of_checkout,
    ROUND(100.0 * SUM(has_purchase) / NULLIF(SUM(has_view), 0), 1)  AS purchase_pct_of_view
FROM (
    SELECT
        session_id,
        MAX(CASE WHEN event_name = 'view'           THEN 1 ELSE 0 END) AS has_view,
        MAX(CASE WHEN event_name = 'add_to_cart'    THEN 1 ELSE 0 END) AS has_cart,
        MAX(CASE WHEN event_name = 'checkout_start' THEN 1 ELSE 0 END) AS has_checkout,
        MAX(CASE WHEN event_name = 'purchase'       THEN 1 ELSE 0 END) AS has_purchase
    FROM events
    GROUP BY session_id
) s;


-- ============================================================================
-- 2. 단계별 도달 시각 · 소요 시간 (LEAD 로 다음 단계까지 걸린 시간)
-- ============================================================================
-- 포인트: '어디서 이탈하는가'(전환율)와 '얼마나 오래 걸리는가'(소요 시간)는
--         다른 문제다. 결제 단계가 오래 걸리면 UI 문제, 장바구니에서 끊기면 가격/배송비 문제다.
-- ============================================================================
WITH steps AS (
    SELECT
        session_id,
        event_name,
        event_time,
        CASE event_name
            WHEN 'view'           THEN 1
            WHEN 'add_to_cart'    THEN 2
            WHEN 'checkout_start' THEN 3
            WHEN 'purchase'       THEN 4
        END AS step_no,
        LEAD(event_time) OVER (PARTITION BY session_id ORDER BY event_time) AS next_time
    FROM events
)
SELECT
    step_no,
    event_name                                                                    AS step_name,
    COUNT(*)                                                                      AS sessions_reached,
    ROUND(AVG((julianday(next_time) - julianday(event_time)) * 86400), 0)          AS avg_seconds_to_next_step,
    COUNT(*) - COUNT(next_time)                                                   AS sessions_ended_here
FROM steps
GROUP BY step_no, event_name
ORDER BY step_no;
-- PostgreSQL/BigQuery: 초 차이는 EXTRACT(EPOCH FROM next_time - event_time)
--                      또는 TIMESTAMP_DIFF(next_time, event_time, SECOND)


-- ============================================================================
-- 3. 기기별 퍼널 비교 — "모바일 전환이 낮다"를 숫자로
-- ============================================================================
-- 포인트: 전체 전환율 하나만 보면 개선 지점을 못 찾는다. 세그먼트(기기·채널·신규/기존)로
--         나눠 봐야 '어디를 고칠지'가 나온다. 단, 세그먼트를 너무 잘게 쪼개면 표본이 작아진다.
-- ============================================================================
SELECT
    device,
    COUNT(*)                                                        AS sessions,
    SUM(has_cart)                                                   AS to_cart,
    SUM(has_purchase)                                               AS purchases,
    ROUND(100.0 * SUM(has_purchase) / NULLIF(SUM(has_cart), 0), 1)  AS cart_to_purchase_pct,
    ROUND(100.0 * SUM(has_purchase) / COUNT(*), 1)                  AS session_to_purchase_pct
FROM (
    SELECT
        session_id,
        device,
        MAX(CASE WHEN event_name = 'add_to_cart' THEN 1 ELSE 0 END) AS has_cart,
        MAX(CASE WHEN event_name = 'purchase'    THEN 1 ELSE 0 END) AS has_purchase
    FROM events
    GROUP BY session_id, device
) s
GROUP BY device
ORDER BY sessions DESC;


-- ============================================================================
-- 4. 일별 KPI · 전주 대비(WoW) · 7일 이동평균
-- ============================================================================
-- 포인트: LAG(값, 7) 은 '7행 전'이 아니라 '7일 전 같은 요일'이다. 날짜가 빠짐없이
--         채워져 있을 때만 맞으므로, 먼저 날짜 축을 만들어 두는 것이 안전하다.
--         ROWS BETWEEN 6 PRECEDING AND CURRENT ROW = 오늘 포함 최근 7일.
-- ============================================================================
WITH daily AS (
    SELECT
        order_date                                              AS d,
        COUNT(*)                                                AS orders,
        SUM(amount)                                             AS revenue
    FROM orders
    WHERE status = '완료'
    GROUP BY order_date
)
SELECT
    d,
    orders,
    ROUND(revenue, 0)                                                       AS revenue,
    LAG(revenue, 7) OVER (ORDER BY d)                                       AS revenue_same_weekday_last_week,
    ROUND(100.0 * (revenue - LAG(revenue, 7) OVER (ORDER BY d))
          / NULLIF(LAG(revenue, 7) OVER (ORDER BY d), 0), 1)                AS wow_pct,
    ROUND(AVG(revenue) OVER (ORDER BY d ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 0) AS ma7
FROM daily
ORDER BY d DESC
LIMIT 10;


-- ============================================================================
-- 5. 월별 매출 · MoM · YoY
-- ============================================================================
-- 포인트: 월 집계를 먼저 만들고(CTE), 그 위에서 LAG(1)=전월, LAG(12)=작년 동월을 쓴다.
--         한 쿼리에서 집계와 윈도우를 섞으면 순서 때문에 틀리기 쉽다.
-- ============================================================================
WITH monthly AS (
    SELECT
        substr(order_date, 1, 7)    AS ym,
        COUNT(*)                    AS orders,
        SUM(amount)                 AS revenue,
        COUNT(DISTINCT customer_id) AS buyers
    FROM orders
    WHERE status = '완료'
    GROUP BY substr(order_date, 1, 7)
)
SELECT
    ym,
    orders,
    ROUND(revenue, 0)                                           AS revenue,
    buyers,
    ROUND(revenue / NULLIF(buyers, 0), 0)                       AS revenue_per_buyer,
    ROUND(100.0 * (revenue - LAG(revenue, 1) OVER (ORDER BY ym))
          / NULLIF(LAG(revenue, 1) OVER (ORDER BY ym), 0), 1)   AS mom_pct,
    ROUND(100.0 * (revenue - LAG(revenue, 12) OVER (ORDER BY ym))
          / NULLIF(LAG(revenue, 12) OVER (ORDER BY ym), 0), 1)  AS yoy_pct
FROM monthly
ORDER BY ym DESC
LIMIT 12;


-- ============================================================================
-- 6. 코호트 리텐션 — 첫 구매 월 기준, 0~6개월 재구매율
-- ============================================================================
-- 포인트: period_index 는 '연×12 + 월' 차이로 계산한다. 날짜 함수 없이 정수만으로
--         계산되므로 방언 차이가 없고, 인덱스로도 쓰기 좋다.
--         리텐션 분모는 '그 코호트의 고객 수'(cohort_users)다.
-- ============================================================================
WITH first_order AS (
    SELECT
        customer_id,
        MIN(order_date) AS first_date
    FROM orders
    WHERE status = '완료'
    GROUP BY customer_id
),
base AS (
    SELECT
        o.customer_id,
        substr(f.first_date, 1, 7) AS cohort_month,
        substr(o.order_date, 1, 7) AS order_month,
        (CAST(substr(o.order_date, 1, 4) AS INTEGER) - CAST(substr(f.first_date, 1, 4) AS INTEGER)) * 12
        + (CAST(substr(o.order_date, 6, 2) AS INTEGER) - CAST(substr(f.first_date, 6, 2) AS INTEGER)) AS period_index
    FROM orders o
    JOIN first_order f ON f.customer_id = o.customer_id
    WHERE o.status = '완료'
),
cohort_size AS (
    SELECT cohort_month, COUNT(DISTINCT customer_id) AS cohort_users
    FROM base
    WHERE period_index = 0
    GROUP BY cohort_month
)
SELECT
    b.cohort_month,
    cs.cohort_users,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN b.period_index = 0 THEN b.customer_id END) / cs.cohort_users, 1) AS m0_pct,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN b.period_index = 1 THEN b.customer_id END) / cs.cohort_users, 1) AS m1_pct,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN b.period_index = 2 THEN b.customer_id END) / cs.cohort_users, 1) AS m2_pct,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN b.period_index = 3 THEN b.customer_id END) / cs.cohort_users, 1) AS m3_pct,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN b.period_index = 6 THEN b.customer_id END) / cs.cohort_users, 1) AS m6_pct
FROM base b
JOIN cohort_size cs ON cs.cohort_month = b.cohort_month
GROUP BY b.cohort_month, cs.cohort_users
ORDER BY b.cohort_month
LIMIT 12;


-- ============================================================================
-- 7. RFM 세그먼트 — NTILE(5) 로 5분위 점수
-- ============================================================================
-- 포인트: NTILE 은 행 수를 5등분하므로 '동점'을 무시한다(같은 구매횟수인데 등급이 갈릴 수 있음).
--         정확히 같은 기준을 쓰려면 RANK/PERCENT_RANK 기반으로 잘라야 한다.
--         Recency 는 '작을수록 좋으므로' ORDER BY recency_days DESC 로 뒤집어 점수를 준다.
-- ============================================================================
WITH snapshot AS (
    SELECT '2026-01-01' AS snap_date          -- 분석 기준일은 반드시 명시(파라미터로 받기)
),
rfm AS (
    SELECT
        o.customer_id,
        CAST(julianday((SELECT snap_date FROM snapshot)) - julianday(MAX(o.order_date)) AS INTEGER) AS recency_days,
        COUNT(DISTINCT o.order_id) AS frequency,
        SUM(o.amount)              AS monetary
    FROM orders o
    WHERE o.status = '완료'
    GROUP BY o.customer_id
),
scored AS (
    SELECT
        customer_id, recency_days, frequency, monetary,
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,   -- 최근일수록 5점
        NTILE(5) OVER (ORDER BY frequency)         AS f_score,
        NTILE(5) OVER (ORDER BY monetary)          AS m_score
    FROM rfm
)
SELECT
    CASE
        WHEN r_score >= 4 AND f_score >= 4                       THEN '1_VIP'
        WHEN r_score <= 2 AND f_score >= 4                       THEN '2_이탈위험'
        WHEN r_score >= 4 AND f_score <= 2                       THEN '3_신규'
        WHEN r_score >= 3 AND f_score >= 3                       THEN '4_성장'
        WHEN r_score <= 2 AND f_score <= 2                       THEN '6_휴면'
        ELSE '5_관찰'
    END                             AS segment,
    COUNT(*)                        AS customers,
    ROUND(AVG(recency_days), 1)     AS avg_recency_days,
    ROUND(AVG(frequency), 1)        AS avg_frequency,
    ROUND(AVG(monetary), 0)         AS avg_monetary,
    ROUND(SUM(monetary), 0)         AS total_revenue
FROM scored
GROUP BY segment
ORDER BY total_revenue DESC;


-- ============================================================================
-- 8. 중복 제거 — 같은 키가 여러 번 들어온 테이블에서 '최신 1건'만 남기기
-- ============================================================================
-- 포인트: ROW_NUMBER() 로 순번을 매기고 rn = 1 만 남긴다. GROUP BY 로 최댓값을
--         고르는 방법은 다른 컬럼(상태·채널 등)을 함께 가져올 수 없다.
--         실제 삭제는 SELECT 로 검증한 뒤 DELETE 로 옮긴다(항상 트랜잭션 안에서).
-- ============================================================================
WITH ranked AS (
    SELECT
        order_id,
        customer_id,
        order_date,
        amount,
        status,
        ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_date DESC) AS rn,
        COUNT(*)     OVER (PARTITION BY order_id)                          AS dup_count
    FROM orders
)
SELECT order_id, customer_id, order_date, amount, status, dup_count
FROM ranked
WHERE rn = 1 AND dup_count > 1
ORDER BY dup_count DESC, order_id
LIMIT 10;
-- 삭제 예시(검증 후 실행):
--   DELETE FROM orders WHERE rowid NOT IN (
--       SELECT MIN(rowid) FROM orders GROUP BY order_id
--   );


-- ============================================================================
-- 9. 세션 구간 나누기 (gaps and islands) — 30분 이상 비면 새 세션
-- ============================================================================
-- 포인트: LAG 로 직전 이벤트와의 간격을 구하고, '새 세션 시작' 플래그의 누적합을
--         세션 번호로 쓴다. 누적합(SUM ... OVER (ROWS UNBOUNDED PRECEDING))이
--         그룹을 자동으로 나눠 주는 것이 이 패턴의 핵심이다.
-- ============================================================================
WITH ordered AS (
    SELECT
        user_id,
        event_time,
        LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time) AS prev_time
    FROM events
),
flagged AS (
    SELECT
        user_id,
        event_time,
        CASE
            WHEN prev_time IS NULL THEN 1
            WHEN (julianday(event_time) - julianday(prev_time)) * 86400 > 1800 THEN 1
            ELSE 0
        END AS is_new_session
    FROM ordered
),
numbered AS (
    SELECT
        user_id,
        event_time,
        SUM(is_new_session) OVER (
            PARTITION BY user_id ORDER BY event_time
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS session_no
    FROM flagged
)
SELECT
    user_id,
    session_no,
    COUNT(*)                                                                AS events_in_session,
    MIN(event_time)                                                         AS started_at,
    MAX(event_time)                                                         AS ended_at,
    ROUND((julianday(MAX(event_time)) - julianday(MIN(event_time))) * 1440) AS duration_minutes
FROM numbered
GROUP BY user_id, session_no
ORDER BY events_in_session DESC
LIMIT 10;


-- ============================================================================
-- 10. 재구매 간격 — 고객별 구매 주기와 '주기가 길어진 고객' 찾기
-- ============================================================================
-- 포인트: LAG 는 고객별(PARTITION BY)로 걸어야 한다. 전체 기준으로 걸면
--         다른 고객의 주문과 비교하게 되어 의미가 없어진다.
-- ============================================================================
WITH ordered AS (
    SELECT
        customer_id,
        order_date,
        LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date) AS prev_order_date
    FROM orders
    WHERE status = '완료'
),
gaps AS (
    SELECT
        customer_id,
        order_date,
        prev_order_date,
        CAST(julianday(order_date) - julianday(prev_order_date) AS INTEGER) AS days_between
    FROM ordered
    WHERE prev_order_date IS NOT NULL
)
SELECT
    customer_id,
    COUNT(*)                    AS repurchase_count,
    ROUND(AVG(days_between), 1) AS avg_days_between,
    MIN(days_between)           AS fastest,
    MAX(days_between)           AS slowest,
    AVG(days_between) - MIN(days_between) AS cycle_widening
FROM gaps
GROUP BY customer_id
HAVING COUNT(*) >= 3
ORDER BY cycle_widening DESC
LIMIT 10;


-- ============================================================================
-- 11. 지표 정의를 검증하는 쿼리 (분석 전에 항상 돌려 볼 것)
-- ============================================================================
-- 포인트: '방문자'가 세션인지 사용자인지에 따라 숫자가 두 배 이상 달라진다.
--         같은 기간·같은 조건으로 여러 정의를 나란히 출력해 두면, 보고서마다
--         숫자가 달라지는 사고를 막을 수 있다.
-- ============================================================================
SELECT
    COUNT(*)                        AS event_rows,
    COUNT(DISTINCT session_id)      AS sessions,
    COUNT(DISTINCT user_id)         AS users,
    ROUND(1.0 * COUNT(*) / COUNT(DISTINCT session_id), 2) AS events_per_session
FROM events;

-- ============================================================================
-- 끝. 새 패턴을 추가할 때는 (1) 어떤 질문에 답하는지 (2) 왜 이 방식을 쓰는지
-- 주석으로 남겨 두면 6개월 뒤의 내가 가장 고마워한다.
-- ============================================================================
