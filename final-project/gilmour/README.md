# Gilmour — rice

- `build_rice_panel.py` rebuilds the historical panel and separate 2026 extract from authorized monthly CSV extracts.
- `analyze.py` generates coverage figures, compares the quartile baseline with K-means and hierarchical clustering, and writes evaluation and review outputs.

Use Python 3.12 and install `requirements.txt` in a virtual environment. Run from this folder:

```sh
python build_rice_panel.py /authorized/source_extracts /authorized/rice/panel
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python analyze.py /authorized/rice/panel/rice_municipality_month_2016_2025.csv --public /authorized/rice/evidence --controlled /authorized/rice/review
```

The rebuild expects planting and harvest extracts named `planting_YYYY.csv` and `harvest_YYYY.csv` for 2016–2026. Keep all inputs and outputs outside the repository, including aggregate files written by the `--public` argument. Obtain authorization from the data custodian before sharing results.

Run the feature-only comparison with `python seasonal_only.py /authorized/rice/panel/rice_municipality_month_2016_2025.csv /authorized/rice/evidence/scale_only_comparison.csv --features scale`. Omit the flag to run the half-year contrast comparison.
