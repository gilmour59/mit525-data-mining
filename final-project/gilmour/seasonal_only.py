"""Compare clustering methods using only half-year contrasts or only scale features."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import StandardScaler

from analyze import SEED, profiles, silhouette, train, yearly_stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--features", choices=("contrast", "scale"), default="contrast")
    args = parser.parse_args()
    data = pd.read_csv(args.panel, dtype={"geocode": str})
    assert len(data) == 12120 and data.geocode.nunique() == 101
    assert not data.duplicated(["geocode", "year", "month_number"]).any()
    data["half"] = np.where(data.month_number <= 6, 1, 2)
    yearly = yearly_stats(data)
    years = list(range(2016, 2024))
    dev, production, *_ = profiles(yearly, years)
    later, later_production, *_ = profiles(yearly, [2024, 2025])
    matched = dev.index.intersection(later.index)
    assert len(dev) > 6 and len(matched) > 6
    fields = [c for c in dev if c.endswith(f"_{args.features}")]
    original_fields = list(dev.columns[:-1])
    primary, _ = train("K-means", 2, StandardScaler().fit_transform(dev[original_fields]),
                       production.loc[dev.index])
    scaler = StandardScaler().fit(dev[fields])
    x = scaler.transform(dev[fields])
    holdout = scaler.transform(later.loc[matched, fields])
    rng = np.random.default_rng(SEED)
    samples = [profiles(yearly, rng.choice(years, len(years)))[:2] for _ in range(100)]
    rows, two_groups = [], {}
    for method in ("K-means", "Ward", "Average"):
        for k in range(2, 7):
            labels, assign = train(method, k, x, production.loc[dev.index])
            labels = pd.Series(labels, index=dev.index)
            if k == 2:
                two_groups[method] = labels
            stability = []
            for boot, boot_production in samples:
                common = dev.index.intersection(boot.index)
                if len(common) <= k or len(boot) <= k:
                    continue
                boot_x = StandardScaler().fit_transform(boot[fields])
                boot_labels, _ = train(method, k, boot_x, boot_production.loc[boot.index])
                stability.append(adjusted_rand_score(labels.loc[common],
                    pd.Series(boot_labels, index=boot.index).loc[common]))
            holdout_labels = assign(holdout, later_production.loc[matched])
            rows.append(dict(method=method, k=k, development_n=len(dev), matched_n=len(matched),
                             smallest_group=int(labels.value_counts().min()),
                             silhouette=silhouette(x, labels), bootstrap_runs=len(stability),
                             bootstrap_median_ari=np.median(stability),
                             later_ari=adjusted_rand_score(labels.loc[matched], holdout_labels),
                             ari_vs_original_kmeans=adjusted_rand_score(primary, labels)))
    comparison = pd.DataFrame(rows)
    for i, row in comparison.iterrows():
        if row.k == 2:
            comparison.at[i, f"ari_vs_{'seasonal' if args.features == 'contrast' else 'scale'}_kmeans_2"] = adjusted_rand_score(
                two_groups["K-means"], two_groups[row.method])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    comparison.to_csv(args.output, index=False, float_format="%.6f")
    print(comparison.to_string(index=False))


if __name__ == "__main__":
    main()
