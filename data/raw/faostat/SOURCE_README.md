The world grows 3.6 times as much wheat as it did in 1961, on only about 7% more land. Almost all of the increase came from bigger harvests per hectare: 3.6 tonnes now, 1.1 tonnes then. This dataset has the yield, harvested area and production of wheat, rice, maize, soybeans, potatoes, barley and cassava in 197 countries and territories, every year from 1961 to 2024.

Updated annually, after FAO's release around the end of December (see Upkeep).

## What stands out

- **Maize and wheat yields have tripled, and rice is up two and a half times.** An average hectare now gives 5.8 tonnes of maize, 4.8 of rice and 3.6 of wheat.
- **India passed China as the largest rice grower in 2024**, for the first time since the figures begin. It harvested 218 million tonnes, against 209 million in China, Taiwan included. India was already just ahead of mainland China in 2023.
- **China gets five times as much wheat per hectare as in 1970**, 5.9 tonnes against 1.1. It has been ahead of the United States every year since 1982. The US now gets 3.4 tonnes.
- **Soybeans grew by spreading.** The world harvest is nearly 15 times what it was in 1961, from six times the area.
- **Potatoes went the other way.** The harvest is up 44% on 23% less land.

## Data

- `data/summary.csv`: one row per country and crop, with the 2024 figures, the yield over 2022–2024, the yield in 1961, and the country's rank and share of world production. Start here.
- `data/countries.csv`: one row per country, crop and year. You can add these rows up without counting anything twice, but for years before 2012 add `former-states.csv` too, or the USSR and others will be missing.
- `data/world.csv`: world totals by crop and year.
- `data/regions.csv`: continents, the European Union and other groups. They overlap, so pick one `region_type`. It also has "China, total", with Hong Kong, Macao and Taiwan.
- `data/former-states.csv`: the USSR, Yugoslavia, Czechoslovakia and others, which stop when their successors start.

Yields are in tonnes per hectare, harvested area in hectares and production in tonnes. `area_status` and `production_status` say whether a figure is official, an estimate (by the country, FAO or another body), imputed by FAO, external or unofficial.

For animals from the same source, see [livestock numbers](https://datahub.io/core/livestock-numbers).

## Caveats

- **Rice is paddy**, weighed before milling. Milled rice weighs about a third less.
- **Leave out tiny growers when ranking yields.** The highest potato yield here, 75 tonnes, is Kuwait's in 2015, from 790 hectares.
- **Four in ten of the 2024 country figures are not official.** Check the status columns before quoting a small country.
- **One year can mislead.** France got 7.2 tonnes of wheat per hectare in 2023 and 6.0 in 2024. Use the three-year yield to compare countries.
- **1961 was a [famine year in China](https://www.sciencedirect.com/science/article/abs/pii/S0304387820300882).** Its wheat yield doubled by 1970, so counting from 1961 exaggerates the rise.
- **Some jumps may be changes in counting.** Nigeria's cassava area rose by more than half in 2012 and by 40% in 2019, and its yield fell sharply both times. Nigeria has about a third of the world's cassava area, so the world yield fell too.

## Source and licence

Source: FAO. 2025. [FAOSTAT: Crops and livestock products](https://www.fao.org/faostat/en/#data/QCL). Accessed on 23 December 2026. Licence: CC-BY-4.0. ([Method](https://files-faostat.fao.org/production/QCL/QCL_methodology_e.pdf).) The rows we use are in [`archive/`](https://github.com/datasets/crop-yields/tree/main/archive); the full 34 MB file is not kept.

Licence: CC BY 4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) say: "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)". That is "as complemented by" further terms, which rule out suggesting FAO's endorsement and add: "Datasets shall not be used for or in conjunction with the promotion of a commercial enterprise and/or its product(s) or services (s)". DataHub reshaped the figures, turned kilograms into tonnes and worked out the three-year yields, ranks and shares; FAO does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/crop-yields/blob/main/.github/workflows/update.yml) downloads FAO's file on the 14th of January, February, April and September. FAO last updated it on 31 December 2025. The build stops if a column, crop, unit or area changes, a yield doesn't match production divided by area, or the countries don't add up to FAO's world totals. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
