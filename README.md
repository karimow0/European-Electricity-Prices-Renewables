# European Electricity Prices & Renewables

How do wind and solar affect day-ahead electricity prices in six European bidding zones
(2019-2025), and what is that worth for a battery?

The questions, zones, period and methods were fixed before looking at the data.
See [docs/scope.md](docs/scope.md).

Work in progress.

## Project structure

```
docs/        scope and analysis plan
pipeline/    Python scripts: download, clean, validate, store
sql/         SQL transformations (DuckDB)
notebooks/   analysis for the four questions
reports/     data quality report (made by the pipeline)
dashboard/   Tableau workbook and exports
data/        raw and clean data, DuckDB file (not in git, rebuilt by the pipeline)
```

## Setup

Needs Python 3.12 or newer.

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then paste your ENTSO-E API token into .env
```

## Running the pipeline

Run from the project folder, in this order:

```
python pipeline/download_fuel_prices.py   # gas and CO2 prices (no token needed)
python pipeline/download_entsoe.py        # ENTSO-E data, needs the token in .env (slow, run once)
python pipeline/clean_entsoe.py           # hourly tables in UTC
python pipeline/validate.py               # data quality report -> reports/data_quality.md
python pipeline/build_db.py               # DuckDB database -> data/electricity.duckdb
```

Downloads are skipped if the file already exists, so a stopped run can be restarted.

## Data sources

- ENTSO-E Transparency Platform: day-ahead prices, load, generation, wind and solar forecasts
- IMF Primary Commodity Prices (via FRED): monthly EU gas price
- EEX: EU ETS primary auction results (CO2 price)
- Ember: cleaned wholesale prices, used only as a cross-check

## License

MIT, see [LICENSE](LICENSE).
