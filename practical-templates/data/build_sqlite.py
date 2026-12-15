"""CSV 샘플 데이터를 SQLite 에 넣고, SQL 템플릿을 실제로 실행해 검증하는 도구

실무에서는 회사 DW(PostgreSQL·BigQuery·MySQL)에서 돌리지만, **SQL 문법이 맞는지**
집에서 확인하려면 SQLite 만 한 게 없습니다. 파이썬 표준 라이브러리(sqlite3)에 들어 있어
설치할 것도 없습니다.

    python data/make_sample_data.py                       # 1) 샘플 CSV 생성
    python data/build_sqlite.py                           # 2) analytics.db 생성
    python data/build_sqlite.py --run 05_sql_analytics_patterns.sql   # 3) SQL 전부 실행

`--run` 은 세미콜론으로 쿼리를 나눠 **하나씩 실행하고 결과 앞부분을 출력**합니다.
하나라도 실패하면 어느 쿼리인지 알려 주고 0이 아닌 코드로 끝납니다.
"""

from __future__ import annotations

import argparse
import re
import sqlite3
import sys
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent
DB_PATH = DATA_DIR / "analytics.db"

TABLES = {
    "orders.csv": "orders",
    "events.csv": "events",
    "daily_kpi.csv": "daily_kpi",
    "ab_test.csv": "ab_test",
}


def build_db(db_path: Path = DB_PATH) -> Path:
    """CSV 를 읽어 SQLite 파일을 새로 만든다(기존 테이블은 교체)."""
    if db_path.exists():
        db_path.unlink()

    conn = sqlite3.connect(db_path)
    try:
        for csv_name, table in TABLES.items():
            csv_path = DATA_DIR / csv_name
            if not csv_path.exists():
                raise SystemExit(f"{csv_name} 이 없습니다. 먼저 `python data/make_sample_data.py` 를 실행하세요.")
            df = pd.read_csv(csv_path, encoding="utf-8-sig")
            df.to_sql(table, conn, if_exists="replace", index=False)
            print(f"{table:<10} {len(df):>7,}행 적재")
        conn.commit()
    finally:
        conn.close()

    print(f"\n생성: {db_path}")
    return db_path


def split_statements(sql_text: str) -> list[tuple[str, str]]:
    """세미콘 단위로 쿼리를 나누고, 앞에 붙은 주석에서 제목을 뽑아 둔다.

    돌려주는 값: [(제목, 쿼리문), ...]
    """
    statements: list[tuple[str, str]] = []
    buffer: list[str] = []
    pending_comments: list[str] = []
    title = ""

    def pick_title(comments: list[str]) -> str:
        for comment in comments:
            text = comment.lstrip("-").strip()
            if text and not set(text) <= {"=", "-", " "}:
                return text
        return ""

    for line in sql_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("--"):
            pending_comments.append(stripped)
            continue
        if not stripped:
            continue
        if not buffer:
            title = pick_title(pending_comments)
            pending_comments = []
        buffer.append(line)
        if ";" in stripped:
            statements.append((title, "\n".join(buffer)))
            buffer = []
            title = ""
            pending_comments = []

    if buffer and re.search(r"\w", "".join(buffer)):
        statements.append((title, "\n".join(buffer)))
    return statements


def run_sql_file(sql_path: Path, db_path: Path = DB_PATH, preview: int = 5) -> int:
    """SQL 파일의 모든 쿼리를 실행한다. 실패 개수를 돌려준다."""
    statements = split_statements(sql_path.read_text(encoding="utf-8"))
    conn = sqlite3.connect(db_path)
    failures = 0
    try:
        for idx, (title, statement) in enumerate(statements, start=1):
            label = title or f"쿼리 {idx}"
            try:
                df = pd.read_sql_query(statement, conn)
            except Exception as exc:                      # noqa: BLE001 - 검증 도구라 실패를 그대로 보여준다
                failures += 1
                print(f"\n❌ [{idx}] {label}\n   {type(exc).__name__}: {exc}")
                continue
            cols = ", ".join(map(str, df.columns[:8]))
            print(f"\n✅ [{idx}] {label}\n   {len(df):,}행 × {df.shape[1]}열  ({cols}{' …' if df.shape[1] > 8 else ''})")
            if not df.empty:
                print(df.head(preview).to_string(index=False, max_colwidth=28))
    finally:
        conn.close()

    print(f"\n총 {len(statements)}개 쿼리 / 실패 {failures}개")
    return failures


def main() -> None:
    parser = argparse.ArgumentParser(description="샘플 데이터 → SQLite 적재 및 SQL 실행 검증")
    parser.add_argument("--db", default=str(DB_PATH), help="SQLite 파일 경로")
    parser.add_argument("--run", default=None, help="실행할 .sql 파일")
    parser.add_argument("--no-build", action="store_true", help="DB 를 다시 만들지 않고 기존 파일 사용")
    args = parser.parse_args()

    db_path = Path(args.db)
    if not args.no_build:
        db_path = build_db(db_path)

    if args.run:
        failures = run_sql_file(Path(args.run), db_path)
        sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
