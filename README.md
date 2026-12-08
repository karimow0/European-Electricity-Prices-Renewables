# European Electricity Prices & Renewables

How do wind and solar affect day-ahead electricity prices in Europe, and what is that worth for a battery?

**Dashboard:** [European Electricity Prices & Renewables on Tableau Public](https://public.tableau.com/app/profile/oiatullokh.karimov/viz/EuropeanElectricityPricesRenewables/Dashboard1)

## Findings

**1. Price effect.** In five of six zones, more forecast wind or solar goes with a lower day-ahead price, with tight 95% confidence intervals. Per extra GW, holding demand, gas, CO2 and time fixed:

| Zone | Wind (EUR/MWh per GW) | Solar (EUR/MWh per GW) |
|---|---|---|
| Germany-Luxembourg | -2.7 (-3.0 to -2.5) | -3.4 (-3.7 to -3.2) |
| Spain | -4.9 (-5.5 to -4.3) | -5.6 (-6.0 to -5.1) |
| France | -4.3 (-4.9 to -3.7) | -7.4 (-8.0 to -6.7) |
| Poland | -8.6 (-9.4 to -7.8) | -8.3 (-8.9 to -7.6) |
| Italy North | not measurable (almost no wind) | -7.4 (-8.6 to -6.2) |
| Denmark West | -25.9 (-28.8 to -23.1) | -45.4 (-50.5 to -40.2) |

Denmark West is a small system closely tied to Germany, so its numbers also pick up German wind and solar. The effect is not constant over time: it was two to three times larger in 2022 than in 2019-2020, when gas was expensive. Without 2022, and with actual generation instead of forecasts, the results keep the same sign and similar size.

**2. Negative prices** went from rare to common: in 2025 about 6-7% of hours in Germany, Spain and France, 5% in Denmark West and 3.5% in Poland. Italy North had none in seven years. They happen mostly at midday in spring, about four times more often on weekends, in runs of 4-7 hours, and almost only when forecast wind and solar cover more than 60-80% of demand. Each extra GW of forecast solar multiplies the odds of a negative hour by 1.4 (Germany) to 2.5 (Poland).

**3. Forecasting.** A gradient boosting model beats both simple baselines in every zone in 2025. Average error per hour in Germany: 15.5 EUR/MWh, compared with 32.8 for "same hour last week" and 26.0 for "same hour yesterday". Against "yesterday", the gain is small in Spain, France and Italy North (2-4 EUR/MWh).

**4. Battery value** (upper bound, day-ahead only, one cycle per day), 2025: Poland 76k, Germany 67k, Denmark West 61k, Spain 54k, France 49k, Italy North 30k EUR per MW per year. The simple "charge in the 2 cheapest hours, sell in the 2 most expensive" rule gets 78-99% of the best schedule. Revenue follows the daily price spread: low in 2019-2020, a peak in 2022, and rising again in 2024-2025 in most zones.

## Limitations

- These are associations under the listed controls, not proof of cause.
- Cross-border flows and neighbouring zones' wind and solar are not modelled. This matters most for Denmark West.
- Gas prices are monthly, so gas moves within a month aren't captured.
- French nuclear availability (very low in 2022) isn't controlled for. Dropping 2022 is only a partial check.
- Since 1 October 2025 day-ahead prices are in 15-minute steps. They are averaged to hourly here, which hides some negative quarter-hours and some battery spread.
- Battery revenue assumes perfect foresight, no fees, no degradation and day-ahead trading only. Real batteries earn a large part of their money elsewhere (intraday, balancing).
- Forecast results are for one test year only.

## Plan

I fixed the questions, zones, period and methods before looking at any data, to avoid picking results that fit a story. Changes made later are listed at the bottom with the reason.

**Zones:** Germany-Luxembourg, Spain, France, Italy North, Poland, Denmark West (DK1). They have very different energy mixes: wind and solar heavy, solar heavy, nuclear, gas, coal, and wind.

**Period:** 2019 to 2025.

**Questions**
1. How much does 1 extra GW of wind or solar change the day-ahead price in each zone? Linear regression with controls for demand, gas and CO2 prices, hour, weekday and month. Wind, solar and demand are the day-ahead forecasts, because that is what the market knows when the price is set.
2. How often do negative prices happen, and when? Descriptive stats plus logistic regression.
3. Can a simple model predict tomorrow's hourly prices better than "same hour last week"? Gradient boosting, trained on 2019-2023, tuned on 2024, tested on 2025.
4. How much could a 1 MW / 2 MWh battery earn by buying low and selling high? A simple rule compared with the best possible schedule (linear programming with scipy). This is an upper bound: perfect foresight, no fees.

**Robustness:** every zone separately, with and without 2022, one model per year, and actual generation instead of forecasts.

**Confounders I can't fully control:** cross-border flows, French nuclear outages in 2022, the Iberian gas price cap (June 2022 to 2023). Gas prices are monthly only.

## Data

- ENTSO-E Transparency Platform: day-ahead prices, load, generation, wind and solar forecasts
- Gas: IMF monthly EU gas price (FRED series PNGASEUUSDM), converted to EUR/MWh
- CO2: EEX EU ETS auction prices

Everything is stored in UTC and averaged to hourly values. Day-ahead prices switched to 15-minute steps on 1 October 2025.

## Project structure

```
pipeline/    download, clean, validate, build the database, tableau export
sql/         duckdb views
notebooks/   analysis, one notebook per question
data/        clean/ (in git), raw/ and the duckdb file (rebuilt, not in git),
             results/ (result tables and tableau files), data_quality.md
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

Then run the notebooks in `notebooks/` (q1 to q4) and `python pipeline/export_tableau.py` for the dashboard files. Results end up in `data/results/`.

## Changes to the plan

- Q1: missing solar forecasts are set to 0 when actual solar output was 0 (night hours some zones leave empty). Poland has no solar forecast before April 2020, so it starts there.
- Q2: in the logistic regression, hour and month levels with fewer than 5 negative hours in a zone are dropped, otherwise the model doesn't converge (e.g. Spain at night never has negative prices).
- Q2: added a 2023-2025-only check after seeing that Spain and Poland had no negative prices before 2023/24. Not in the original plan.

## License

MIT
