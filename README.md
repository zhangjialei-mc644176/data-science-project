# Does Rising Unemployment Come with Weaker Spending?

**Unemployment and Consumer Spending Across U.S. States, 2000–2024**

A data science project for CISC7204 (Data Science and Data Visualization) at the University of Macau.

---

## 1. Research Question

National economic averages can hide large differences between states. This project asks:

> **Between 2000 and 2024, is there a negative relationship between a U.S. state's unemployment rate and the growth of its personal consumption expenditure (PCE)?**

Two sub-questions guide the analysis:

- Is the relationship **stronger during crises** (the 2008 financial crisis and the 2020 pandemic)?
- Does the relationship **change over time**, and do all states follow the same pattern?

## 2. Data Source and Usage Permissions

| Source | Data | Permission |
| --- | --- | --- |
| U.S. Bureau of Economic Analysis (BEA) | Annual state PCE (current dollars) | Public domain |
| U.S. Bureau of Labor Statistics (BLS), LAUS | Annual and monthly state unemployment | Public domain |
| Federal Reserve Economic Data (FRED) | National credit-card delinquency rate | Public domain |

All three sources are **U.S. federal government public-domain data**. They may be used and reproduced freely, with a citation to the source. No passwords, API keys, personal data, or restricted datasets are included in this repository.

The analysis uses a state-year panel of **51 regions × 25 years = 1,275 complete pairs** (2000–2024). PCE growth is computed as the nominal log growth rate using 1999 PCE as the baseline for the year 2000.

## 3. Methods and Tools

- **Language:** Python
- **Libraries:** pandas, numpy, matplotlib
- **Statistics:** Pearson correlation and ordinary least squares (OLS) slope, computed for (a) the pooled sample, (b) within each region, and (c) crisis vs. non-crisis periods.
- **Visualization:** static figures (this repository) and an interactive Plotly dashboard (the team's Dashboard V2).

## 4. Key Findings and One Limitation

**Key findings**

- Across all 1,275 state-year pairs, the pooled Pearson correlation between unemployment and PCE growth is **−0.4543**, with an OLS slope of **−0.6403 percentage points** of spending growth per 1 pp higher unemployment. Higher unemployment goes together with weaker spending.
- The negative link holds **within every one of the 51 regions** (median −0.5403; strongest in Arizona at −0.660, weakest in North Dakota at −0.275).
- The relationship is **strongest during crises**: the 2008 financial crisis shows the strongest correlation (−0.7948), while the 2020 pandemic shows the steepest slope (−2.2598).

**One limitation**

The analysis uses **nominal** PCE and annual observations, so it does not separate price changes from real spending, and it can hide short-term shocks and recoveries within a year. Correlations also describe association only — they do **not** prove causation.

## 5. How to Run the Analysis

1. Clone the repository and install dependencies:

   ```bash
   git clone <your-repo-url>
   cd data-science-project
   pip install -r requirements.txt
   ```

2. Generate the two figures:

   ```bash
   python generate_figures.py
   ```

   The script reproduces the regional correlation distribution and the annual correlation time series from the recorded analysis values, and saves them to `figures/`.

3. The interactive dashboard (Dashboard V2) is available as a separate `dashboard_v2.html` file in the team's project materials.

## Repository Structure

```
data-science-project/
├── README.md
├── requirements.txt
├── generate_figures.py          # reproduces the two figures
└── figures/
    ├── fig1_regional_correlation_distribution.png
    └── fig2_annual_correlation.png
```

---

*Source data: U.S. Bureau of Economic Analysis; U.S. Bureau of Labor Statistics; Federal Reserve Economic Data (FRED).*
