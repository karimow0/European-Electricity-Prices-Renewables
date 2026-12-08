# Data quality report

Made by `pipeline/validate.py`.

## Gas and CO2

- Gas: 84 of 84 months present, range 4.6 to 235.7 EUR/MWh
- CO2: 1494 auction days, range 14.6 to 97.5 EUR/t
- CO2 auction days per year: 2019: 208, 2020: 209, 2021: 223, 2022: 213, 2023: 215, 2024: 213, 2025: 213
- Longest gap between CO2 auction days: 46 days

## 1. Hours per local day (DST)

Expected per zone over 7 years: 7 days with 23 hours, 7 with 25, the rest 24. Days with missing price hours show up as 'other'.

| zone    |   days_23h |   days_24h |   days_25h |   other |
|:--------|-----------:|-----------:|-----------:|--------:|
| DE_LU   |          7 |       2543 |          7 |       0 |
| ES      |          7 |       2543 |          7 |       0 |
| FR      |          7 |       2543 |          7 |       0 |
| IT_NORD |          7 |       2543 |          7 |       0 |
| PL      |          7 |       2543 |          7 |       0 |
| DK_1    |          7 |       2543 |          7 |       0 |

## 2. Duplicated timestamps (raw data)

_none_

## 3. Missing hours

| zone    | column                 |   missing_hours |   missing_% |   longest_gap_h |   incomplete_days |
|:--------|:-----------------------|----------------:|------------:|----------------:|------------------:|
| DE_LU   | price                  |               0 |        0    |               0 |                 0 |
| DE_LU   | load_actual            |               0 |        0    |               0 |                 0 |
| DE_LU   | load_forecast          |              50 |        0.08 |              24 |                 4 |
| DE_LU   | solar_forecast         |               3 |        0    |               1 |                 3 |
| DE_LU   | wind_onshore_forecast  |               3 |        0    |               1 |                 3 |
| DE_LU   | wind_offshore_forecast |               0 |        0    |               0 |                 0 |
| ES      | price                  |               0 |        0    |               0 |                 0 |
| ES      | load_actual            |              35 |        0.06 |              35 |                 2 |
| ES      | load_forecast          |               1 |        0    |               1 |                 1 |
| ES      | solar_forecast         |             121 |        0.2  |             120 |                 6 |
| ES      | wind_onshore_forecast  |              73 |        0.12 |              24 |                 4 |
| ES      | wind_offshore_forecast |           61368 |      100    |           61368 |              2557 |
| FR      | price                  |               0 |        0    |               0 |                 0 |
| FR      | load_actual            |              48 |        0.08 |               6 |                26 |
| FR      | load_forecast          |               0 |        0    |               0 |                 0 |
| FR      | solar_forecast         |             352 |        0.57 |              49 |                21 |
| FR      | wind_onshore_forecast  |             326 |        0.53 |              48 |                20 |
| FR      | wind_offshore_forecast |           40295 |       65.66 |           40295 |              1679 |
| IT_NORD | price                  |               0 |        0    |               0 |                 0 |
| IT_NORD | load_actual            |               0 |        0    |               0 |                 0 |
| IT_NORD | load_forecast          |               0 |        0    |               0 |                 0 |
| IT_NORD | solar_forecast         |            1466 |        2.39 |              48 |                61 |
| IT_NORD | wind_onshore_forecast  |             266 |        0.43 |              25 |                11 |
| IT_NORD | wind_offshore_forecast |           61368 |      100    |           61368 |              2557 |
| PL      | price                  |               0 |        0    |               0 |                 0 |
| PL      | load_actual            |               0 |        0    |               0 |                 0 |
| PL      | load_forecast          |               0 |        0    |               0 |                 0 |
| PL      | solar_forecast         |           11159 |       18.18 |           11159 |               465 |
| PL      | wind_onshore_forecast  |              24 |        0.04 |              24 |                 1 |
| PL      | wind_offshore_forecast |           61368 |      100    |           61368 |              2557 |
| DK_1    | price                  |               0 |        0    |               0 |                 0 |
| DK_1    | load_actual            |              11 |        0.02 |               5 |                 4 |
| DK_1    | load_forecast          |               0 |        0    |               0 |                 0 |
| DK_1    | solar_forecast         |             384 |        0.63 |              48 |                16 |
| DK_1    | wind_onshore_forecast  |             306 |        0.5  |              48 |                13 |
| DK_1    | wind_offshore_forecast |             216 |        0.35 |              48 |                 9 |

## 4. Resolution changes (minutes per step)

| zone    | dataset             | variable                       |   step_min | first_day   | last_day   |   days |
|:--------|:--------------------|:-------------------------------|-----------:|:------------|:-----------|-------:|
| DE_LU   | prices              | prices                         |         60 | 2019-01-01  | 2025-09-30 |   2465 |
| DE_LU   | prices              | prices                         |         15 | 2025-10-01  | 2025-12-31 |     92 |
| DK_1    | generation          | Biomass                        |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Biomass                        |         15 | 2025-04-08  | 2025-04-08 |      1 |
| DK_1    | generation          | Biomass                        |         60 | 2025-04-09  | 2025-04-09 |      1 |
| DK_1    | generation          | Biomass                        |         15 | 2025-04-10  | 2025-12-31 |    266 |
| DK_1    | generation          | Fossil Gas                     |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Fossil Gas                     |         15 | 2025-04-08  | 2025-04-08 |      1 |
| DK_1    | generation          | Fossil Gas                     |         60 | 2025-04-09  | 2025-04-09 |      1 |
| DK_1    | generation          | Fossil Gas                     |         15 | 2025-04-10  | 2025-12-31 |    266 |
| DK_1    | generation          | Fossil Hard coal               |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Fossil Hard coal               |         15 | 2025-04-08  | 2025-04-08 |      1 |
| DK_1    | generation          | Fossil Hard coal               |         60 | 2025-04-09  | 2025-04-09 |      1 |
| DK_1    | generation          | Fossil Hard coal               |         15 | 2025-04-10  | 2025-12-31 |    266 |
| DK_1    | generation          | Fossil Oil                     |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Fossil Oil                     |         15 | 2025-04-08  | 2025-04-08 |      1 |
| DK_1    | generation          | Fossil Oil                     |         60 | 2025-04-09  | 2025-04-09 |      1 |
| DK_1    | generation          | Fossil Oil                     |         15 | 2025-04-10  | 2025-12-31 |    266 |
| DK_1    | generation          | Hydro Run-of-river and pondage |         60 | 2019-01-01  | 2025-04-07 |   2271 |
| DK_1    | generation          | Hydro Run-of-river and pondage |         15 | 2025-04-08  | 2025-12-31 |    268 |
| DK_1    | generation          | Other renewable                |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Other renewable                |         15 | 2025-04-08  | 2025-12-31 |    268 |
| DK_1    | generation          | Solar                          |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Solar                          |         15 | 2025-04-08  | 2025-04-08 |      1 |
| DK_1    | generation          | Solar                          |         60 | 2025-04-09  | 2025-04-09 |      1 |
| DK_1    | generation          | Solar                          |         15 | 2025-04-10  | 2025-12-31 |    266 |
| DK_1    | generation          | Waste                          |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Waste                          |         15 | 2025-04-08  | 2025-04-08 |      1 |
| DK_1    | generation          | Waste                          |         60 | 2025-04-09  | 2025-04-09 |      1 |
| DK_1    | generation          | Waste                          |         15 | 2025-04-10  | 2025-12-31 |    266 |
| DK_1    | generation          | Wind Offshore                  |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Wind Offshore                  |         15 | 2025-04-08  | 2025-04-08 |      1 |
| DK_1    | generation          | Wind Offshore                  |         60 | 2025-04-09  | 2025-04-09 |      1 |
| DK_1    | generation          | Wind Offshore                  |         15 | 2025-04-10  | 2025-12-31 |    266 |
| DK_1    | generation          | Wind Onshore                   |         60 | 2019-01-01  | 2025-04-07 |   2289 |
| DK_1    | generation          | Wind Onshore                   |         15 | 2025-04-08  | 2025-04-08 |      1 |
| DK_1    | generation          | Wind Onshore                   |         60 | 2025-04-09  | 2025-04-09 |      1 |
| DK_1    | generation          | Wind Onshore                   |         15 | 2025-04-10  | 2025-12-31 |    266 |
| DK_1    | prices              | prices                         |         60 | 2019-01-01  | 2025-09-30 |   2465 |
| DK_1    | prices              | prices                         |         15 | 2025-10-01  | 2025-12-31 |     92 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2019-01-01  | 2020-02-29 |    425 |
| DK_1    | wind_solar_forecast | Solar                          |       2940 | 2020-03-02  | 2020-03-02 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2020-03-03  | 2020-07-15 |    135 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2020-07-16  | 2020-07-16 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2020-07-17  | 2020-08-03 |     18 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2020-08-04  | 2020-08-04 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2020-08-05  | 2021-10-07 |    429 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2021-10-08  | 2021-10-08 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2021-10-09  | 2021-10-13 |      5 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2021-10-14  | 2021-10-14 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2021-10-15  | 2022-04-30 |    198 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2022-05-01  | 2022-05-01 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2022-05-02  | 2022-07-29 |     89 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2022-07-30  | 2022-07-30 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2022-07-31  | 2022-08-11 |     12 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2022-08-12  | 2022-08-12 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2022-08-13  | 2022-08-16 |      4 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2022-08-17  | 2022-08-17 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2022-08-18  | 2022-08-24 |      7 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2022-08-25  | 2022-08-25 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2022-08-26  | 2022-08-28 |      3 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2022-08-29  | 2022-08-29 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2022-08-30  | 2022-08-31 |      2 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2022-09-01  | 2022-09-01 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2022-09-02  | 2022-10-09 |     38 |
| DK_1    | wind_solar_forecast | Solar                          |        780 | 2022-10-10  | 2022-10-10 |      1 |
| DK_1    | wind_solar_forecast | Solar                          |         60 | 2022-10-11  | 2025-04-07 |    910 |
| DK_1    | wind_solar_forecast | Solar                          |         15 | 2025-04-08  | 2025-12-31 |    268 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |         60 | 2019-01-01  | 2020-02-29 |    425 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |       2940 | 2020-03-02  | 2020-03-02 |      1 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |         60 | 2020-03-03  | 2021-10-07 |    584 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |        780 | 2021-10-08  | 2021-10-08 |      1 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |         60 | 2021-10-09  | 2021-10-13 |      5 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |        780 | 2021-10-14  | 2021-10-14 |      1 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |         60 | 2021-10-15  | 2023-04-10 |    543 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |        780 | 2023-04-11  | 2023-04-11 |      1 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |         60 | 2023-04-12  | 2025-04-07 |    727 |
| DK_1    | wind_solar_forecast | Wind Offshore                  |         15 | 2025-04-08  | 2025-12-31 |    267 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2019-01-01  | 2020-02-29 |    425 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |       2940 | 2020-03-02  | 2020-03-02 |      1 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2020-03-03  | 2021-01-14 |    318 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |       1500 | 2021-01-15  | 2021-01-15 |      1 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2021-01-16  | 2021-06-29 |    165 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |        780 | 2021-06-30  | 2021-06-30 |      1 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2021-07-01  | 2021-10-07 |     99 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |        780 | 2021-10-08  | 2021-10-08 |      1 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2021-10-09  | 2021-10-13 |      5 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |        780 | 2021-10-14  | 2021-10-14 |      1 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2021-10-15  | 2024-05-31 |    960 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |        780 | 2024-06-01  | 2024-06-01 |      1 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2024-06-02  | 2024-11-16 |    168 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |       1500 | 2024-11-17  | 2024-11-17 |      1 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2024-11-18  | 2025-02-25 |    100 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |       1500 | 2025-02-26  | 2025-02-26 |      1 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         60 | 2025-02-27  | 2025-04-07 |     40 |
| DK_1    | wind_solar_forecast | Wind Onshore                   |         15 | 2025-04-08  | 2025-12-31 |    267 |
| ES      | generation          | Biomass                        |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Biomass                        |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Fossil Brown coal/Lignite      |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Fossil Brown coal/Lignite      |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Fossil Coal-derived gas        |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Fossil Coal-derived gas        |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Fossil Gas                     |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Fossil Gas                     |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Fossil Hard coal               |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Fossil Hard coal               |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Fossil Oil                     |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Fossil Oil                     |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Fossil Oil shale               |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Fossil Oil shale               |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Fossil Peat                    |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Fossil Peat                    |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Geothermal                     |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Geothermal                     |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Hydro Pumped Storage           |       3405 | 2022-08-08  | 2022-08-08 |      1 |
| ES      | generation          | Hydro Pumped Storage           |         15 | 2022-12-11  | 2025-12-31 |   1117 |
| ES      | generation          | Hydro Run-of-river and pondage |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Hydro Run-of-river and pondage |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Hydro Water Reservoir          |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Hydro Water Reservoir          |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Marine                         |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Marine                         |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Nuclear                        |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Nuclear                        |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Other                          |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Other                          |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Other renewable                |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Other renewable                |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Solar                          |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Solar                          |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Waste                          |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Waste                          |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Wind Offshore                  |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Wind Offshore                  |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | generation          | Wind Onshore                   |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | generation          | Wind Onshore                   |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | load                | Actual Load                    |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | load                | Actual Load                    |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | load_forecast       | Forecasted Load                |         60 | 2019-01-01  | 2022-05-22 |   1238 |
| ES      | load_forecast       | Forecasted Load                |         15 | 2022-05-23  | 2025-12-31 |   1319 |
| ES      | prices              | prices                         |         60 | 2019-01-01  | 2025-09-30 |   2465 |
| ES      | prices              | prices                         |         15 | 2025-10-01  | 2025-12-31 |     92 |
| ES      | wind_solar_forecast | Solar                          |         60 | 2019-01-01  | 2022-05-23 |   1239 |
| ES      | wind_solar_forecast | Solar                          |         15 | 2022-05-24  | 2025-12-31 |   1314 |
| ES      | wind_solar_forecast | Wind Onshore                   |         60 | 2019-01-01  | 2020-01-04 |    369 |
| ES      | wind_solar_forecast | Wind Onshore                   |       1500 | 2020-01-05  | 2020-01-05 |      1 |
| ES      | wind_solar_forecast | Wind Onshore                   |         60 | 2020-01-06  | 2022-05-23 |    869 |
| ES      | wind_solar_forecast | Wind Onshore                   |         15 | 2022-05-24  | 2025-12-31 |   1318 |
| FR      | generation          | Biomass                        |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Biomass                        |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Fossil Gas                     |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Fossil Gas                     |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Fossil Hard coal               |        120 | 2019-01-01  | 2019-01-01 |      1 |
| FR      | generation          | Fossil Hard coal               |         60 | 2019-01-02  | 2019-02-28 |     58 |
| FR      | generation          | Fossil Hard coal               |        390 | 2019-03-01  | 2019-03-01 |      1 |
| FR      | generation          | Fossil Hard coal               |       2190 | 2019-03-04  | 2019-03-04 |      1 |
| FR      | generation          | Fossil Hard coal               |         60 | 2019-03-05  | 2019-03-08 |      4 |
| FR      | generation          | Fossil Hard coal               |        120 | 2019-03-09  | 2019-03-09 |      1 |
| FR      | generation          | Fossil Hard coal               |         60 | 2019-03-10  | 2019-03-20 |     11 |
| FR      | generation          | Fossil Hard coal               |       1380 | 2019-03-21  | 2019-03-21 |      1 |
| FR      | generation          | Fossil Hard coal               |         60 | 2019-03-23  | 2019-05-22 |     55 |
| FR      | generation          | Fossil Hard coal               |        780 | 2019-05-23  | 2019-05-23 |      1 |
| FR      | generation          | Fossil Hard coal               |         60 | 2019-05-24  | 2020-07-18 |    421 |
| FR      | generation          | Fossil Hard coal               |       1080 | 2020-07-19  | 2020-07-19 |      1 |
| FR      | generation          | Fossil Hard coal               |         60 | 2020-07-20  | 2022-05-05 |    650 |
| FR      | generation          | Fossil Hard coal               |        780 | 2022-05-06  | 2022-05-06 |      1 |
| FR      | generation          | Fossil Hard coal               |         60 | 2022-05-07  | 2024-12-18 |    956 |
| FR      | generation          | Fossil Hard coal               |         15 | 2024-12-19  | 2025-02-14 |     38 |
| FR      | generation          | Fossil Hard coal               |      77010 | 2025-04-08  | 2025-04-08 |      1 |
| FR      | generation          | Fossil Hard coal               |         15 | 2025-04-09  | 2025-04-09 |      1 |
| FR      | generation          | Fossil Hard coal               |     271140 | 2025-10-14  | 2025-10-14 |      1 |
| FR      | generation          | Fossil Hard coal               |         15 | 2025-11-03  | 2025-12-05 |     22 |
| FR      | generation          | Fossil Hard coal               |       3915 | 2025-12-08  | 2025-12-08 |      1 |
| FR      | generation          | Fossil Hard coal               |         15 | 2025-12-16  | 2025-12-31 |      6 |
| FR      | generation          | Fossil Oil                     |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Fossil Oil                     |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-01-01  | 2019-01-12 |     12 |
| FR      | generation          | Hydro Pumped Storage           |        360 | 2019-01-13  | 2019-01-13 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-01-14  | 2019-02-08 |     26 |
| FR      | generation          | Hydro Pumped Storage           |        720 | 2019-02-09  | 2019-02-09 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-02-10  | 2019-03-02 |     21 |
| FR      | generation          | Hydro Pumped Storage           |        690 | 2019-03-03  | 2019-03-03 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-03-04  | 2019-03-08 |      5 |
| FR      | generation          | Hydro Pumped Storage           |        420 | 2019-03-09  | 2019-03-09 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-03-10  | 2019-03-23 |     14 |
| FR      | generation          | Hydro Pumped Storage           |        630 | 2019-03-24  | 2019-03-24 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-03-25  | 2019-05-24 |     60 |
| FR      | generation          | Hydro Pumped Storage           |        120 | 2019-05-25  | 2019-05-25 |      1 |
| FR      | generation          | Hydro Pumped Storage           |        690 | 2019-05-26  | 2019-05-26 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-05-27  | 2019-09-28 |    125 |
| FR      | generation          | Hydro Pumped Storage           |        240 | 2019-09-29  | 2019-09-29 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-09-30  | 2019-10-05 |      6 |
| FR      | generation          | Hydro Pumped Storage           |        420 | 2019-10-06  | 2019-10-06 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-10-07  | 2019-10-25 |     19 |
| FR      | generation          | Hydro Pumped Storage           |        690 | 2019-10-26  | 2019-10-26 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2019-10-27  | 2020-02-08 |    104 |
| FR      | generation          | Hydro Pumped Storage           |       1380 | 2020-02-09  | 2020-02-09 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-02-10  | 2020-02-15 |      6 |
| FR      | generation          | Hydro Pumped Storage           |       1440 | 2020-02-16  | 2020-02-16 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-02-17  | 2020-02-21 |      5 |
| FR      | generation          | Hydro Pumped Storage           |        150 | 2020-02-22  | 2020-02-22 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         90 | 2020-02-23  | 2020-02-23 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-02-24  | 2020-02-28 |      5 |
| FR      | generation          | Hydro Pumped Storage           |        720 | 2020-02-29  | 2020-02-29 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-03-01  | 2020-03-21 |     21 |
| FR      | generation          | Hydro Pumped Storage           |        630 | 2020-03-22  | 2020-03-22 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-03-23  | 2020-07-24 |    123 |
| FR      | generation          | Hydro Pumped Storage           |        120 | 2020-07-25  | 2020-07-25 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-07-26  | 2020-10-03 |     70 |
| FR      | generation          | Hydro Pumped Storage           |        720 | 2020-10-04  | 2020-10-04 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-10-05  | 2020-10-30 |     26 |
| FR      | generation          | Hydro Pumped Storage           |        150 | 2020-10-31  | 2020-10-31 |      1 |
| FR      | generation          | Hydro Pumped Storage           |       1320 | 2020-11-01  | 2020-11-01 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-11-02  | 2020-11-14 |     13 |
| FR      | generation          | Hydro Pumped Storage           |        720 | 2020-11-15  | 2020-11-15 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2020-11-16  | 2021-01-16 |     62 |
| FR      | generation          | Hydro Pumped Storage           |        150 | 2021-01-17  | 2021-01-17 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-01-18  | 2021-02-19 |     33 |
| FR      | generation          | Hydro Pumped Storage           |        240 | 2021-02-20  | 2021-02-20 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-02-21  | 2021-04-24 |     63 |
| FR      | generation          | Hydro Pumped Storage           |        180 | 2021-04-25  | 2021-04-25 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-04-26  | 2021-06-19 |     54 |
| FR      | generation          | Hydro Pumped Storage           |         90 | 2021-06-20  | 2021-06-20 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-06-21  | 2021-09-17 |     89 |
| FR      | generation          | Hydro Pumped Storage           |        180 | 2021-09-18  | 2021-09-18 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-09-19  | 2021-10-02 |     14 |
| FR      | generation          | Hydro Pumped Storage           |        990 | 2021-10-03  | 2021-10-03 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-10-04  | 2021-10-08 |      5 |
| FR      | generation          | Hydro Pumped Storage           |        630 | 2021-10-09  | 2021-10-09 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-10-10  | 2021-12-03 |     54 |
| FR      | generation          | Hydro Pumped Storage           |        690 | 2021-12-04  | 2021-12-04 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-12-05  | 2021-12-17 |     13 |
| FR      | generation          | Hydro Pumped Storage           |        150 | 2021-12-18  | 2021-12-18 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2021-12-19  | 2022-01-01 |     14 |
| FR      | generation          | Hydro Pumped Storage           |        600 | 2022-01-02  | 2022-01-02 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2022-01-03  | 2022-02-05 |     34 |
| FR      | generation          | Hydro Pumped Storage           |       1260 | 2022-02-06  | 2022-02-06 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2022-02-07  | 2022-02-12 |      6 |
| FR      | generation          | Hydro Pumped Storage           |        240 | 2022-02-13  | 2022-02-13 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2022-02-14  | 2022-02-19 |      6 |
| FR      | generation          | Hydro Pumped Storage           |        120 | 2022-02-20  | 2022-02-20 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2022-02-21  | 2022-09-16 |    208 |
| FR      | generation          | Hydro Pumped Storage           |        120 | 2022-09-17  | 2022-09-17 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2022-09-18  | 2022-11-19 |     63 |
| FR      | generation          | Hydro Pumped Storage           |        120 | 2022-11-20  | 2022-11-20 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2022-11-21  | 2023-01-06 |     46 |
| FR      | generation          | Hydro Pumped Storage           |        540 | 2023-01-07  | 2023-01-07 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2023-01-08  | 2023-01-13 |      6 |
| FR      | generation          | Hydro Pumped Storage           |        540 | 2023-01-14  | 2023-01-14 |      1 |
| FR      | generation          | Hydro Pumped Storage           |        120 | 2023-01-15  | 2023-01-15 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2023-01-16  | 2023-09-02 |    229 |
| FR      | generation          | Hydro Pumped Storage           |        150 | 2023-09-03  | 2023-09-03 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2023-09-04  | 2023-10-27 |     54 |
| FR      | generation          | Hydro Pumped Storage           |       1320 | 2023-10-29  | 2023-10-29 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2023-10-30  | 2023-12-08 |     40 |
| FR      | generation          | Hydro Pumped Storage           |        390 | 2023-12-09  | 2023-12-09 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2023-12-10  | 2024-02-21 |     73 |
| FR      | generation          | Hydro Pumped Storage           |        120 | 2024-02-22  | 2024-02-22 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2024-02-23  | 2024-09-07 |    198 |
| FR      | generation          | Hydro Pumped Storage           |        600 | 2024-09-08  | 2024-09-08 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2024-09-09  | 2024-10-19 |     41 |
| FR      | generation          | Hydro Pumped Storage           |        570 | 2024-10-20  | 2024-10-20 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2024-10-21  | 2024-12-06 |     46 |
| FR      | generation          | Hydro Pumped Storage           |       1200 | 2024-12-07  | 2024-12-07 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2024-12-08  | 2024-12-14 |      7 |
| FR      | generation          | Hydro Pumped Storage           |        600 | 2024-12-15  | 2024-12-15 |      1 |
| FR      | generation          | Hydro Pumped Storage           |         60 | 2024-12-16  | 2024-12-18 |      3 |
| FR      | generation          | Hydro Pumped Storage           |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Hydro Run-of-river and pondage |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Hydro Run-of-river and pondage |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Hydro Water Reservoir          |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Hydro Water Reservoir          |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Nuclear                        |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Nuclear                        |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Solar                          |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Solar                          |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Waste                          |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Waste                          |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Wind Offshore                  |         60 | 2023-05-31  | 2023-06-08 |      7 |
| FR      | generation          | Wind Offshore                  |        720 | 2023-06-09  | 2023-06-09 |      1 |
| FR      | generation          | Wind Offshore                  |       5940 | 2023-06-13  | 2023-06-13 |      1 |
| FR      | generation          | Wind Offshore                  |       5490 | 2023-06-20  | 2023-06-20 |      1 |
| FR      | generation          | Wind Offshore                  |         60 | 2023-06-21  | 2024-12-18 |    547 |
| FR      | generation          | Wind Offshore                  |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | generation          | Wind Onshore                   |         60 | 2019-01-01  | 2024-12-18 |   2179 |
| FR      | generation          | Wind Onshore                   |         15 | 2024-12-19  | 2025-12-31 |    378 |
| FR      | load                | Actual Load                    |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| FR      | load                | Actual Load                    |         15 | 2024-12-31  | 2025-12-31 |    366 |
| FR      | load_forecast       | Forecasted Load                |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| FR      | load_forecast       | Forecasted Load                |         15 | 2024-12-31  | 2025-12-31 |    366 |
| FR      | prices              | prices                         |         60 | 2019-01-01  | 2025-09-30 |   2465 |
| FR      | prices              | prices                         |         15 | 2025-10-01  | 2025-12-31 |     92 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2019-01-01  | 2019-02-04 |     35 |
| FR      | wind_solar_forecast | Solar                          |       1500 | 2019-02-05  | 2019-02-05 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2019-02-06  | 2019-10-25 |    262 |
| FR      | wind_solar_forecast | Solar                          |       3000 | 2019-10-27  | 2019-10-27 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2019-10-28  | 2020-07-11 |    258 |
| FR      | wind_solar_forecast | Solar                          |       1500 | 2020-07-13  | 2020-07-13 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2020-07-14  | 2020-10-23 |    102 |
| FR      | wind_solar_forecast | Solar                          |       3000 | 2020-10-25  | 2020-10-25 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2020-10-26  | 2020-11-10 |     16 |
| FR      | wind_solar_forecast | Solar                          |       2940 | 2020-11-12  | 2020-11-12 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2020-11-13  | 2021-06-22 |    222 |
| FR      | wind_solar_forecast | Solar                          |        780 | 2021-06-23  | 2021-06-23 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2021-06-24  | 2021-10-29 |    128 |
| FR      | wind_solar_forecast | Solar                          |       3000 | 2021-10-31  | 2021-10-31 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2021-11-01  | 2022-04-06 |    157 |
| FR      | wind_solar_forecast | Solar                          |        780 | 2022-04-07  | 2022-04-07 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2022-04-08  | 2023-04-17 |    375 |
| FR      | wind_solar_forecast | Solar                          |        780 | 2023-04-18  | 2023-04-18 |      1 |
| FR      | wind_solar_forecast | Solar                          |         60 | 2023-04-19  | 2025-12-31 |    988 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2019-01-01  | 2019-10-26 |    299 |
| FR      | wind_solar_forecast | Wind Onshore                   |        720 | 2019-10-27  | 2019-10-27 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2019-10-28  | 2020-03-17 |    142 |
| FR      | wind_solar_forecast | Wind Onshore                   |        720 | 2020-03-18  | 2020-03-18 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2020-03-19  | 2020-07-11 |    115 |
| FR      | wind_solar_forecast | Wind Onshore                   |       1500 | 2020-07-13  | 2020-07-13 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2020-07-14  | 2020-10-24 |    103 |
| FR      | wind_solar_forecast | Wind Onshore                   |        720 | 2020-10-25  | 2020-10-25 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2020-10-26  | 2020-11-10 |     16 |
| FR      | wind_solar_forecast | Wind Onshore                   |       2940 | 2020-11-12  | 2020-11-12 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2020-11-13  | 2021-02-19 |     99 |
| FR      | wind_solar_forecast | Wind Onshore                   |       1500 | 2021-02-20  | 2021-02-20 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2021-02-21  | 2021-03-03 |     11 |
| FR      | wind_solar_forecast | Wind Onshore                   |        720 | 2021-03-04  | 2021-03-04 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2021-03-05  | 2021-06-22 |    110 |
| FR      | wind_solar_forecast | Wind Onshore                   |        780 | 2021-06-23  | 2021-06-23 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2021-06-24  | 2022-11-11 |    506 |
| FR      | wind_solar_forecast | Wind Onshore                   |        720 | 2022-11-12  | 2022-11-12 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2022-11-13  | 2023-04-17 |    156 |
| FR      | wind_solar_forecast | Wind Onshore                   |        780 | 2023-04-18  | 2023-04-18 |      1 |
| FR      | wind_solar_forecast | Wind Onshore                   |         60 | 2023-04-19  | 2025-12-31 |    988 |
| IT_NORD | generation          | Biomass                        |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Biomass                        |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Energy storage                 |         15 | 2024-12-31  | 2024-12-31 |      1 |
| IT_NORD | generation          | Energy storage                 |         30 | 2025-01-01  | 2025-01-01 |      1 |
| IT_NORD | generation          | Energy storage                 |         15 | 2025-01-02  | 2025-06-29 |    179 |
| IT_NORD | generation          | Energy storage                 |       1470 | 2025-07-01  | 2025-07-01 |      1 |
| IT_NORD | generation          | Energy storage                 |         15 | 2025-07-02  | 2025-12-31 |    183 |
| IT_NORD | generation          | Fossil Coal-derived gas        |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Fossil Coal-derived gas        |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Fossil Gas                     |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Fossil Gas                     |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Fossil Hard coal               |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Fossil Hard coal               |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Fossil Oil                     |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Fossil Oil                     |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Geothermal                     |         60 | 2024-08-19  | 2024-11-23 |     97 |
| IT_NORD | generation          | Geothermal                     |      10140 | 2024-11-30  | 2024-11-30 |      1 |
| IT_NORD | generation          | Geothermal                     |         60 | 2024-12-01  | 2024-12-06 |      6 |
| IT_NORD | generation          | Geothermal                     |         15 | 2024-12-31  | 2025-01-03 |      4 |
| IT_NORD | generation          | Geothermal                     |      12975 | 2025-01-12  | 2025-01-12 |      1 |
| IT_NORD | generation          | Geothermal                     |       2880 | 2025-01-14  | 2025-01-14 |      1 |
| IT_NORD | generation          | Geothermal                     |       1440 | 2025-01-15  | 2025-01-24 |     10 |
| IT_NORD | generation          | Geothermal                     |         15 | 2025-01-25  | 2025-01-26 |      2 |
| IT_NORD | generation          | Geothermal                     |       1440 | 2025-01-27  | 2025-01-31 |      5 |
| IT_NORD | generation          | Geothermal                     |         15 | 2025-05-29  | 2025-12-19 |     95 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2019-01-01  | 2019-01-26 |     25 |
| IT_NORD | generation          | Hydro Pumped Storage           |        660 | 2019-01-27  | 2019-01-27 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2019-01-28  | 2019-02-04 |      8 |
| IT_NORD | generation          | Hydro Pumped Storage           |        390 | 2019-02-05  | 2019-02-05 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2019-02-06  | 2019-03-02 |     25 |
| IT_NORD | generation          | Hydro Pumped Storage           |        240 | 2019-03-03  | 2019-03-03 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2019-03-04  | 2019-04-05 |     33 |
| IT_NORD | generation          | Hydro Pumped Storage           |        270 | 2019-04-06  | 2019-04-06 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2019-04-07  | 2020-02-08 |    308 |
| IT_NORD | generation          | Hydro Pumped Storage           |         90 | 2020-02-09  | 2020-02-09 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2020-02-10  | 2020-03-06 |     26 |
| IT_NORD | generation          | Hydro Pumped Storage           |       1200 | 2020-03-07  | 2020-03-07 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2020-03-08  | 2020-05-16 |     70 |
| IT_NORD | generation          | Hydro Pumped Storage           |        120 | 2020-05-17  | 2020-05-17 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2020-05-18  | 2022-10-01 |    867 |
| IT_NORD | generation          | Hydro Pumped Storage           |        720 | 2022-10-02  | 2022-10-02 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2022-10-03  | 2023-03-24 |    173 |
| IT_NORD | generation          | Hydro Pumped Storage           |        240 | 2023-03-25  | 2023-03-25 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2023-03-26  | 2023-04-08 |     14 |
| IT_NORD | generation          | Hydro Pumped Storage           |        240 | 2023-04-09  | 2023-04-09 |      1 |
| IT_NORD | generation          | Hydro Pumped Storage           |         60 | 2023-04-10  | 2024-12-30 |    631 |
| IT_NORD | generation          | Hydro Pumped Storage           |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Hydro Run-of-river and pondage |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Hydro Run-of-river and pondage |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Hydro Water Reservoir          |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Hydro Water Reservoir          |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Other                          |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Other                          |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Other renewable                |         15 | 2024-12-31  | 2024-12-31 |      1 |
| IT_NORD | generation          | Other renewable                |         30 | 2025-01-01  | 2025-01-01 |      1 |
| IT_NORD | generation          | Other renewable                |         15 | 2025-01-02  | 2025-04-04 |     93 |
| IT_NORD | generation          | Other renewable                |         22 | 2025-04-05  | 2025-04-05 |      1 |
| IT_NORD | generation          | Other renewable                |         15 | 2025-04-06  | 2025-07-08 |     94 |
| IT_NORD | generation          | Solar                          |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Solar                          |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | generation          | Waste                          |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Waste                          |         15 | 2024-12-31  | 2025-06-01 |      5 |
| IT_NORD | generation          | Wind Onshore                   |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | generation          | Wind Onshore                   |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | load                | Actual Load                    |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | load                | Actual Load                    |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | load_forecast       | Forecasted Load                |         60 | 2019-01-01  | 2024-12-30 |   2191 |
| IT_NORD | load_forecast       | Forecasted Load                |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | prices              | prices                         |         60 | 2019-01-01  | 2025-09-30 |   2465 |
| IT_NORD | prices              | prices                         |         15 | 2025-10-01  | 2025-12-31 |     92 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-01-01  | 2019-06-24 |    175 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2019-06-26  | 2019-06-26 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-06-27  | 2019-07-12 |     16 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2019-07-13  | 2019-07-13 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-07-14  | 2019-07-28 |     15 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2019-07-30  | 2019-07-30 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-07-31  | 2019-08-05 |      6 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2019-08-06  | 2019-08-06 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-08-07  | 2019-08-07 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2019-08-08  | 2019-08-08 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-08-09  | 2019-08-09 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2019-08-10  | 2019-08-10 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-08-11  | 2019-08-11 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2019-08-12  | 2019-08-12 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-08-13  | 2019-08-23 |     11 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2019-08-24  | 2019-08-24 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-08-25  | 2019-10-23 |     60 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2019-10-24  | 2019-10-24 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-10-25  | 2019-10-28 |      4 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2019-10-29  | 2019-10-29 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-10-30  | 2019-11-08 |     10 |
| IT_NORD | wind_solar_forecast | Solar                          |       2940 | 2019-11-10  | 2019-11-10 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-11-11  | 2019-11-15 |      5 |
| IT_NORD | wind_solar_forecast | Solar                          |       2940 | 2019-11-17  | 2019-11-17 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-11-18  | 2019-11-22 |      5 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2019-11-23  | 2019-11-23 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-11-24  | 2019-11-24 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2019-11-25  | 2019-11-25 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-11-26  | 2019-12-27 |     32 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2019-12-28  | 2019-12-28 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2019-12-29  | 2020-01-08 |     11 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-01-09  | 2020-01-09 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-01-10  | 2020-01-29 |     20 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-01-30  | 2020-01-30 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-01-31  | 2020-02-03 |      4 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-02-04  | 2020-02-04 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-02-05  | 2020-02-07 |      3 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-02-08  | 2020-02-08 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-02-09  | 2020-03-02 |     23 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-03-03  | 2020-03-03 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-03-04  | 2020-03-26 |     23 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-03-27  | 2020-03-27 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-03-28  | 2020-04-15 |     19 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-04-16  | 2020-04-16 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-04-17  | 2020-04-17 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-04-18  | 2020-04-18 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-04-19  | 2020-05-01 |     13 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-05-02  | 2020-05-02 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-05-03  | 2020-05-26 |     24 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-05-27  | 2020-05-27 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-05-28  | 2020-06-07 |     11 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-06-08  | 2020-06-08 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-06-09  | 2020-06-21 |     13 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-06-22  | 2020-06-22 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-06-23  | 2020-07-24 |     32 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-07-26  | 2020-07-26 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-07-27  | 2020-07-28 |      2 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-07-29  | 2020-07-29 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-07-30  | 2020-08-05 |      7 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-08-06  | 2020-08-06 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-08-07  | 2020-09-20 |     45 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-09-21  | 2020-09-21 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-09-22  | 2020-09-25 |      4 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-09-26  | 2020-09-26 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-09-27  | 2020-09-28 |      2 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-09-29  | 2020-09-29 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-09-30  | 2020-10-16 |     17 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-10-17  | 2020-10-17 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-10-18  | 2020-10-20 |      3 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2020-10-21  | 2020-10-21 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-10-22  | 2020-10-27 |      6 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-10-28  | 2020-10-28 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-10-29  | 2020-10-29 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-10-30  | 2020-10-30 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-10-31  | 2020-11-04 |      5 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-11-05  | 2020-11-05 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-11-06  | 2020-11-11 |      6 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-11-12  | 2020-11-12 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-11-13  | 2020-11-17 |      5 |
| IT_NORD | wind_solar_forecast | Solar                          |       2940 | 2020-11-19  | 2020-11-19 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-11-20  | 2020-12-14 |     25 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-12-15  | 2020-12-15 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-12-16  | 2020-12-16 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-12-17  | 2020-12-17 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-12-18  | 2020-12-21 |      4 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-12-22  | 2020-12-22 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-12-23  | 2020-12-23 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-12-24  | 2020-12-24 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-12-25  | 2020-12-27 |      3 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2020-12-28  | 2020-12-28 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2020-12-29  | 2022-09-18 |    629 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2022-09-19  | 2022-09-19 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2022-09-20  | 2023-07-03 |    287 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2023-07-04  | 2023-07-04 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2023-07-05  | 2023-07-14 |     10 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2023-07-15  | 2023-07-15 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2023-07-16  | 2023-07-20 |      5 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2023-07-21  | 2023-07-21 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2023-07-22  | 2023-10-28 |     99 |
| IT_NORD | wind_solar_forecast | Solar                          |       1560 | 2023-10-29  | 2023-10-29 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2023-10-30  | 2024-03-06 |    129 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2024-03-07  | 2024-03-07 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2024-03-08  | 2024-10-08 |    215 |
| IT_NORD | wind_solar_forecast | Solar                          |        780 | 2024-10-09  | 2024-10-09 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2024-10-10  | 2024-10-26 |     17 |
| IT_NORD | wind_solar_forecast | Solar                          |       1560 | 2024-10-27  | 2024-10-27 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2024-10-28  | 2024-12-11 |     45 |
| IT_NORD | wind_solar_forecast | Solar                          |       1500 | 2024-12-12  | 2024-12-12 |      1 |
| IT_NORD | wind_solar_forecast | Solar                          |         60 | 2024-12-13  | 2024-12-30 |     18 |
| IT_NORD | wind_solar_forecast | Solar                          |         15 | 2024-12-31  | 2025-12-31 |    366 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2019-01-01  | 2021-04-02 |    823 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |        780 | 2021-04-03  | 2021-04-03 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2021-04-04  | 2022-09-18 |    533 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |        780 | 2022-09-19  | 2022-09-19 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2022-09-20  | 2023-07-03 |    287 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |        780 | 2023-07-04  | 2023-07-04 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2023-07-05  | 2023-07-14 |     10 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |        780 | 2023-07-15  | 2023-07-15 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2023-07-16  | 2023-07-20 |      5 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |        780 | 2023-07-21  | 2023-07-21 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2023-07-22  | 2023-10-28 |     99 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |       1560 | 2023-10-29  | 2023-10-29 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2023-10-30  | 2024-03-06 |    129 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |       1500 | 2024-03-07  | 2024-03-07 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2024-03-08  | 2024-10-08 |    215 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |        780 | 2024-10-09  | 2024-10-09 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2024-10-10  | 2024-10-26 |     17 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |       1560 | 2024-10-27  | 2024-10-27 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2024-10-28  | 2024-12-11 |     45 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |       1500 | 2024-12-12  | 2024-12-12 |      1 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         60 | 2024-12-13  | 2024-12-30 |     18 |
| IT_NORD | wind_solar_forecast | Wind Onshore                   |         15 | 2024-12-31  | 2025-12-31 |    366 |
| PL      | generation          | Biomass                        |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Biomass                        |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Fossil Brown coal/Lignite      |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Fossil Brown coal/Lignite      |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Fossil Coal-derived gas        |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Fossil Coal-derived gas        |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Fossil Gas                     |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Fossil Gas                     |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Fossil Hard coal               |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Fossil Hard coal               |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Fossil Oil                     |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Fossil Oil                     |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Hydro Pumped Storage           |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Hydro Pumped Storage           |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Hydro Run-of-river and pondage |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Hydro Run-of-river and pondage |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Hydro Water Reservoir          |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Hydro Water Reservoir          |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Solar                          |         60 | 2020-04-09  | 2024-06-12 |   1526 |
| PL      | generation          | Solar                          |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | generation          | Wind Onshore                   |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | generation          | Wind Onshore                   |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | load                | Actual Load                    |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | load                | Actual Load                    |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | load_forecast       | Forecasted Load                |         60 | 2019-01-01  | 2024-06-12 |   1990 |
| PL      | load_forecast       | Forecasted Load                |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | prices              | prices                         |         60 | 2019-01-01  | 2025-09-30 |   2465 |
| PL      | prices              | prices                         |         15 | 2025-10-01  | 2025-12-31 |     92 |
| PL      | wind_solar_forecast | Solar                          |         60 | 2020-04-09  | 2024-06-12 |   1526 |
| PL      | wind_solar_forecast | Solar                          |         15 | 2024-06-13  | 2025-12-31 |    567 |
| PL      | wind_solar_forecast | Wind Onshore                   |         60 | 2019-01-01  | 2019-02-10 |     41 |
| PL      | wind_solar_forecast | Wind Onshore                   |       1500 | 2019-02-11  | 2019-02-11 |      1 |
| PL      | wind_solar_forecast | Wind Onshore                   |         60 | 2019-02-12  | 2024-06-12 |   1948 |
| PL      | wind_solar_forecast | Wind Onshore                   |         15 | 2024-06-13  | 2025-12-31 |    567 |

## 5. Plausible ranges

| check                                                    |   rows |
|:---------------------------------------------------------|-------:|
| price below -500 or above 5000 EUR/MWh                   |      0 |
| negative load_actual                                     |      0 |
| negative load_forecast                                   |      0 |
| negative solar_forecast                                  |      0 |
| negative wind_onshore_forecast                           |      0 |
| negative wind_offshore_forecast                          |      0 |
| negative generation (any fuel)                           |      0 |
| solar forecast > 1% of max between 00:00 and 03:59 local |   3538 |

## 6. Units and currency

| zone    | dataset             | unit   |
|:--------|:--------------------|:-------|
| DE_LU   | generation          | MW     |
| DE_LU   | load                | MW     |
| DE_LU   | load_forecast       | MW     |
| DE_LU   | prices              | EUR    |
| DE_LU   | wind_solar_forecast | MW     |
| DK_1    | generation          | MW     |
| DK_1    | load                | MW     |
| DK_1    | load_forecast       | MW     |
| DK_1    | prices              | EUR    |
| DK_1    | wind_solar_forecast | MW     |
| ES      | generation          | MW     |
| ES      | load                | MW     |
| ES      | load_forecast       | MW     |
| ES      | prices              | EUR    |
| ES      | wind_solar_forecast | MW     |
| FR      | generation          | MW     |
| FR      | load                | MW     |
| FR      | load_forecast       | MW     |
| FR      | prices              | EUR    |
| FR      | wind_solar_forecast | MW     |
| IT_NORD | generation          | MW     |
| IT_NORD | load                | MW     |
| IT_NORD | load_forecast       | MW     |
| IT_NORD | prices              | EUR    |
| IT_NORD | wind_solar_forecast | MW     |
| PL      | generation          | MW     |
| PL      | load                | MW     |
| PL      | load_forecast       | MW     |
| PL      | prices              | EUR    |
| PL      | wind_solar_forecast | MW     |

## 7. Zone configuration

All six zones keep the same EIC code for the whole period. Italy's zone reform of 1 January 2021 is checked by looking for a break in IT_NORD load (see notebooks).

## 8. Cross-check with Ember prices

Not run yet.
