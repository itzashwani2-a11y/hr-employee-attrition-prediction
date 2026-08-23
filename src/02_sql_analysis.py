"""02_sql_analysis.py - load to SQLite, run sql/analysis.sql, export CSVs."""
import sqlite3, re
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "processed" / "hr.db"
SQL_FILE = ROOT / "sql" / "analysis.sql"
OUT = ROOT / "outputs" / "tables"
OUT.mkdir(parents=True, exist_ok=True)
DB.parent.mkdir(parents=True, exist_ok=True)

QUERY_NAMES = {1: "q1_headline", 2: "q2_department", 3: "q3_satisfaction",
               4: "q4_stalled_promotion", 5: "q5_overtime"}


def main():
    df = pd.read_csv(ROOT / "data" / "raw" / "employees.csv")
    df["attrited"] = df["attrited"].astype(int)
    con = sqlite3.connect(DB)
    df.to_sql("employees", con, if_exists="replace", index=False)
    con.execute('CREATE INDEX IF NOT EXISTS idx_dept ON employees("department")')
    con.commit()

    stmts = [s.strip() for s in re.sub(r"--[^\n]*", "", SQL_FILE.read_text()).split(";") if s.strip()]
    for i, stmt in enumerate(stmts, start=1):
        name = QUERY_NAMES.get(i, f"q{i}")
        res = pd.read_sql_query(stmt, con)
        res.to_csv(OUT / f"{name}.csv", index=False)
        print(f"\n{name} ({len(res)} rows)\n{res.to_string(index=False)}")
    con.close()


if __name__ == "__main__":
    main()
