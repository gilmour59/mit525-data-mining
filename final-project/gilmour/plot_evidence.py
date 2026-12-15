"""Draw IEEE-sized figures from the rice analysis output tables."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("evidence", type=Path)
p.add_argument("output", type=Path)
args = p.parse_args()
args.output.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8, "axes.spines.top": False,
                     "axes.spines.right": False, "pdf.fonttype": 42})
blue, teal, gray = "#174b75", "#11796f", "#52616a"


def save(fig, name):
    for extension in ("pdf", "png"):
        fig.savefig(args.output / f"{name}.{extension}", dpi=600, facecolor="white")
    plt.close(fig)


coverage = pd.read_csv(args.evidence / "calendar_coverage.csv").set_index("month_number")
assert list(coverage.index) == list(range(1, 13))
fig, ax = plt.subplots(figsize=(3.5, 2.05), layout="constrained")
# Harvested area, production, and yield have identical coverage in the analyzed panel.
harvest_fields = ["harvested_area_ha", "production_mt", "reported_yield_mt_ha"]
assert coverage[harvest_fields].nunique(axis=1).eq(1).all()
ax.plot(coverage.index, coverage.planted_area_ha * 100, "o-", color=blue, ms=3, label="Planted area")
ax.plot(coverage.index, coverage.production_mt * 100, "s--", color=teal, ms=3, label="Harvest area, production, yield")
ax.set(xticks=range(1, 13), xticklabels=list("JFMAMJJASOND"), ylim=(25, 105),
       ylabel="Reported slots (%)", xlabel="Calendar month")
ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.27), fontsize=7, frameon=False)
ax.grid(axis="y", alpha=.22)
save(fig, "fig1_monthly_reporting_coverage")

models = pd.read_csv(args.evidence / "model_comparison.csv").set_index(["method", "k"])
keys = [("Quartile", 4), ("K-means", 2), ("Ward", 2), ("Average", 2)]
m = models.loc[keys]
assert m.development_n.nunique() == m.matched_temporal_n.nunique() == 1
fig, axes = plt.subplots(1, 2, figsize=(3.5, 2.1), sharey=True, layout="constrained")
positions = np.arange(len(m))
for ax, col, title, threshold in zip(axes, ["silhouette", "bootstrap_median_ari"],
        ["Silhouette", "Bootstrap ARI"], [.25, .70]):
    ax.barh(positions, m[col], color=[gray, blue, gray, gray], height=.55)
    ax.axvline(threshold, color="#333333", linestyle=":", linewidth=1)
    ax.set(yticks=positions, yticklabels=["Quartiles", "K-means (2)", "Ward (2)", "Average (2)"],
           xlim=(-.06, 1.02), xticks=[0, .5, 1], title=title)
    ax.grid(axis="x", alpha=.18)
axes[0].invert_yaxis()
save(fig, "fig2_development_model_comparison")

s = pd.read_csv(args.evidence / "sensitivity.csv").set_index("check").loc[
    ["primary", "coverage_2_3", "coverage_3_4", "coverage_4_5"]]
fig, ax = plt.subplots(figsize=(3.5, 2.15), layout="constrained")
positions = np.arange(len(s))
ax.bar(positions, s.temporal_ari, color=[blue, teal, teal, teal], width=.55)
ax.axhline(0, color="#333333", linewidth=.8)
for i, row in enumerate(s.itertuples()):
    ax.annotate(f"{row.temporal_ari:.3f}", (i, row.temporal_ari),
                xytext=(0, 3 if row.temporal_ari >= 0 else -3), textcoords="offset points",
                ha="center", va="bottom" if row.temporal_ari >= 0 else "top", fontsize=7)
ax.set(xticks=positions, xticklabels=[f"{rule}\n(n={n})" for rule, n in
       zip(["50%", "66⅔%", "75%", "80%"], s.matched_n)], ylim=(-.24, .56),
       ylabel="Later-period ARI", xlabel="Coverage rule (matched municipalities)")
ax.grid(axis="y", alpha=.22)
save(fig, "fig3_temporal_coverage_sensitivity")

seasonal_path = args.evidence / "seasonal_only_comparison.csv"
if seasonal_path.is_file():
    seasonal = pd.read_csv(seasonal_path).set_index(["method", "k"])
    methods = ["K-means", "Ward", "Average"]
    values = seasonal.loc[[(method, 2) for method in methods]]
    assert values.matched_n.nunique() == 1
    fig, ax = plt.subplots(figsize=(3.5, 1.5), layout="constrained")
    y = np.arange(3)
    ax.barh(y - .17, values.bootstrap_median_ari, .30, color=blue, label="Bootstrap")
    ax.barh(y + .17, values.later_ari, .30, color=teal, hatch="//", label="2024–2025")
    ax.axvline(.70, color="#333333", linestyle=":", linewidth=1)
    ax.axvline(0, color="#555555", linewidth=.7)
    ax.set(yticks=y, yticklabels=methods, xlim=(-.08, .77), xticks=[0, .2, .4, .7],
           xlabel="Adjusted Rand index")
    ax.invert_yaxis()
    ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.24), ncols=2, frameon=False, fontsize=7)
    save(fig, "fig4_seasonal_only_comparison")
