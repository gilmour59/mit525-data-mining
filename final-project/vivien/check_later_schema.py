"""Check whether a later workbook supports the frozen historical reporting target."""
import argparse
from collections import Counter
from pathlib import Path

import openpyxl
import pandas as pd

ACCEPTED = {"exact", "exact_name_pending_definition", "spelling_standardized"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("historical_panel", type=Path)
    parser.add_argument("later_workbook", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()

    # Freeze the historical crop and place rules before inspecting the later file.
    panel = pd.read_csv(args.historical_panel, low_memory=False)
    place_fields = ["province", "municipality_key"]
    slot_fields = ["year", *place_fields, "month_number"]
    duplicates = panel.duplicated(slot_fields + ["source_crop"], keep=False)
    historical = panel.loc[~duplicates & panel.mapping_status.isin(ACCEPTED)].copy()
    historical.loc[historical.source_crop.eq("MANGOSTEEN"), "common_crop_group"] = "MANGOSTEEN"
    year_sets = historical.groupby("year").common_crop_group.agg(set)
    crops = set.intersection(*year_sets)
    place_sets = [set(map(tuple, year[place_fields].drop_duplicates().to_numpy()))
                  for _, year in panel.groupby("year")]
    places = set.intersection(*place_sets)
    province_counts = Counter(province for province, _ in places)

    # Use historically accepted raw labels for the frozen groups.
    labels = historical[historical.common_crop_group.isin(crops)]
    label_groups = labels.groupby("source_crop").common_crop_group.agg(set)
    mapping = {str(label).strip().upper(): next(iter(groups))
               for label, groups in label_groups.items() if len(groups) == 1}
    rows = []
    workbook = openpyxl.load_workbook(args.later_workbook, read_only=True, data_only=True)
    try:
        for province, count in sorted(province_counts.items()):
            sheet = workbook[province] if province in workbook.sheetnames else None
            visible = sheet is not None and sheet.sheet_state == "visible"
            fields = Counter()
            unsplit_fields = Counter()
            if visible:
                sector, crop, measure = list(sheet.iter_rows(min_row=6, max_row=8, values_only=True))
                for col, value in enumerate(crop):
                    group = mapping.get(str(value).strip().upper())
                    if group is None or col + 12 >= len(measure):
                        continue
                    if str(measure[col + 12]).strip().upper() != "VOLUME OF PRODUCTION (MT)":
                        continue
                    fields[group] += 1
                    if str(sector[col]).strip().upper() not in {"COMMERCIAL PRODUCTION", "BACKYARD PRODUCTION"}:
                        unsplit_fields[group] += 1
            rows.append({
                "province": province,
                "frozen_places": count,
                "visible_matching_tab": visible,
                "frozen_crop_groups": len(crops),
                "label_matched_groups": len(fields),
                "groups_with_multiple_columns": sum(n > 1 for n in fields.values()),
                "groups_with_one_unsplit_field": sum(n == 1 and unsplit_fields[group] == 1
                                                     for group, n in fields.items()),
                "schema_gate_pass": visible and all(fields[group] == unsplit_fields[group] == 1 for group in crops),
            })
    finally:
        workbook.close()
    result = pd.DataFrame(rows)
    result.to_csv(args.report, index=False)
    print(result.to_string(index=False))


if __name__ == "__main__":
    main()
