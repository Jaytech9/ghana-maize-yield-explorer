# Ghana Maize Yield Explorer

How has maize yield in Ghana changed, where is it highest and lowest, and how much does rainfall explain it?

A data portfolio project by **Jones Yaw Kwamehene**, Agri-Climate Data Analyst.

> **[▶ Open the live dashboard](https://jaytech9.github.io/ghana-maize-yield-explorer/dashboard/)** · [Power BI report](powerbi/README.md) · [Findings](reports/findings.md) · [Data sources](docs/data_sources.md)

## Key findings

- Maize yield nearly **tripled**, from 0.93 t/ha (1961–63) to 2.68 t/ha (2022–24).
- Production grew about **12×** since the early 1980s, **half from more land and half from better yields**.
- **Eastern Region** gets 2.54 t/ha, **2.1×** Greater Accra (2013–17).
- Main-season **rainfall explains about 17%** of good and bad years (r = 0.41, 1981–2024); the 1983 drought cut yield 59% below trend.
- Ghana went from **19% below** the African average yield (2000–02) to **26% above** (2022–24, provisional).

![Ghana maize yield trend](reports/figures/fig1_national_yield_trend.png)

## Dashboard

**Live:** https://jaytech9.github.io/ghana-maize-yield-explorer/dashboard/ – or open `dashboard/index.html` in any browser: five pages (Overview, Regions, Rainfall, Yield gap, Findings) with hover tooltips, year and region filters, data tables and dark mode. It is one self-contained file with no internet needed, so it can be hosted free on GitHub Pages.

![Dashboard – regions page](reports/figures/dashboard_preview.png)

## Power BI report

The same data as a three-page Power BI report (Overview, Regions, Rainfall) with a custom theme, 14 DAX measures and a rainfall-zone filter. Details, data model and rebuild steps: [`powerbi/`](powerbi/README.md).

![Power BI report – overview](powerbi/screenshots/01_overview.png)

## Questions

1. How has Ghana's maize yield changed since 1961, and did growth come from more land or better yields?
2. Which regions get the highest and lowest yields (2013–2017, district level)?
3. How much does seasonal rainfall explain yield changes, and which regions are most rain-sensitive?
4. How big is the yield gap between Ghana, its neighbours and the African average?

## Data

| Source | What | Coverage | File |
|---|---|---|---|
| FAOSTAT (via DataHub mirror) | National maize yield, area, production | Ghana, Nigeria, Burkina Faso, Côte d'Ivoire, Togo, West Africa, Africa, World · 1961–2024 | `data/raw/faostat/` |
| MoFA SRID (data.gov.gh) | District maize area, yield, production | 10 regions (pre-2018), ~170–216 districts · 2013–2017 | `data/raw/srid/` |
| CHIRPS (via SERVIR ClimateSERV) | Daily rainfall averaged over each region, summed to months | 10 regions · 1981–2024 | `data/raw/chirps/` |
| geoBoundaries | Region boundaries (16 regions, merged to the 10 pre-2018 regions) | Ghana | `data/raw/boundaries/` |

Full details, licences and known issues: [`docs/data_sources.md`](docs/data_sources.md).

## Folder structure

```
Ghana-Maize-Yield-Explorer/
├── data/
│   ├── raw/          original downloads – never edited
│   └── processed/    cleaned, merged tables used by the dashboard
├── notebooks/        Python (Pandas) cleaning and analysis, numbered in order
├── dashboard/        web dashboard and Power BI build guide
├── powerbi/          Power BI report: data model, DAX measures, theme, screenshots
├── reports/figures/  charts used in the write-up
└── docs/             data sources, method, data audit
```

## Plan

1. **Collect data** – FAOSTAT, SRID, CHIRPS, boundaries ✅ done
2. **Clean and merge** – remove duplicates, season rainfall, region–year and national–year tables ✅ done ([notebook](notebooks/01_clean_and_merge.ipynb), [data dictionary](docs/data_dictionary.md))
3. **Analyse** – long-term trend, regional ranking, rainfall vs yield, yield gap ✅ done ([notebook](notebooks/02_analysis.ipynb), [findings](reports/findings.md))
4. **Dashboard** – interactive web dashboard ([`dashboard/index.html`](dashboard/index.html)) plus a [Power BI report](powerbi/README.md) and [build guide](dashboard/POWER_BI_GUIDE.md) ✅ done
5. **Publish** – GitHub repo and live dashboard on GitHub Pages ✅ done

## Tools

Python (Pandas), Power BI, QGIS/GeoJSON, Git/GitHub.

## Run it yourself

```bash
pip install -r requirements.txt
cd notebooks
jupyter nbconvert --to notebook --execute --inplace 01_clean_and_merge.ipynb 02_analysis.ipynb
```

## Licence and credit

Data © their providers (FAO – CC BY 4.0; Ghana MoFA SRID via Ghana Open Data Initiative; CHIRPS – Climate Hazards Center, UC Santa Barbara; geoBoundaries – CC BY 4.0). FAO does not endorse this project.
