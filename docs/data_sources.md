# Data sources and audit

Collected 27 December 2026.

## 1. FAOSTAT – national maize statistics

- **Files:** `data/raw/faostat/faostat_maize_ghana_neighbours.csv`, `faostat_maize_africa_world.csv`, `SOURCE_README.md`
- **Origin:** FAO, FAOSTAT Crops and livestock products (QCL), through the DataHub mirror `github.com/datasets/crop-yields` (FAO release of 31 Dec 2025). DataHub converted kg to tonnes; yields are in **t/ha**.
- **Coverage:** Ghana, Nigeria, Burkina Faso, Côte d'Ivoire, Togo (1961–2024); West Africa, Africa, World.
- **Licence:** CC BY 4.0, with FAO's terms (no implied endorsement, no commercial promotion).
- **Audit notes**
  - Ghana has 64 years (1961–2024). 58 are "official"; 2024 area is "imputed" and production "unofficial", so treat 2024 as provisional.
  - Ghana maize yield rose from about 0.95 t/ha (1961) to about 2.77 t/ha (2024); area went from 237,000 ha to 1.37 million ha.

## 2. MoFA SRID – district maize statistics

- **File:** `data/raw/srid/srid_maize_district_2013_2017.csv` (maize rows only, 1,372 rows)
- **Origin:** Statistics, Research and Information Directorate (SRID), Ministry of Food and Agriculture, published on the Ghana Open Data Initiative: data.gov.gh, dataset "Crop production estimates in major regions in Ghana", file *Crop production Data SRID (2).csv*. Filtered to maize; no values changed.
- **Columns:** REGION, DISTRICT, YEAR, CROP, AREA (Ha), YIELD (Mt/Ha), PRODUCTION (Mt)
- **Coverage:** 10 pre-2018 regions, 2013–2017.
- **Audit notes**
  - **483 exact duplicate rows.** Several region–year blocks (e.g. Ashanti 2014–2015) appear twice. After removing exact duplicates, no district–year appears more than once.
  - **Validated against FAOSTAT.** After de-duplication, national totals match FAOSTAT almost exactly (2013: 1,764,480 t vs 1,764,477 t; 2015: 880,250 ha and 1,691,643 t in both). This confirms the de-duplicated data is correct.
  - District count rises in 2016–2017 (new districts were created), so compare **regions**, not districts, across years.
  - Area × yield = production within 5% for every row. Yields range 0.27–4.08 t/ha.
  - District names have stray spaces; trim before joining.
- **Older files (2006–2011, regional, Excel)** are also on data.gov.gh. Not used yet; could extend the regional series later.

## 3. CHIRPS – rainfall

- **File:** `data/raw/chirps/chirps_monthly_rainfall_by_region_1981_2024.csv` (5,280 rows = 10 regions × 44 years × 12 months; columns region, year, month, rainfall_mm)
- **Origin:** CHIRPS daily rainfall (Climate Hazards Center, UC Santa Barbara), averaged over each region's polygon by NASA–USAID SERVIR ClimateSERV (climateserv.servirglobal.net, dataset type 0 = CHIRPS), requested in 5-year blocks, then summed to monthly totals (mm).
- **Audit notes**
  - Complete: every region–year has 12 months; no gaps.
  - Downloaded twice; both runs gave the same total (527,128.55 mm), so the extraction is reproducible.
  - Long-term average yearly rainfall: Western 1,538 mm, Ashanti 1,340, Central 1,342, Eastern 1,333, Volta 1,283, Brong Ahafo 1,190, Northern 1,079, Upper West 989, Upper East 956, Greater Accra 929 – consistent with Ghana's known wet south-west and drier north and coast.
- **Notes**
  - Region polygons are simplified (about 3 km tolerance) for the API; fine for regional averages.
  - Rainfall seasons differ: the south has major (Apr–Jul) and minor (Sep–Nov) seasons; the north has one season (about May–Oct). Season totals will be built per zone in step 2.
  - Satellite estimates; a Ghana validation study found CHIRPS among the better products, but it does not replace station data.

## 4. Boundaries

- **Files:** `data/raw/boundaries/geoBoundaries-GHA-ADM1_simplified.geojson` (16 regions, original), `ghana_10_regions_pre2018.geojson` (merged)
- **Origin:** geoBoundaries (William & Mary geoLab), gbOpen GHA ADM1, CC BY 4.0.
- **Merge used (2018 split reversed):** Western + Western North → WESTERN; Bono + Bono East + Ahafo → BRONG AHAFO; Northern + Savannah + North East → NORTHERN; Volta + Oti → VOLTA. Names match the SRID REGION column.
