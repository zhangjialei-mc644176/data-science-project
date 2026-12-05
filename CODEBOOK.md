# Codebook — definitions, transformations and outputs

## 1. Main panel: `datasets/processed/state_unemp_pce_panel.csv`

One row is a state-year. Key: `State, Year`; 51 regions × 25 years = 1,275 rows.

| Variable | Type / unit | Definition |
|---|---|---|
| `State` | text | Full U.S. state name or District of Columbia; 51 regions |
| `Year` | integer | 2000–2024 inclusive |
| `Unemp_Rate` | float, percent | Supplied BLS annual average unemployment rate |
| `PCE_Millions` | float, million current USD | BEA nominal total PCE |
| `PCE_Growth` | float, log-growth percentage points | `100 × (ln PCE_t − ln PCE_(t−1))`; approximates percent growth but differs from arithmetic growth |
| `Period` | category | `2008-2009 Crisis` for 2008/2009; `2020-2021 Pandemic` for 2020/2021; `Normal` otherwise |
| `Unemp_Change` | float, percentage points | Current minus prior-year unemployment inside the analysis window; blank for 2000 |

Growth in 2000 uses **1999 BEA PCE** and is nonmissing. The first-year unemployment difference remains missing because the analysis unemployment window starts in 2000. `Normal` is an operational residual label, not a claim that other years had no shocks or recessions. `Residual` exists in memory during modelling and is not part of the exported seven-column master panel.

## 2. Other exported fields

`state_unemployment_panel.csv`: `state` (full name), `year` (integer), `unemp_rate` (arithmetic mean of 12 supplied monthly percentage rates). It is supplementary and does not replace the annual BLS series.

`national_context.csv`: `year`; `mean_unemp` (unweighted mean across 51 regions); `q25` / `q75` (25th/75th percentile across regions); `delinq_rate` (mean of four national quarterly credit-card delinquency percentages); `quarters_available` (must equal four).

`results/monthly_coverage.csv`: `State`, `year`, `months_available` (count of nonmissing monthly rates), `unemp_rate` (mean of available months). It deliberately includes incomplete-year means for **coverage auditing only**; they are not admitted to the complete annual panel.

`correlations_by_state.csv`: `State`, `Corr` (within-region Pearson r over 25 years). `correlations_by_year.csv`: `Year`, `Cross_State_Corr` (across 51 regions in that year). `period_estimates.csv`: period, row count, Pearson r, OLS slope. `unemployment_by_year.csv`: yearly mean, median, min, max and quartiles across states.

## 3. Cleaning and integrity rules

1. Keep exactly the 50 states plus D.C.; exclude national aggregates and substate areas from the main panel.
2. Convert numeric fields explicitly and restrict analysis to 2000–2024.
3. Reshape PCE with a retained 1999 baseline; join annual unemployment and PCE on `State, Year` with one-to-one validation.
4. Verify 1,275 unique keys, 25 rows per region, and no missing unemployment, PCE or growth values.
5. Derive the unemployment difference without zero filling.
6. Parse monthly labels after replacing embedded newlines; exclude state-years with fewer than 12 monthly values. See coverage CSV for the evidence.
7. Use annual BLS rates for both maps and a fixed 0–15% colour scale. The input archive's quarter-labelled maps are replaced by consistent annual maps.

## 4. Statistics

- Pearson r measures pooled linear association; Spearman rho measures rank association. Neither establishes causality.
- Pooled OLS is `PCE_Growth = intercept + slope × Unemp_Rate + residual`. The slope unit is log-growth percentage points per percentage point of unemployment.
- Reproduced estimates: r ≈ −0.4543; rho ≈ −0.4635; intercept ≈ 7.9161; slope ≈ −0.6403; R² ≈ 0.2063. These describe pooled state-year variation, not a pure within-year effect.
- Grouped correlations use either all years within a region or all regions within a year. They are distinct estimands.
- Original row bootstrap: 2,000 resamples, seed 42; percentile intervals. It assumes independent rows and is retained as an **exploratory reproducibility calculation**, not a dependence-robust panel interval.
- Original unrestricted permutations: 5,000 for pooled r; 3,000 for crisis/normal slope difference. Finite p-values are `(exceedances + 1)/(B + 1)`, never zero. State/year dependence and year-defined crisis labels limit these tests' validity.
- Sensitivity: two-way state/year cluster covariance, 51 state clusters and 25 year clusters, t interval with 24 degrees of freedom. Asymptotic/finite-cluster limitations remain. It does not validate the unrestricted permutations or establish a causal effect.

`results/summary_statistics.json` stores full precision, seeds, iteration counts, original exploratory intervals/p-values and the separate clustered sensitivity. `results/ols_summary.txt` is the ordinary pooled OLS printout; its default SEs/p-values are not cluster-robust. Use the JSON for the labelled sensitivity output.

## 5. Figure catalogue

| File in `figures/` | Content / encoding |
|---|---|
| `fig01_unemp_line.png` | 51 small-multiple annual unemployment lines, shared y-scale |
| `fig03_unemp_heatmap.png` | State × year annual unemployment, diverging ramp centred on pooled mean |
| `fig04_unemp_violin.png` | Annual distribution across states, quartile marks, density cut at data bounds |
| `fig07_pce_box.png` | Nominal log-growth distributions by the three operational periods |
| `fig08_scatter_core.png` | 1,275 state-years, unemployment vs nominal log growth, pooled OLS line |
| `fig09_residuals.png` | Pooled-model residual vs unemployment, coloured by period |
| `fig10_corr_by_state.png` | Sorted within-region Pearson r, one steel-blue bar per region |
| `fig11_corr_by_year.png` | Cross-state Pearson r by year, blue negative / orange nonnegative bars |
| `fig12_map_unemp_2010.png` | Annual BLS unemployment by state in 2010, shared 0–15% scale |
| `fig12_map_unemp_2024.png` | Annual BLS unemployment by state in 2024, same scale |
| `fig14_national_delinq.png` | National delinquency vs unweighted state unemployment mean/IQR, single percentage axis |

Figure numbering preserves the original filenames; gaps do **not** indicate required missing figures. Every figure has an interpretation and explicit five-question Cairo Markdown critique in the notebook; both maps share one critique. All visuals regenerate locally; geographic insets are rescaled and low-resolution boundaries are not suitable for land-area comparisons.

## 6. Reproduction

There is one complete analysis notebook. Run it in order or use `python reproduce.py --html`; see `README.md`. Seeded numerical checks reproduce the supplied original estimates. Raw data checksums are unchanged; generated output checksums may change after rerunning with different package versions or renderer metadata.
