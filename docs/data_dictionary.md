# Data dictionary – `data/processed/`

Built by `notebooks/01_clean_and_merge.ipynb`. Units: area in hectares (ha), production in tonnes (t), yield in tonnes per hectare (t/ha), rainfall in millimetres (mm).

## faostat_maize_long.csv — 448 rows (7 entities × 64 years, 1961–2024)
| Column | Meaning |
|---|---|
| entity | Ghana, Nigeria, Burkina Faso, Côte d'Ivoire, Togo, Western Africa, Africa |
| iso3 | Country code (blank for regions) |
| level | country / subregion / continent |
| year | Calendar year |
| yield_t_per_ha, area_harvested_ha, production_t | FAOSTAT figures |
| area_status, production_status | FAO flag: official, estimate, imputed, unofficial (blank for regions) |
| provisional | True if either figure is imputed or unofficial (e.g. Ghana 2022–2024) |

## srid_maize_district_clean.csv — 889 rows
SRID district data after removing 483 duplicate rows and trimming names. Columns: region, district, year (2013–2017), area_ha, yield_t_per_ha, production_t.

## srid_maize_region_year.csv — 50 rows (10 regions × 5 years)
| Column | Meaning |
|---|---|
| region | One of the 10 pre-2018 regions |
| districts | Number of districts reporting that year |
| area_ha, production_t | Sum over districts |
| yield_t_per_ha | production_t ÷ area_ha (area-weighted) |

## chirps_season_rainfall_region_year.csv — 440 rows (10 regions × 44 years, 1981–2024)
| Column | Meaning |
|---|---|
| zone | North (unimodal): Northern, Upper East, Upper West. South (bimodal): the other seven |
| annual_rain_mm | Jan–Dec total |
| main_season_rain_mm | North: May–Oct. South: major season Apr–Jul |
| minor_season_rain_mm | South only: Sep–Nov (blank in the north) |
| main_season_normal_mm | Region's 1991–2020 average main-season rainfall |
| main_season_anomaly_pct | % above (+) or below (−) that normal |

## maize_region_year_2013_2017.csv — 50 rows
`srid_maize_region_year` joined to `chirps_season_rainfall_region_year` on region and year. Blank cells are the northern minor season.

## maize_national_year_1981_2024.csv — 64 rows (1961–2024)
| Column | Meaning |
|---|---|
| yield_t_per_ha, area_harvested_ha, production_t, provisional | FAOSTAT Ghana |
| maize_weighted_annual_rain_mm, maize_weighted_main_season_rain_mm, maize_weighted_main_season_anomaly_pct | Regional rainfall averaged using each region's share of maize area (see weights file); 1981 onwards |
| yield_trend_t_per_ha | Curved (quadratic) trend fitted over 1981–2024 |
| yield_vs_trend_pct | How far that year's yield was above/below trend (a good or bad year) |
| yield_change_vs_prev_year_pct | Change from the previous year |

## region_maize_area_weights.csv — 10 rows
Each region's share of Ghana's maize area, 2013–2017 average (Brong Ahafo 24%, Eastern 17%, Ashanti 15%, Northern 12% … Greater Accra 0.4%).
