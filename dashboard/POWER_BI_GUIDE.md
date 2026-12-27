# Power BI version – build guide

The web dashboard (`index.html`) is the main, shareable version. This guide rebuilds the same five pages in Power BI, so the project also shows Power BI skills.

> **Mac note:** Power BI Desktop runs only on Windows. On a Mac use a Windows PC, a Windows virtual machine (Parallels / UTM), or a cloud Windows desktop. Power BI Service in the browser can view and share reports but can't build this model from CSVs.

## 1. Load the data

*Home → Get data → Text/CSV*, from `data/processed/`:

| Table | File | Key columns |
|---|---|---|
| National | `maize_national_year_1981_2024.csv` | year |
| FAO | `faostat_maize_long.csv` | entity, year |
| RegionYear | `maize_region_year_2013_2017.csv` | region, year |
| Rain | `chirps_season_rainfall_region_year.csv` | region, year |
| RegionSummary | `region_summary_2013_2017.csv` | region |

In Power Query, set `year` to Whole number and rainfall/yield columns to Decimal number.

Add two small tables (*Modelling → New table*):

```DAX
Years = GENERATESERIES(1961, 2024, 1)        -- rename column to Year
Regions = DISTINCT(Rain[region])
```

## 2. Relationships (star schema)

- `Years[Year]` 1 → * `National[year]`, `FAO[year]`, `RegionYear[year]`, `Rain[year]`
- `Regions[region]` 1 → * `RegionYear[region]`, `Rain[region]`, `RegionSummary[region]`

Single direction, from the dimension to the fact table.

## 3. Measures

```DAX
Production (t) = SUM(RegionYear[production_t])
Area (ha) = SUM(RegionYear[area_ha])
Regional yield (t/ha) = DIVIDE([Production (t)], [Area (ha)])
Share of national production % =
    DIVIDE([Production (t)], CALCULATE([Production (t)], ALL(Regions))) * 100

Ghana yield (t/ha) = AVERAGE(National[yield_t_per_ha])
Ghana yield trend = AVERAGE(National[yield_trend_t_per_ha])
Yield vs trend % = AVERAGE(National[yield_vs_trend_pct])
Rain anomaly % (maize-weighted) = AVERAGE(National[maize_weighted_main_season_anomaly_pct])

Yield 2022-24 =
    CALCULATE(DIVIDE(SUM(FAO[production_t]), SUM(FAO[area_harvested_ha])), FAO[year] >= 2022)
Ghana gap vs selected % =
    VAR gh = CALCULATE([Yield 2022-24], FAO[entity] = "Ghana")
    RETURN DIVIDE(gh, [Yield 2022-24]) * 100 - 100

Main-season rain (mm) = AVERAGE(Rain[main_season_rain_mm])
Rain vs normal % = AVERAGE(Rain[main_season_anomaly_pct])
```

## 4. Pages

| Page | Visuals |
|---|---|
| **1 Overview** | 4 cards: 2.68 t/ha (2022–24), 2.9× since 1961–63, 11.9× production, +26% vs Africa · Line: Years[Year] × Ghana yield + trend (dashed) |
| **2 Regions** | Slicer: RegionYear[year] · Filled map or Shape map (upload `data/raw/boundaries/ghana_10_regions_pre2018.geojson` as TopoJSON) coloured by Regional yield · Bar chart: Regions × Regional yield, sorted, coloured by Rain[zone] |
| **3 Rainfall** | Scatter: Rain anomaly % (x) × Yield vs trend % (y), Details = Years[Year], with trend line (Analytics pane) · Column chart: Years × Rain vs normal %, slicer on Regions, conditional colours (blue above 0, red below) |
| **4 Yield gap** | Line: Years × Ghana/FAO yield with FAO[entity] as legend, slicer on entity · Bar: FAO[entity] × Yield 2022-24 |
| **5 Findings** | Text box with the 7 findings from `reports/findings.md`, plus sources and limits |

## 5. Style

Use the same colours as the web version: Ghana / south `#257de0`, north `#f47230`, third series `#00b894`, map ramp from `#cce3fd` to `#0e3d7e`, drier `#ec4647` / wetter `#2370cd`. Light grey gridlines, no chart borders, one title per visual that states the finding.

Save as `dashboard/Ghana_Maize_Yield_Explorer.pbix` and export a PDF for the README.
