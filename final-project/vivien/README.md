# Vivien — high-value crops

- `build_vivien_crop_panel.py` extracts the 2024–2025 municipality-month-crop panel and coverage summaries.
- `audit_vivien_formulas.py` scans the visible tabs of the 2024–2026 workbook snapshots for formula patterns and recorded errors.

- `analyze_hvc.py` runs the final crop portfolio feasibility screen and compares the province baseline, month-aware model, and shallow decision tree.

Use Python 3.12 in a virtual environment. From this folder, run `python -m pip install -r requirements.txt`. Place authorized workbook snapshots in a folder outside the repo as `vivien_hvc_2024.xlsx`, `vivien_hvc_2025.xlsx`, and `vivien_hvc_2026.xlsx`. For extraction, provide a private JSON object mapping year strings to the authorized workbook identifiers. The historical extract needs 2024 and 2025. Include 2026 if the provenance report should also identify it.

```sh
python build_vivien_crop_panel.py /authorized/workbooks /authorized/hvc/extract /authorized/source_ids.json
python audit_vivien_formulas.py /authorized/workbooks /authorized/hvc/audit
```

## Run the final analysis

```sh
python analyze_hvc.py /authorized/hvc/extract/hvc_municipality_month_crop_2024_2025.csv /authorized/hvc/evidence
```

The analysis trains all three reporting models on 2024 and compares their Brier scores on the same matched 2025 slots. It writes coverage and feasibility tables, model scores, fitted tree rules, and four manuscript figures in PNG and PDF. The 2026 workbook remains outside model scoring. Run `python check_later_schema.py /authorized/hvc/extract/hvc_municipality_month_crop_2024_2025.csv /authorized/workbooks/vivien_hvc_2026.xlsx /authorized/hvc/evidence/later_schema_check.csv` to check the frozen historical schema against the later workbook.

Keep source workbooks, workbook identifiers, derived data, generated outputs, and private Drive links outside the public repository.

For the current Western Visayas sensitivity check, run the same command with `--current-western-visayas` and a separate output directory. This keeps the same five provinces in both years.
