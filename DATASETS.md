# Datasets — supplied snapshots and derived tables

This project uses four public statistical snapshots. The original bytes are preserved under `datasets/`; SHA-256 hashes record their identity. Coverage below is observed from the supplied files, not inferred from a provider's current website.

## Raw sources

| File | Provider / measure | Observed coverage | Role |
|---|---|---|---|
| `Table.csv` | BEA SAPCE1: total personal consumption expenditures, million current USD | 1997–2025; 51 study regions plus national/other source rows | PCE levels; 1999 baseline and 2000–2024 growth |
| `州级年度失业率.xlsx` | BLS annual unemployment rates, percent | State rows 1976–2024; header mentions 2025 but no numeric 2025 rows | Main unemployment basis, restricted to 51 regions and 2000–2024 |
| `SeriesReport-20261019050857_3cedaf.xlsx` | BLS LAUS monthly state unemployment, percent; `LASST...` series | Jan 2000–Aug 2026, with October 2025 missing for all states; 51 regions | Supplementary monthly completeness check and annualised comparison |
| `DRCCLACBS.csv` | FRED / Federal Reserve national delinquency rate on credit-card loans, all commercial banks, percent | 2000-Q1–2024-Q4, 100 quarters | National background only |

Source links supplied by the original project documentation:

- BEA: https://apps.bea.gov/itable/?ReqID=70&step=1
- BLS monthly query: https://data.bls.gov/pdq/SurveyOutputServlet
- BLS annual information: https://www.bls.gov/lau/rdscnp16.htm
- FRED series: https://fred.stlouisfed.org/series/DRCCLACBS

The files have no separately documented retrieval dates. The monthly filename contains a timestamp; it is not treated as verified provenance. These are the exact snapshots provided by the team. Source revisions may produce different values if downloaded again.

### Reading and cleaning

BEA is CSV with three metadata rows; read with `skiprows=3`. Keep the 51 named regions and 1999–2024 before reshaping. Values are numeric nominal totals, without inflation or population adjustment.

The BLS annual workbook has sheet `staadata`; after `skiprows=6, header=None`, columns 1, 2 and 9 contain State, Year and Unemp_Rate. Convert numbers, remove header/blank rows, and exclude substate rows such as Los Angeles County and New York city. Keep only exact study-region names and 2000–2024. No missing main-panel values are imputed.

The monthly workbook has sheet `BLS Data Series`, `skiprows=3`. FIPS codes are characters 5–6 of the `Series ID` (Python slice `[5:7]`). Month labels contain newlines; normalise whitespace before parsing `%b %Y`. Average only complete state-years with **12 nonmissing months**. The supplied 2025 and 2026 rows are excluded. The result is 1,275 rows (51 × 25), not the 1,326 rows claimed by the original documentation. The monthly `LASST` series are seasonally adjusted; do not assume their annual means equal the supplied annual BLS table.

FRED values are numeric; each annual average requires four quarters. National delinquency is never merged as if it were a state-level observation.

## Derived tables (`datasets/processed/`)

| File | Shape / keys | Description |
|---|---|---|
| `state_unemp_pce_panel.csv` | 1,275 rows; unique `State, Year` | Main annual BLS × BEA one-to-one inner join; columns described in `CODEBOOK.md` |
| `state_unemployment_panel.csv` | 1,275 rows; unique `state, year` | Monthly BLS annual means for complete years only; columns `state, year, unemp_rate` |
| `national_context.csv` | 25 rows; key `year` | Unweighted annual state mean and IQR, national annual delinquency and quarterly counts |

`PCE_Growth = 100 × (ln PCE_t − ln PCE_(t−1))`. PCE in **1999** supplies the baseline for 2000; therefore growth is nonmissing in all 1,275 main rows. `Unemp_Change` is calculated inside the 2000–2024 unemployment window; it is missing for the 51 rows in 2000 and nonmissing thereafter. No derived missing value is filled with zero.

Auxiliary outputs under `results/`: source-month coverage counts, annual unemployment summaries, state/year correlations, period estimates, OLS text output and machine-readable summary statistics.

## Geographic support asset

`assets/usa_110m.json`: low-resolution U.S. TopoJSON boundaries distributed by Plotly at https://cdn.plot.ly/usa_110m.json (fetched 2026-11-29 for this reproducibility package). These are contextual map boundaries, not a fifth socioeconomic dataset. Plotly's geographic assets use Natural Earth-derived geometry; source background: https://www.naturalearthdata.com/ . No remote geometry request is needed during execution. D.C. is displayed as a labelled point; AK/HI use insets; map area does not encode population or economic size.

## Interpretation limits

PCE is nominal, total rather than per capita, and annual. State rates are not population-weighted unless explicitly described. The unweighted state mean is not official national unemployment. National bank delinquency cannot support state-specific delinquency conclusions. Correlations and pooled regressions are observational summaries. See the notebook's inference section for limitations of IID row resampling and approximate clustered uncertainty.
