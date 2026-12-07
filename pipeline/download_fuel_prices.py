# downloads the gas price (IMF via FRED, monthly) and CO2 price (EEX auctions, daily)
# saves raw files in data/raw/ and clean tables in data/clean/
import io
import zipfile

import pandas as pd
import requests

from config import RAW, CLEAN, FIRST_YEAR, LAST_YEAR

FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=PNGASEUUSDM,EXUSEU"
EEX_URL = (
    "https://www.eex.com/fileadmin/EEX/Downloads/Markets/Environmentals/"
    "EUA_Emission_Spot_Primary_Market_Auction_Report/Archive_Reports/"
    "emission-spot-primary-market-auction-report-2012-2025-data.zip"
)
MWH_PER_MMBTU = 0.293071


def download(url, path):
    if path.exists():
        print(f"skip {path.name}, already downloaded")
        return path.read_bytes()
    path.parent.mkdir(parents=True, exist_ok=True)
    # FRED hangs on some custom user agents, the default one works
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    path.write_bytes(r.content)
    print(f"downloaded {path.name} ({len(r.content) / 1e6:.1f} MB)")
    return r.content


def clean_gas(raw_bytes):
    df = pd.read_csv(io.BytesIO(raw_bytes))
    df.columns = ["month", "gas_usd_mmbtu", "usd_per_eur"]
    df["month"] = pd.to_datetime(df["month"])
    df = df[(df.month.dt.year >= FIRST_YEAR - 1) & (df.month.dt.year <= LAST_YEAR)]
    df = df.dropna()
    # USD per MMBtu -> USD per MWh -> EUR per MWh
    df["gas_eur_mwh"] = df.gas_usd_mmbtu / MWH_PER_MMBTU / df.usd_per_eur
    return df


def find_header_row(sheet):
    # EEX files have a few title rows before the real header
    for i, row in sheet.iterrows():
        if row.astype(str).str.strip().str.lower().eq("date").any():
            return i
    raise ValueError("no header row with 'Date' found")


def read_eex_sheet(content):
    # calamine reads both the old .xls (2012-2019) and the newer .xlsx files
    sheet = pd.read_excel(io.BytesIO(content), header=None, engine="calamine")
    h = find_header_row(sheet)
    df = sheet.iloc[h + 1:].copy()
    df.columns = sheet.iloc[h].fillna("").astype(str).str.strip()
    price_col = [c for c in df.columns if "auction price" in c.lower()][0]
    out = pd.DataFrame({"date": pd.to_datetime(df["Date"], errors="coerce", dayfirst=True),
                        "co2_eur_t": pd.to_numeric(df[price_col], errors="coerce")})
    # keep EUA (contract T3PA), drop aviation allowances (EUAA, contract code EAA3)
    contract = df["Contract"].astype(str).str.strip().str.upper()
    out = out[~contract.str.startswith("EAA")]
    return out.dropna()


def clean_co2(raw_bytes):
    frames = []
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as z:
        for name in sorted(z.namelist()):
            if not name.lower().endswith((".xlsx", ".xls")):
                continue
            # look at the file name only, the folder name contains "2012-2025"
            if not any(f"-{y}-" in name.split("/")[-1] for y in range(FIRST_YEAR - 1, LAST_YEAR + 1)):
                continue
            df = read_eex_sheet(z.read(name))
            print(f"  {name}: {len(df)} auctions")
            frames.append(df)
    df = pd.concat(frames)
    df = df[(df.date.dt.year >= FIRST_YEAR - 1) & (df.date.dt.year <= LAST_YEAR)]
    # several auctions can happen on one day (EU, Germany, Poland): take the mean
    return df.groupby("date", as_index=False).co2_eur_t.mean().sort_values("date")


def main():
    CLEAN.mkdir(parents=True, exist_ok=True)

    gas = clean_gas(download(FRED_URL, RAW / "fuel" / "fred_gas_eurusd.csv"))
    gas.to_parquet(CLEAN / "gas_monthly.parquet", index=False)
    print(f"gas: {len(gas)} months, {gas.month.min():%Y-%m} to {gas.month.max():%Y-%m}")

    co2 = clean_co2(download(EEX_URL, RAW / "fuel" / "eex_auctions_2012_2025.zip"))
    co2.to_parquet(CLEAN / "co2_daily.parquet", index=False)
    print(f"co2: {len(co2)} auction days, {co2.date.min():%Y-%m-%d} to {co2.date.max():%Y-%m-%d}")


if __name__ == "__main__":
    main()
