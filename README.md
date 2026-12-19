Deaths in France reached a post-war high in 2022, when 675,000 people died, more even than in the Covid year of 2020 (669,000). In metropolitan France deaths have climbed from about 500,000 a year around 1960 to about 630,000 in 2024 and 2025. This dataset gives the number of deaths in France by month since 1946, from INSEE's civil registration records.

## What stands out

- **Infant deaths have fallen 26-fold**: 60,700 babies died before their first birthday in metropolitan France in 1946, against 2,300 in 2025.
- **Winter is the deadly season**: the worst months on record are winters, led by January 1949 (88,000 deaths in metropolitan France). January 2025 was the deadliest month since 1969.
- **The August 2003 heatwave stands out**: 57,500 people died in France that month, against about 41,000 in August 2002 and 40,000 in August 2004.

## Data

- `data/deaths-monthly.csv`: one row per month from January 1946: deaths in metropolitan France, deaths in the whole of France including the overseas departments (from 1994), and deaths of infants under one year for each.
- `data/deaths-annual.csv`: the same by year; whole-France totals start in 1957 (infant deaths in 1994).

Counts are deaths recorded in civil registration, as compiled by INSEE. Before 1994 the whole-France figures are yearly only, and whole-France infant deaths start in 1994; whole France excludes Mayotte before 2014. The latest years may still be provisional and revised. Population growth matters when comparing: France had about 40 million people in 1946 and about 69 million in 2025, so a rise in the number of deaths does not mean a rise in the death rate.

## Source and licence

INSEE (Institut national de la statistique et des études économiques), [monthly deaths since 1946](https://www.insee.fr/fr/statistiques/fichier/9053719/T79MDEC.csv) (kept in `archive/`), from civil registration statistics. INSEE data may be reused freely with acknowledgement of the source ("Source : Insee") under the Etalab [Licence Ouverte / Open Licence 2.0](https://www.insee.fr/fr/information/2008466), which is compatible with CC BY 4.0; this package is labelled CC BY 4.0. Please credit INSEE.

## Upkeep

Frozen snapshot of INSEE's series to December 2025, built on 19 December 2026. INSEE publishes the series under a new address each year; adding a year means saving the new file in `archive/` and running `python3 scripts/build.py`.
