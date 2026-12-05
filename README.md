# Does Rising Unemployment Come with Weaker Spending?

**Unemployment and Consumer Spending Across U.S. States, 2000–2024**

A data science project for CISC7204 (Data Science and Data Visualization) at the University of Macau.

> **Author note:** This is my team's (Class C, Team 04) final project. My role in the team was **Team Coordinator** — I led the weekly meetings, assigned and tracked tasks, and acted as the single point of contact with the instructor. The analysis and figures below are the team's shared results, reproduced here in my personal portfolio repository.

---

## 1. Research Question

National economic averages can hide large differences between states. This project asks:

> **Is higher unemployment associated with weaker nominal personal consumption expenditure (PCE) growth across U.S. states, and how does the pattern differ by period?**

Two sub-questions guide the analysis:

- Is the relationship **stronger during crises** (the 2008 financial crisis and the 2020 pandemic)?
- Does the relationship **change over time**, and do all states follow the same pattern?

The main sample contains **50 states plus the District of Columbia, 2000–2024: 1,275 state-years**.

## 2. Data Source and Usage Permissions

| File | Provider / measure | Coverage | Permission |
| --- | --- | --- | --- |
| `Table.csv` | BEA SAPCE1: total PCE, million current USD | 1997–2025; 51 study regions | Public domain |
| `州级年度失业率.xlsx` | BLS annual unemployment rates, percent | 1976–2024 state rows | Public domain |
| `SeriesReport-*.xlsx` | BLS LAUS monthly state unemployment, percent | Jan 2000–Aug 2026 | Public domain |
| `DRCCLACBS.csv` | FRED national credit-card delinquency rate, percent | 2000-Q1–2024-Q4 | Public domain |

All sources are **U.S. federal government public-domain data** and may be used and reproduced freely with a citation (BEA, BLS, FRED). No passwords, API keys, personal data, or restricted datasets are included in this repository. See `DATASETS.md` for exact snapshots and source links, and `CODEBOOK.md` for variable definitions.

PCE growth is computed as `100 × (ln PCE_t − ln PCE_(t−1))`, with 1999 PCE supplying the baseline for 2000.

## 3. Methods and Tools

- **Language:** Python 3.12
- **Libraries:** pandas, numpy, scipy, statsmodels, matplotlib, seaborn, openpyxl, nbformat/nbconvert (see `requirements.txt`)
- **Statistics:** Pearson correlation, Spearman rank correlation, pooled OLS regression, within-region and within-year grouped correlations, period (crisis vs. normal) comparisons, and a two-way state/year cluster-robust sensitivity check.
- **Reproducibility:** `reproduce.py` runs every notebook cell in order and regenerates all CSV/JSON tables, 11 PNG figures, and the HTML export; `project_reproduction.ipynb` is the self-contained executed notebook.

## 4. Key Findings and One Limitation

**Key findings**

- Pooled Pearson correlation between unemployment and PCE growth: **−0.4543** (Spearman rho −0.4635), with a pooled OLS slope of **−0.6403** log-growth points per 1 pp higher unemployment, and R² = **0.2063**.
- The negative link holds in **all 51 regions** (51/51 within-region correlations negative).
- The relationship is **strongest during crises**: the 2008 financial crisis shows the strongest correlation (−0.7948), while the 2020 pandemic shows the steepest slope (−2.2598).

**One limitation**

The analysis uses **nominal** (not inflation-adjusted) PCE and **annual** observations, so it does not separate price changes from real spending and can hide short-term shocks and recoveries within a year. Correlations and OLS describe **association only** — they do not prove causation. See `CODEBOOK.md` for further interpretation limits.

## 5. How to Run the Analysis

**Prerequisites:** Python 3.12 (tested). Install dependencies:

```bash
python -m venv .venv
# Windows:  .\.venv\Scripts\python.exe -m pip install -r requirements.txt
# macOS/Linux: .venv/bin/python -m pip install -r requirements.txt
```

**Reproduce everything from the command line (no Jupyter needed):**

```bash
# Windows:  .\.venv\Scripts\python.exe reproduce.py --html
# macOS/Linux: .venv/bin/python reproduce.py --html
```

This runs all code cells, saves outputs, and regenerates the CSVs, 11 figures, and the offline HTML export. Successful execution ends with **"ALL CHECKS PASSED"** and reproduces the key estimates (1,275 rows; 51/25 regions/years; r = −0.4543; slope = −0.6403; R² = 0.2063).

**Interactive Jupyter alternative:**

```bash
python -m jupyterlab
```

Open `project_reproduction.ipynb`, select the Python kernel, then **Restart Kernel and Run All Cells**.

## Repository Structure

```
data-science-project/
├── README.md                     # this file
├── project_reproduction.ipynb    # full executed notebook
├── project_reproduction.html     # offline browser view of the executed notebook
├── reproduce.py                  # command-line reproduction runner
├── requirements.txt              # tested package ranges
├── CODEBOOK.md                   # variable definitions and cleaning rules
├── DATASETS.md                   # data provenance and source links
├── datasets/                     # four raw sources + processed tables
├── figures/                      # 11 regenerated PNG charts
├── results/                      # statistics, correlations, OLS output
└── assets/                       # map geometry (usa_110m.json)
```

---

*Source data: U.S. Bureau of Economic Analysis (BEA); U.S. Bureau of Labor Statistics (BLS); Federal Reserve Economic Data (FRED).*
