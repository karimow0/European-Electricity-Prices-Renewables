# European Electricity Prices & Renewables

Everyone says wind and solar make electricity cheaper. I wanted to check how much cheaper exactly, in which countries, and if it's always true. I also looked at negative prices (yes, sometimes you get paid to use power), tried to forecast tomorrows prices, and calculated how much money a battery could make from all of this.

I used 7 years of hourly data (2019-2025) from 6 European bidding zones: Germany-Luxembourg, Spain, France, Italy North, Poland and Denmark West. I picked them because they are very different: lots of wind and solar, mostly solar, mostly nuclear, gas, coal, and mostly wind.

**Live dashboard:** [European Electricity Prices & Renewables on Tableau Public](https://public.tableau.com/app/profile/oiatullokh.karimov/viz/EuropeanElectricityPricesRenewables/Dashboard1)

![Monthly prices](images/prices.png)

You can see the 2022 energy crisis very clearly. At the peak prices were about ten times higher than in 2019 because gas got super expensive, then came back down but not to the 2019 level.

## What I did, short version

1. Wrote down my questions and methods **before** looking at any data, so I can't pick the results that fit a nice story. Everything I changed later is listed at the bottom.
2. Downloaded hourly prices, demand, generation and wind/solar forecasts from the ENTSO-E API, plus gas prices (IMF, through FRED) and CO2 prices (EEX auctions).
3. Cleaned it and checked it (time zones, missing hours, duplicates, units), and put everything into one DuckDB database.
4. Answered 4 questions in 4 notebooks, always with confidence intervals and some robustness checks, not just one number.
5. Built the dashboard in Tableau.

## The data and the cleaning part

This took longer than the analysis honestly. Some things I ran into:

- ENTSO-E gives data in different resolutions (15 min, 30 min, 60 min) depending on zone and year. I stored everything in UTC and averaged it to hourly. Since 1 October 2025 the day-ahead prices are in 15 min steps, so those are averaged too.
- Polish prices were in PLN until November 2019, so I converted them to EUR with the ECB rate. Without this Poland looked like it had crazy prices in 2019.
- Denmark West has no offshore wind forecast column in some years, and the download crashed on it at first.
- Some API requests just hang for almost an hour, so I added timeouts and retries.
- Solar forecasts are empty at night in some zones. When actual solar was 0 I filled the forecast with 0 too.
- Gas is only available monthly. CO2 is from the auctions, so only on auction days (I use the last known price).

The checks are written to [data/data_quality.md](data/data_quality.md). The clean data is in `data/clean/` as parquet files, so the notebooks run without an API token.

## 1. How much does wind and solar lower the price?

**How:** for every zone a linear regression of the hourly price on forecast wind, forecast solar, forecast demand, gas price, CO2 price, plus hour, weekday and month. I used the day-ahead *forecasts* and not actual generation, because the forecast is what the market knows when the price is set. Hourly data is very autocorrelated, so the standard errors are Newey-West (HAC, 168 lags = one week), otherwise the confidence intervals would be way too small.

![Price effect](images/price_effect.png)

Dot is the estimate, bar is the 95% confidence interval. In five of six zones more wind or solar clearly goes with a lower price:

| Zone | Wind (EUR/MWh per GW) | Solar (EUR/MWh per GW) |
|---|---|---|
| Germany-Luxembourg | -2.7 (-3.0 to -2.5) | -3.4 (-3.7 to -3.2) |
| Spain | -4.9 (-5.5 to -4.3) | -5.6 (-6.0 to -5.1) |
| France | -4.3 (-4.9 to -3.7) | -7.4 (-8.0 to -6.7) |
| Poland | -8.6 (-9.4 to -7.8) | -8.3 (-8.9 to -7.6) |
| Italy North | not measurable (almost no wind) | -7.4 (-8.6 to -6.2) |
| Denmark West | -25.9 (-28.8 to -23.1) | -45.4 (-50.5 to -40.2) |

Germany has the smallest effect per GW but it also has the biggest system, so 1 GW is a small part of it. Denmark West looks huge, but its a small zone strongly connected to Germany, so the model also picks up German wind and solar. I wouldn't take that number literally.

Then I ran the same model for every year separately, to see if the effect is stable:

![Effect by year](images/effect_by_year.png)

It's not stable. In 2022 the effect of wind was 2-3 times bigger than in 2019-2020. That makes sense: when gas is expensive, every GW of wind pushes an expensive gas plant out of the market, so the price drops more. I also checked without 2022 and with actual generation instead of forecasts, and the sign and size stay similar.

## 2. Negative prices: how often and when?

**How:** first just counting, then a logistic regression (is this hour negative, yes or no) with errors clustered by day.

![Negative share per year](images/negative_share.png)

Negative prices went from rare to normal. In 2025 about 6-7% of all hours were negative in Germany, Spain and France, 5% in Denmark West and 3.5% in Poland. Spain had basically zero before 2023. Italy North never had one in seven years.

![When negative prices happen](images/negative_heatmap.png)

This is Germany for 2023-2025 (on the dashboard you can pick the zone). They happen at midday in spring and summer, when solar is high and demand is low. Also about 4 times more often on weekends, they come in runs of 4-7 hours, and almost only when forecast wind + solar covers more than 60-80% of the demand. In the logit model each extra GW of forecast solar multiplies the odds of a negative hour by 1.4 (Germany) up to 2.5 (Poland).

## 3. Can a simple model forecast tomorrows prices?

**How:** a gradient boosting model (scikit-learn HistGradientBoosting) with only things you know the day before: price at the same hour yesterday and last week, forecast demand, wind and solar, last months gas price, yesterdays CO2 price, hour, weekday and month. Trained on 2019-2023, tuned on 2024, then retrained and tested on 2025 which the model never saw. I compared it with two dumb baselines, "same hour yesterday" and "same hour last week". The confidence intervals for the difference come from a bootstrap over whole days.

![Forecast error](images/forecast.png)

The model beats both baselines in every zone. In Germany the average error is 15.5 EUR/MWh vs 26.0 for "yesterday" and 32.8 for "last week". But in Spain, France and Italy North the gain over "yesterday" is small, only 2-4 EUR/MWh, so "yesterday" is already a pretty strong guess there.

## 4. What could a battery earn?

**How:** a 1 MW / 2 MWh battery with 85% efficiency, buying and selling on the day-ahead market. Every day starts and ends empty. I compared a simple rule (charge in the 2 cheapest hours, sell in the 2 most expensive) with the best possible schedule, which I solved as a linear program with scipy (HiGHS), with max one full cycle per day. I also tried 80% and 90% efficiency.

![Battery revenue](images/battery.png)

In 2025 the best schedule earns about 76k EUR per MW in Poland, 67k in Germany, 61k in Denmark West, 54k in Spain, 49k in France and 30k in Italy North. The simple rule gets 78-99% of that, which surprised me. The money follows the daily price spread: low in 2019-2020, peak in 2022, and going up again in 2024-2025.

This is an **upper bound**. It assumes you know tomorrows prices perfectly, no fees and no battery wear. Real batteries also earn a big part of their money in intraday and balancing markets, which I didn't model.

## What this can't tell you

- These are associations under the controls I used, not proof of cause.
- Flows between countries and the neighbours wind and solar are not in the model. This matters most for Denmark West.
- Gas prices are monthly, so moves inside a month are not captured.
- French nuclear was very low in 2022 and I don't control for it. Dropping 2022 is only a partial check.
- Averaging the new 15 min prices to hourly hides some negative quarter hours and some battery spread.
- The forecast is tested on one year only.

## Things I changed during the project

- Q1: missing solar forecasts are set to 0 when actual solar was 0 (night hours some zones leave empty). Poland has no solar forecast before April 2020, so it starts there.
- Q2: in the logit, hour and month levels with fewer than 5 negative hours in a zone are dropped, otherwise the model doesn't converge (for example Spain never has negative prices at night).
- Q2: added a 2023-2025 only check after I saw that Spain and Poland had no negative prices before 2023/24. This was not in the original plan.

## Files

```
pipeline/    download, clean, validate, build the database, tableau export
sql/         duckdb views
notebooks/   one notebook per question (q1 to q4)
data/        clean/ parquet files, results/ tables and tableau files, data_quality.md
images/      dashboard screenshots for this readme
```

Tools: Python (pandas, statsmodels, scikit-learn, scipy), DuckDB, SQL, Tableau.

## Run it yourself

Python 3.12+. `pip install -r requirements.txt`, put `ENTSOE_API_TOKEN=...` in a `.env` file, then run the scripts in `pipeline/` (download_fuel_prices, download_entsoe, clean_entsoe, validate, build_db), the 4 notebooks, and `pipeline/export_tableau.py`.

## License

MIT
