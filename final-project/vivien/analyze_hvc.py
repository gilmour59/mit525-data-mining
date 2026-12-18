"""Screen crop portfolio feasibility and evaluate reporting patterns."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", type=Path)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("--current-western-visayas", action="store_true", help="Use the five Region VI provinces in both years.")
    args = parser.parse_args()
    out = args.evidence
    out.mkdir(parents=True, exist_ok=True)
    d = pd.read_csv(args.panel, low_memory=False)
    if args.current_western_visayas:
        d = d[d.province.isin({"AKLAN", "ANTIQUE", "CAPIZ", "GUIMARAS", "ILOILO"})].copy()
    place = ["province", "municipality_key"]
    slot = ["year", *place, "month_number"]
    key = slot + ["source_crop_column"]
    assert not d.empty and not d.duplicated(key).any()
    assert set(d.year) == {2024, 2025}
    ambiguous = d.duplicated(slot + ["source_crop"], keep=False)
    d["observed"] = d.production_status.isin(["numeric", "zero"])
    assert d.loc[d.observed, "production_mt"].notna().all()
    assert d.loc[d.observed, "production_mt"].ge(0).all()
    index = d.groupby(slot, as_index=False)["observed"].any()
    tallies = d.groupby(["year", "production_status"]).size().unstack(fill_value=0)
    tallies.to_csv(out/"production_status.csv")
    yearly = index.groupby("year")["observed"].agg(["sum", "size", "mean"])
    yearly.to_csv(out/"reporting_coverage.csv")
    monthly = index.groupby(["year","month_number"])["observed"].agg(["sum","size","mean"])
    monthly.to_csv(out/"monthly_reporting.csv")

    # Names are candidate matches only. No fuzzy matches or unapproved variety sums.
    d.loc[d.source_crop.eq("MANGOSTEEN"), "common_crop_group"] = "MANGOSTEEN"
    eligible = d[~ambiguous & d.mapping_status.isin(
        ["exact", "exact_name_pending_definition", "spelling_standardized"])]
    common = sorted(set(eligible.loc[eligible.year.eq(2024), "common_crop_group"]) &
                    set(eligible.loc[eligible.year.eq(2025), "common_crop_group"]))
    eligible = eligible[eligible.common_crop_group.isin(common)]
    ambiguous_groups = eligible.duplicated(slot + ["common_crop_group"], keep=False)
    eligible = eligible[~ambiguous_groups]
    names = {y:set(map(tuple,g[place].drop_duplicates().to_numpy())) for y,g in index.groupby("year")}
    matched = sorted(names[2024] & names[2025])
    assert matched
    crop_index = pd.MultiIndex.from_tuples(
        [(y,*p,c) for y in (2024,2025) for p in matched for c in common],
        names=["year",*place,"common_crop_group"])
    counts = eligible.groupby(["year", *place,"common_crop_group"])["observed"].sum().reindex(
        crop_index, fill_value=0)
    wide = counts.unstack("year")
    coverage = []
    for n in [1,3,6,9,12]:
        passed = wide.min(axis=1).ge(n)
        per_place = passed.groupby(level=place).sum()
        coverage.append(dict(min_months_each_year=n,candidate_groups=len(common),
                             matched_places=len(matched), any_crop=int(per_place.gt(0).sum()),
                             at_least_3_crops=int(per_place.ge(3).sum()),
                             all_crops=int(per_place.eq(len(common)).sum())))
    gate = pd.DataFrame(coverage)
    gate.to_csv(out/"portfolio_feasibility.csv",index=False)
    wide.groupby(level="common_crop_group").apply(
        lambda g: pd.Series({f"places_at_{n}_months_each_year":g.min(axis=1).ge(n).sum()
                             for n in [1,3,6,9,12]})).to_csv(out/"candidate_crop_coverage.csv")

    # Reporting analysis uses a common 2024/2025 set of source columns by crop group.
    report = eligible.merge(pd.DataFrame(matched,columns=place), on=place)
    report = report.groupby(slot,as_index=False)["observed"].any()
    paired = report.groupby([*place, "month_number"]).year.transform("size").eq(2)
    report = report.loc[paired]
    assert report.groupby("year").size().nunique() == 1
    train = report[report.year.eq(2024)]
    test = report[report.year.eq(2025)].copy()
    province_rate = train.groupby("province")["observed"].mean()
    season = train.groupby(["province","month_number"])["observed"].agg(["sum","size"])
    season["seasonal"] = (season["sum"] + 12*province_rate.reindex(
        season.index.get_level_values("province")).to_numpy())/(season["size"]+12)
    test["baseline"] = test.province.map(province_rate)
    test = test.join(season.seasonal,on=["province","month_number"])
    predictors = ["province", "month_number"]
    x_train = pd.get_dummies(train[predictors], columns=["province"])
    x_test = pd.get_dummies(test[predictors], columns=["province"]).reindex(
        columns=x_train.columns, fill_value=0)
    tree = DecisionTreeClassifier(criterion="gini", max_depth=3,
                                  min_samples_leaf=40, random_state=525)
    tree.fit(x_train, train["observed"])
    (out/"tree_rules.txt").write_text(export_text(tree, feature_names=list(x_train.columns)))
    test["tree"] = tree.predict_proba(x_test)[:, list(tree.classes_).index(True)]
    scores = pd.DataFrame({m:(test[m]-test["observed"].astype(float))**2
                           for m in ("baseline","seasonal","tree")})
    scores.index = pd.MultiIndex.from_frame(test[place])
    rng = np.random.default_rng(525)
    samples = rng.integers(len(matched), size=(2000, len(matched)))
    evaluation = []
    for model in scores:
        error = scores[model]
        paired = (error - scores.baseline).groupby(level=[0,1]).agg(["sum","size"]).to_numpy()
        assert len(paired) == len(matched)
        sampled = paired[samples].sum(axis=1)
        draws = sampled[:,0] / sampled[:,1]
        evaluation.append(dict(model=model, development_slots=len(train), test_slots=len(test),
                               matched_places=len(matched), brier=error.mean(),
                               difference_vs_baseline=error.mean()-scores.baseline.mean(),
                               p025=np.quantile(draws,.025), p975=np.quantile(draws,.975)))
    pd.DataFrame(evaluation).to_csv(out/"reporting_validation.csv",index=False)
    summary = report.groupby(["province","year"])["observed"].agg(["sum","size","mean"])
    summary.to_csv(out/"province_reporting.csv")
    print(yearly, gate, evaluation, sep="\n")
    print("candidate groups:", ", ".join(common), "| ambiguous slots:", int(ambiguous.sum()), "rows")

    plt.rcParams.update({"font.family":"DejaVu Serif","font.size":8,"axes.spines.top":False,
                         "axes.spines.right":False,"pdf.fonttype":42})
    def save(fig,name):
        for ext in ("png","pdf"):
            fig.savefig(out/f"{name}.{ext}",dpi=600)
        plt.close(fig)
    fig, ax = plt.subplots(figsize=(3.5,2.05),layout="constrained")
    for year, marker in [(2024,"o"),(2025,"s")]:
        ax.plot(range(1,13),monthly.loc[year,"mean"]*100,marker=marker,ms=3,label=str(year))
    ax.set(xticks=range(1,13),xticklabels=list("JFMAMJJASOND"),ylim=(0,100),
           ylabel="Slots with numeric entry (%)",xlabel="Calendar month")
    ax.legend(frameon=False,ncols=2)
    save(fig,"fig1_monthly_coverage")
    fig, ax = plt.subplots(figsize=(3.5,1.95),layout="constrained")
    ax.plot(gate.min_months_each_year,gate.any_crop,"o-",label="At least one crop")
    ax.plot(gate.min_months_each_year,gate.at_least_3_crops,"s--",label="At least three crops")
    ax.set(xticks=[1,3,6,9,12],xlabel="Minimum months per crop in each year",
           ylabel="Matched place labels",ylim=(-4,135))
    ax.legend(frameon=False)
    save(fig,"fig2_portfolio_feasibility")

    rates = summary["mean"].unstack("year") * 100
    counts = summary["size"].unstack("year")[2024]
    y = np.arange(len(rates))
    fig, ax = plt.subplots(figsize=(3.5, 2.25), layout="constrained")
    for year, offset, color in [(2024, -.17, "#174b75"), (2025, .17, "#11796f")]:
        ax.barh(y + offset, rates[year], height=.30, label=str(year), color=color)
    ax.set(yticks=y, yticklabels=[f"{name.title()} ({counts[name]})" for name in rates.index],
           xlim=(0,100), xlabel="Paired slots with a numeric entry (%)")
    ax.tick_params(axis="y", labelsize=7)
    ax.invert_yaxis()
    ax.legend(loc="upper center", bbox_to_anchor=(.5,1.17), frameon=False, ncols=2)
    save(fig,"fig3_province_reporting")

    comparison = pd.DataFrame(evaluation).set_index("model").loc[["tree", "seasonal"]]
    fig, ax = plt.subplots(figsize=(3.5, 1.35), layout="constrained")
    y = np.arange(len(comparison))
    difference = comparison.difference_vs_baseline
    ax.axvline(0, color="#52616a", linestyle="--", linewidth=1)
    ax.errorbar(difference, y, xerr=[difference - comparison.p025, comparison.p975 - difference],
                fmt="o", color="#174b75", capsize=3, markersize=4)
    ax.set(yticks=y, yticklabels=["Decision tree", "Month-aware"],
           xlim=(-.009, .017), xticks=[-.005, 0, .005, .010, .015], ylim=(-.45, 1.45),
           xlabel="2025 Brier difference vs. province baseline")
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=.23)
    save(fig, "fig4_brier_scores")


if __name__ == "__main__":
    main()
