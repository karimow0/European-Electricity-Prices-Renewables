# raw entsoe files -> hourly tables in utc
import pandas as pd

from config import RAW, CLEAN, DATASETS

RENAME = {
    "prices": "price",
    "Actual Load": "load_actual",
    "Forecasted Load": "load_forecast",
}

EXPECTED_COLUMNS = ["price", "load_actual", "load_forecast", "solar_forecast",
                    "wind_onshore_forecast", "wind_offshore_forecast"]


def read_raw(dataset):
    files = sorted((RAW / "entsoe" / dataset).glob("*.parquet"))
    if not files:
        return pd.DataFrame(columns=["zone", "timestamp_utc", "variable", "value", "unit"])
    df = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)
    df["dataset"] = dataset
    return df


def resolution_log(raw):
    # step in minutes per day, needed to see when 15min data starts
    raw = raw.drop_duplicates(["zone", "dataset", "variable", "timestamp_utc"])
    raw = raw.sort_values(["zone", "dataset", "variable", "timestamp_utc"])
    raw["step_min"] = raw.groupby(["zone", "dataset", "variable"]).timestamp_utc.diff().dt.total_seconds() / 60
    raw["date"] = raw.timestamp_utc.dt.date
    return (raw.groupby(["zone", "dataset", "variable", "date"])
            .agg(points=("value", "size"), step_min=("step_min", "median"))
            .reset_index())


def duplicates_log(raw):
    key = ["zone", "dataset", "variable", "timestamp_utc"]
    dup = raw[raw.duplicated(key, keep=False)]
    return dup.groupby(["zone", "dataset", "variable"]).size().rename("duplicated_rows").reset_index()


def to_hourly(raw):
    # 15min -> hourly mean
    raw = raw.drop_duplicates(["zone", "dataset", "variable", "timestamp_utc"]).copy()
    raw["hour_utc"] = raw.timestamp_utc.dt.floor("h")
    return (raw.groupby(["zone", "dataset", "variable", "hour_utc"])
            .agg(value=("value", "mean"), n_values=("value", "size"))
            .reset_index())


def main():
    raw = pd.concat([read_raw(d) for d in DATASETS], ignore_index=True)
    if raw.empty:
        raise SystemExit("No raw ENTSO-E files found. Run download_entsoe.py first.")
    raw["timestamp_utc"] = pd.to_datetime(raw.timestamp_utc, utc=True)
    print(f"raw rows: {len(raw):,}")

    resolution_log(raw).to_parquet(CLEAN / "log_resolution.parquet", index=False)
    duplicates_log(raw).to_parquet(CLEAN / "log_duplicates.parquet", index=False)
    # prices should be eur everywhere, checking it here
    units = raw.groupby(["zone", "dataset"]).unit.unique().apply(lambda u: ", ".join(map(str, u)))
    units.reset_index().to_parquet(CLEAN / "log_units.parquet", index=False)

    hourly = to_hourly(raw)

    # generation stays long, too many fuel types
    gen = hourly[hourly.dataset == "generation"].drop(columns="dataset")
    gen = gen.rename(columns={"variable": "fuel_type", "value": "generation_mw"})
    gen.to_parquet(CLEAN / "generation_hourly.parquet", index=False)

    # rest goes wide, 1 row per zone+hour
    rest = hourly[hourly.dataset != "generation"].copy()
    is_fc = rest.dataset == "wind_solar_forecast"
    rest.loc[is_fc, "variable"] = rest.loc[is_fc, "variable"] + " forecast"
    rest["variable"] = (rest.variable.replace(RENAME)
                        .str.lower().str.replace(" ", "_"))
    wide = rest.pivot_table(index=["zone", "hour_utc"], columns="variable",
                            values="value", aggfunc="first").reset_index()
    wide.columns.name = None
    # some zones have no offshore wind so col can be missing
    for col in EXPECTED_COLUMNS:
        if col not in wide:
            wide[col] = float("nan")
    wide.to_parquet(CLEAN / "hourly.parquet", index=False)
    print(f"hourly table: {len(wide):,} rows, columns: {list(wide.columns)}")
    print(f"generation table: {len(gen):,} rows")


if __name__ == "__main__":
    main()
