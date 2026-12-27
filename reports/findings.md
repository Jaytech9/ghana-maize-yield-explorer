# Findings – Ghana Maize Yield Explorer

Jones Yaw Kwamehene · 27 December 2026 · Analysis in [`notebooks/02_analysis.ipynb`](../notebooks/02_analysis.ipynb); numbers in [`key_numbers.json`](key_numbers.json).

## Headlines

1. **Yields have nearly tripled.** Ghana's average maize yield rose from 0.93 t/ha (1961–63) to 2.68 t/ha (2022–24). Most of the gain came after 2000, at about 2.9% a year.
2. **Production grew about 12-fold since the early 1980s, half from more land and half from better yields.** Area harvested rose 3.5× and yield 3.4×, from 1981–83 to 2022–24.
3. **Where you farm matters.** In 2013–2017, Eastern Region averaged 2.54 t/ha, 2.1× Greater Accra (1.19) and well above the national 1.88. Brong Ahafo and Eastern together grew almost half (47%) of Ghana's maize.
4. **Rainfall shapes good and bad years nationally.** Across 44 seasons (1981–2024), main-season rainfall explains about 17% of the year-to-year swings in yield around the long-term trend (r = 0.41, p = 0.006). Each 10% more rain than normal goes with about 4% more yield than trend. The 1983 drought was the worst year on record (yield 59% below trend). The link holds without 1983 (r = 0.36, p = 0.02).
5. **But rainfall is not the main story.** Over 80% of the variation comes from other things, such as prices, inputs, pests (fall armyworm reached Ghana in 2016), policy (Planting for Food and Jobs from 2017) and data revisions.
6. **Within regions, 2013–2017 shows no clear rainfall signal** (south r = −0.09, north r = 0.03). Five years is too short to separate weather from the steady 4–5% yearly rise in yields, and district estimates may not fully capture weather shocks.
7. **Ghana has moved from below average to above it.** In 2000–02 Ghana's yield was 19% below the African average. In 2022–24 it was 26% above, ahead of Nigeria (+29% gap), Burkina Faso (+61%), Togo (+113%) and just ahead of Côte d'Ivoire (+8%). Caution: FAO marks Ghana's 2022–24 figures as unofficial or imputed.

## Charts

| # | File | Shows |
|---|---|---|
| 1 | `figures/fig1_national_yield_trend.png` | Yield 1961–2024 with curved trend; 1983 drought |
| 2 | `figures/fig2_growth_area_vs_yield.png` | Production, area and yield indexed to 1981–83 |
| 3 | `figures/fig3_regional_yield_ranking.png` | Regional yields 2013–17, north vs south |
| 4 | `figures/fig4_regional_yield_map.png` | Map of regional yields |
| 5 | `figures/fig5_rainfall_vs_yield_national.png` | Rainfall vs yield vs trend, 44 years |
| 6 | `figures/fig6_rainfall_vs_yield_regions.png` | Same, by region 2013–17 |
| 7 | `figures/fig7_yield_gap_neighbours.png` | Ghana vs neighbours and Africa, 2022–24 |

## What this means

- **For farmers and extension:** the gap between the best and worst regions (2.54 vs 1.19–1.51 t/ha) suggests large gains are possible with known practices, before any new technology.
- **For climate risk:** a dry main season costs real yield nationally (about 4% per 10% shortfall), so seasonal forecasts, drought-tolerant varieties and crop insurance are worth targeting at the big maize regions (Brong Ahafo, Eastern, Ashanti, Northern).
- **For MRV and carbon projects:** baseline yields differ two-fold between regions, so project baselines should be regional, not national.

## Limits

- Regional data covers only 2013–2017, using the 10 pre-2018 regions.
- Ghana's 2022–2024 FAOSTAT figures are provisional.
- CHIRPS is a satellite rainfall estimate, averaged over whole regions. It doesn't capture rainfall timing within a season, which also matters for maize.
- Correlation is not causation. Rainfall is one driver among several.
