"""
Generate two visualizations for the data-science-project repository.

Project: Does Rising Unemployment Come with Weaker Spending?
         Unemployment and Consumer Spending Across U.S. States, 2000-2024

Figure 1: Distribution of within-region Pearson correlations (51 regions).
Figure 2: Annual cross-state Pearson correlation, 2000-2024.

Data values are taken from the team's final analysis (Notebook results).
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Academic blue color scheme (consistent with the team's deck)
BLUE = "#334EAC"
LIGHT_BLUE = "#7B8FD4"
ACCENT = "#081F5C"

# ----------------------------------------------------------------------
# Figure 1: Distribution of within-region Pearson correlations
# ----------------------------------------------------------------------
bins = ["-0.7 to -0.6", "-0.6 to -0.5", "-0.5 to -0.4", "-0.4 to -0.3", "-0.3 to -0.2"]
counts = [9, 26, 10, 5, 1]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(bins, counts, color=BLUE, edgecolor="white", width=0.6)

# Value labels on top of bars
for bar, c in zip(bars, counts):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
            str(c), ha="center", va="bottom", fontsize=11, color=ACCENT, fontweight="bold")

ax.set_xlabel("Within-region Pearson correlation (bin)", fontsize=11)
ax.set_ylabel("Number of regions", fontsize=11)
ax.set_title("All 51 regions show negative correlations over time", fontsize=13, fontweight="bold", color=ACCENT, pad=12)
ax.set_ylim(0, 30)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.tick_params(axis="x", labelsize=9)
ax.tick_params(axis="y", labelsize=10)
ax.grid(axis="y", linestyle="--", alpha=0.3)

fig.tight_layout()
fig.savefig("figures/fig1_regional_correlation_distribution.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ----------------------------------------------------------------------
# Figure 2: Annual cross-state Pearson correlation, 2000-2024
# ----------------------------------------------------------------------
years = list(range(2000, 2025))  # 2000 to 2024 (25 years)
annual_r = [
    -0.189561, -0.344110, -0.027814, -0.459076, -0.305483,
    -0.375580, -0.476493, -0.423000, -0.505535, -0.544509,
    -0.356631, -0.458335, -0.398588, -0.150421, -0.090265,
    0.159846, -0.063173, -0.135503, -0.057106, -0.251164,
    -0.442511, -0.002526, -0.048474, 0.119593, 0.122953,
]

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(years, annual_r, color=BLUE, marker="o", markersize=5, linewidth=2)

# Highlight the zero line
ax.axhline(0, color="#999999", linestyle="--", linewidth=1, alpha=0.7)

# Highlight the strongest negative year (2009)
ax.scatter([2009], [-0.544509], color="#C0392B", s=80, zorder=5)
ax.annotate("2009: strongest negative\ncorrelation (-0.545)",
            xy=(2009, -0.544509), xytext=(2003, -0.62),
            fontsize=9, color="#C0392B",
            arrowprops=dict(arrowstyle="->", color="#C0392B", lw=1))

ax.set_xlabel("Year", fontsize=11)
ax.set_ylabel("Annual Pearson r (across 51 regions)", fontsize=11)
ax.set_title("Cross-state correlations varied by year (2000-2024)", fontsize=13, fontweight="bold", color=ACCENT, pad=12)
ax.set_xticks(years[::2])
ax.tick_params(axis="x", labelsize=9, rotation=45)
ax.tick_params(axis="y", labelsize=10)
ax.set_ylim(-0.7, 0.3)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", linestyle="--", alpha=0.3)

fig.tight_layout()
fig.savefig("figures/fig2_annual_correlation.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("Done. Two figures saved to figures/")
print("  figures/fig1_regional_correlation_distribution.png")
print("  figures/fig2_annual_correlation.png")
