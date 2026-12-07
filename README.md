# European Electricity Prices & Renewables

How do wind and solar affect day-ahead electricity prices in Europe, and what is that worth for a battery?

## Plan

I fixed the questions, zones, period and methods before looking at any data, to avoid picking results that fit a story. Changes made later are listed at the bottom with the reason.

**Zones:** Germany-Luxembourg, Spain, France, Italy North, Poland, Denmark West (DK1). They have very different energy mixes: wind and solar heavy, solar heavy, nuclear, gas, coal, and wind.

**Period:** 2019 to 2025.

**Questions**
1. How much does 1 extra GW of wind or solar change the day-ahead price in each zone? Linear regression with controls for demand, gas and CO2 prices, hour, weekday and month. Wind, solar and demand are the day-ahead forecasts, because that is what the market knows when the price is set.
2. How often do negative prices happen, and when? Descriptive stats plus logistic regression.
3. Can a simple model predict tomorrow's hourly prices better than "same hour last week"? Gradient boosting, trained on 2019-2023, tested on 2025.
4. How much could a 1 MW / 2 MWh battery earn by buying low and selling high? A simple rule compared with the best possible schedule (linear programming). This is an upper bound: perfect foresight, no fees.

**Robustness:** every zone separately, with and without 2022, one model per year, and actual generation instead of forecasts.

**Confounders I can't fully control:** cross-border flows, French nuclear outages in 2022, the Iberian gas price cap (June 2022 to 2023). Gas prices are monthly only.

## Data

- ENTSO-E Transparency Platform: day-ahead prices, load, generation, wind and solar forecasts
- Gas: IMF monthly EU gas price (FRED series PNGASEUUSDM), converted to EUR/MWh
- CO2: EEX EU ETS auction prices

Everything is stored in UTC and averaged to hourly values. Day-ahead prices switched to 15-minute steps on 1 October 2025.

## Project structure

```
pipeline/    download, clean, validate, build the database
sql/         duckdb views
notebooks/   analysis
reports/     data quality report
dashboard/   tableau
```

## Setup

Needs Python 3.12 or newer.

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then make a `.env` file in the project folder with one line: `ENTSOE_API_TOKEN=your_token`.

## Running the pipeline

```
python pipeline/download_fuel_prices.py
python pipeline/download_entsoe.py
python pipeline/clean_entsoe.py
python pipeline/validate.py
python pipeline/build_db.py
```

## Changes to the plan

None yet.

## License

MIT
