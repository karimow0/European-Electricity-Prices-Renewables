# builds data/electricity.duckdb from the clean Parquet files and the SQL in sql/
import duckdb

from config import CLEAN, DB_PATH, ROOT


def main():
    con = duckdb.connect(str(DB_PATH))
    for sql_file in sorted((ROOT / "sql").glob("0*.sql")):
        print(f"running {sql_file.name}")
        con.execute(sql_file.read_text().replace("{clean}", CLEAN.as_posix()))
    for table in ["hourly", "generation_hourly", "gas_monthly", "co2_daily", "model_hourly"]:
        n = con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        print(f"{table}: {n:,} rows")
    con.close()


if __name__ == "__main__":
    main()
