# Power BI report – Ghana Maize Yield Explorer

A three-page Power BI report built on the same cleaned data as the web dashboard. It is published in the Power BI service; this folder holds everything needed to rebuild it.

![Overview page](screenshots/01_overview.png)

## Pages

| Page | What it shows |
|---|---|
| **Overview** | Average yield 2022–24 (2.68 t/ha), growth since 1981–83 (3.4×), production 2024 (3.79 million t), share of yield swings explained by rain (17%). Yield vs its long-run trend, 1961–2024, and Ghana vs its neighbours. |
| **Regions** | Rainfall-zone filter, yield / production / area cards, average yield by region, share of national production, and yield by zone, 2013–17. |
| **Rainfall** | One point per year: main-season rain anomaly vs yield vs trend, with a trend line (R² ≈ 17%), and rainfall vs normal for 1981–2024. |

![Regions page](screenshots/02_regions.png)
![Rainfall page](screenshots/03_rainfall.png)

## Data model

Six tables loaded from [`data/Ghana_Maize_PowerBI.xlsx`](data/Ghana_Maize_PowerBI.xlsx), built from `data/processed/`:

| Table | Grain | Rows |
|---|---|---|
| National | year, 1961–2024 | 64 |
| Regions | region × year, 2013–17 | 50 |
| RegionSummary | region | 10 |
| Rainfall | region × year, 1981–2024 | 440 |
| Peers | country or region, 2022–24 average | 7 |
| Districts | district × year, 2013–17 | 889 |

Relationships: `Regions`, `Rainfall` and `Districts` link to `RegionSummary` on **Region** and to `National` on **Year** (many-to-one).

The 14 DAX measures are in [`model/measures.tmdl`](model/measures.tmdl). The rain R² is calculated in DAX from the year-level correlation, so it updates if the data changes:

```dax
Rain explains yield swings =
VAR T = FILTER(ALL(National), NOT ISBLANK(National[Rain anomaly (%)]) && NOT ISBLANK(National[Yield vs trend (%)]))
VAR mx = AVERAGEX(T, National[Rain anomaly (%)])
VAR my = AVERAGEX(T, National[Yield vs trend (%)])
VAR cov = SUMX(T, (National[Rain anomaly (%)] - mx) * (National[Yield vs trend (%)] - my))
VAR vx = SUMX(T, (National[Rain anomaly (%)] - mx) ^ 2)
VAR vy = SUMX(T, (National[Yield vs trend (%)] - my) ^ 2)
RETURN DIVIDE(cov * cov, vx * vy)
```

All headline values were checked against the Python analysis (`reports/key_numbers.json`): 2.68, 0.79, 3.4×, 3.79, 17% and 1.88 t/ha match.

## Theme

[`GhanaMaize_theme.json`](GhanaMaize_theme.json): deep green (yield), maize gold (production), rain blue (rainfall), on a soft green-grey page. The six data colours were checked for colour-blind separation. Import it in Power BI Desktop under **View → Themes → Browse for themes**.

## Files

```
powerbi/
├── data/Ghana_Maize_PowerBI.xlsx     model source (6 Excel tables)
├── model/measures.tmdl               DAX measures (TMDL script)
├── report/                           report definition (report.json, definition.pbir, theme)
├── scripts/build_report.py           generates report.json from code
├── screenshots/                      page images
└── GhanaMaize_theme.json             report theme
```

## Rebuild it

1. **Model:** in Power BI Desktop (or the Power BI service, *Create → Excel*), load the six tables from `data/Ghana_Maize_PowerBI.xlsx` and create the relationships above.
2. **Measures:** open the **TMDL view**, paste `model/measures.tmdl` and click **Apply**.
3. **Report:** either rebuild the pages by hand using the screenshots, or set your semantic model ID in `scripts/build_report.py`, run it, and publish `report/` with the Fabric REST API (*Create Report* with a definition).

The step-by-step manual build is in [`../dashboard/POWER_BI_GUIDE.md`](../dashboard/POWER_BI_GUIDE.md).
