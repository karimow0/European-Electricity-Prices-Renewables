# Scope and analysis plan

Written on 7 December 2026, **before downloading or looking at any data**.
The questions, zones, period and methods below are fixed. If something has to change later
(for example, a data problem), the change and the reason go in the changelog at the bottom.
Results are not a valid reason to change the plan.

## Main question

How do wind and solar generation affect day-ahead electricity prices in Europe, and what is
that worth for a flexible asset like a battery?

## Bidding zones

Six zones, picked to cover very different energy mixes.

| Zone | ENTSO-E code | Why it is included |
|---|---|---|
| Germany-Luxembourg (DE-LU) | 10Y1001A1001A82H | Largest market in Europe, large amounts of both wind and solar |
| Spain (ES) | 10YES-REE------0 | Solar-heavy, weakly connected to the rest of Europe |
| France (FR) | 10YFR-RTE------C | Nuclear-dominated, large exporter |
| Italy North (IT-NORD) | 10Y1001A1001A73I | Gas usually sets the price, plus hydro and growing solar |
| Poland (PL) | 10YPL-AREA-----S | Coal-heavy, lower wind and solar share (a contrast case) |
| Denmark West (DK1) | 10YDK-1--------W | Very high wind share, strongly connected to Germany and the Nordics |

Notes on the choices:
- DE-LU exists as one zone only since 1 October 2018, so it is stable for our whole period.
- Italy has several zones. North is the largest by demand. We use the IT-NORD zonal price,
  not the national PUN.
- Denmark has two zones. DK1 has more wind and is linked to Germany, so it is the better contrast.
- Other zones (for example the Netherlands or Sweden) are left for v2 to keep the scope at six.

## Period

1 January 2019 to 31 December 2025 (local time). 2025 is the latest full year.
This covers before, during and after the 2021-2023 energy crisis.

## Data sources

| Data | Source | Resolution | Notes |
|---|---|---|---|
| Day-ahead prices | ENTSO-E Transparency Platform API | hourly, 15 min from 1 Oct 2025 | EUR/MWh |
| Actual load | ENTSO-E | 15 min to hourly, varies by zone | MW |
| Load forecast (day-ahead) | ENTSO-E | same | MW |
| Actual generation by type | ENTSO-E | same | MW |
| Wind and solar forecast (day-ahead) | ENTSO-E | same | MW |
| Gas price | IMF Primary Commodity Prices, "Natural gas, EU" (FRED series PNGASEUUSDM) | monthly | USD/MMBtu, converted to EUR/MWh with the monthly EUR/USD rate (FRED EXUSEU). 1 MMBtu = 0.293071 MWh |
| CO2 price | EEX EU ETS primary auction results (EUA clearing price) | per auction day (most working days) | EUR/tCO2, official and free |
| Price cross-check | Ember European wholesale electricity price data (CC-BY-4.0) | hourly | only used to check our ENTSO-E prices |

Why these gas and CO2 sources: daily TTF gas prices are not freely available from an official source.
The IMF monthly series is free, official and widely used. The EEX auction prices are the official
EU ETS primary market prices, close to daily. Monthly gas is a limitation (see below).

Access: ENTSO-E needs a free API token (stored only in `.env`). We use the `entsoe-py` library,
which wraps the API and handles paging and time zones. Gas and CO2 files are public downloads.

Weather data is not used. Wind and solar forecasts already carry the weather signal, and
temperature mostly works through load, which we include.

## Data rules (decided now)

- All timestamps are stored in UTC. Local time is only used for calendar features (hour of day,
  weekday, month).
- Resolution: everything is aggregated to **hourly averages**. From 1 October 2025 day-ahead prices
  are in 15-minute steps; we take the mean of the four quarters. Some load and generation series
  are 15-minute for the whole period; same rule.
- A "negative price" means price strictly below 0 EUR/MWh.
- Missing hours are not filled for the regressions (rows are dropped and counted). For the
  battery and forecasting tasks, single missing hours are filled by linear interpolation; longer
  gaps remove that day. Every fill is counted and reported.

## Data quality checks

Run by the pipeline, results saved to a report:
1. Expected number of hours per day: 24, but 23 on the spring DST day and 25 on the autumn DST day (local time).
2. Duplicated timestamps.
3. Missing hours per zone and series, and the longest gap.
4. Resolution changes (hourly vs 15 minutes) per series and date.
5. Plausible ranges: prices within the SDAC harmonised limits (-500 EUR/MWh and the maximum in force at the time), no negative load
   or generation, solar near zero at night.
6. Currency field is EUR for every zone.
7. Zone configuration changes during the period (for example Italy's zone reform in 2021).
8. Our prices against Ember's cleaned prices: share of hours that differ by more than 0.01 EUR/MWh.

## Questions and methods

### Q1. Price effect of wind and solar

How much does 1 extra GW of wind or solar change the day-ahead price, per zone?

Method: multiple linear regression (OLS), one model per zone, hourly data.

```
price = b0 + b_wind * wind_GW + b_solar * solar_GW + b_load * load_GW
        + b_gas * gas_price + b_co2 * co2_price
        + hour-of-day dummies + day-of-week dummies + month-of-year dummies + error
```

- Main model uses the **day-ahead forecasts** of wind, solar and load, because the day-ahead price
  is set the day before from forecasts. Actual generation can be cut back (curtailed) when prices
  are negative, which would bias the result.
- Wind = onshore + offshore. Solar = all solar.
- Uncertainty: 95% confidence intervals with Newey-West (HAC) standard errors, 168 lags (one week),
  because errors in hourly price data are strongly correlated over time.
- The main result is `b_wind` and `b_solar` in EUR/MWh per GW.
- Caveat fixed now: 1 GW means more in a small system (DK1) than in a large one (DE-LU).
  We also report the effect per 1 percentage point of wind or solar share of load.

### Q2. Negative prices

How often do negative prices happen, when, and under what conditions?

Method:
- Descriptive: count and share of negative hours per zone and year; by hour of day, month and
  weekday vs weekend; length of negative-price runs; average price when negative.
- Logistic regression per zone: P(price < 0) explained by wind_GW, solar_GW, load_GW (forecasts),
  weekend flag, hour-of-day and month dummies. Results as odds ratios with 95% CIs, standard errors
  clustered by day.
- Rule fixed now: if a zone has fewer than 50 negative hours in the period, we only report the
  descriptive part for that zone (too few events to fit a model).

### Q3. Forecasting tomorrow's prices

Can a simple model predict tomorrow's hourly prices better than a naive baseline?

Method:
- Setup: at noon on day D-1, predict the 24 hourly prices of day D. Only information available
  at that time is used.
- Features: price at the same hour on D-1 and D-7, day-ahead forecasts of load, wind and solar
  for day D, latest known gas and CO2 price, hour of day, day of week, month.
- Model: scikit-learn `HistGradientBoostingRegressor` (one tree-based model), one per zone.
- Time-based split: train 2019-2023, validation 2024 (light tuning only), test 2025 (used once, at the end).
- Baselines: same hour last week (main baseline), and same hour yesterday.
- Error: mean absolute error (MAE) in EUR/MWh, plus RMSE.
- Uncertainty: 95% CI for the MAE difference (model minus baseline) with a block bootstrap by day.

### Q4. Battery value

How much could a 1 MW / 2 MWh battery earn from buying low and selling high on the day-ahead market?

Assumptions (fixed now):
- Round-trip efficiency 85%, applied when charging.
- Battery is empty at the start and end of each day; each day is solved on its own.
- The battery is a price taker (it does not move the price). No fees, no grid charges,
  no degradation cost. Hourly prices.

Strategies:
1. **Simple rule**: charge in the 2 cheapest hours of the day, then discharge in the
   2 most expensive hours after the last charging hour. Trade only if it makes money after losses.
2. **Best possible schedule**: linear programming (PuLP), with perfect knowledge of the day's
   prices. Main version limited to one full cycle per day (same as the rule); sensitivity version
   without the cycle limit.

Result: revenue in EUR per MW per year, per zone and year, and the rule's revenue as a share of
the optimum. This is an **upper bound** on real earnings (perfect foresight, no fees, no
degradation, day-ahead market only).

## Confounders

Things that move prices and also move with wind and solar:

| Confounder | How we handle it |
|---|---|
| Gas price | control (monthly) |
| CO2 price | control |
| Demand | load forecast as control |
| Time patterns (solar is a daytime and summer thing, and so is demand) | hour, weekday, month dummies |
| 2021-2023 energy crisis | robustness check without 2022, and per-year models |
| Spain/Portugal gas price cap (15 June 2022 to 31 December 2023) | dummy variable in the Spain robustness model |
| French nuclear availability (low in 2022) | not controlled in v1, covered by the "without 2022" check, listed as a limitation |
| Cross-border flows and neighbours' wind and solar | not controlled in v1, listed as a limitation |
| Weather | works through wind, solar and load, which are included |

## Robustness checks

Applied to Q1 and Q2 (and reported for Q3 and Q4 by year):
1. Each zone on its own (no pooled model is the main result).
2. With and without 2022.
3. One model per year, to see if the effect changes over time.
4. Actual generation instead of forecasts (Q1).
5. Spain with the gas cap dummy (Q1).

All results are reported, including ones that are small, not clear, or don't fit a story.

## Known limitations (to expand in the README)

- Gas price is monthly, so it cannot explain changes within a month.
- Regression shows association under the listed controls, not proof of cause.
- Cross-border flows are not modelled.
- Battery numbers are an upper bound and only cover the day-ahead market.
- Hourly averaging after October 2025 hides some 15-minute price swings, so battery value for
  late 2025 is understated.

## Out of scope for v1

Automated updates, intraday and balancing markets, household bills, deep learning, policy
recommendations, more than six zones.

## Changelog

Changes to this plan after data download, with the reason.

- (none yet)
