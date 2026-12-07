# builds the duckdb file from clean parquet + sql folder
import duckdb
from config import CLEAN, DB_PATH, ROOT

def main():
    con=duckdb.connect(str(DB_PATH))
    for name in ["load_tables.sql","model_hourly.sql"]:  # order matters, view needs the tables
        print("running",name)
        con.execute((ROOT/"sql"/name).read_text().replace("{clean}",CLEAN.as_posix()))
    for table in ["hourly", "generation_hourly", "gas_monthly", "co2_daily", "model_hourly"]:
        n=con.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        print(f"{table}: {n:,} rows")
    con.close()

if __name__ == "__main__":
    main()
