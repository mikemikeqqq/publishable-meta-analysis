#!/usr/bin/env python3
"""Count analysis memberships from a deidentified UTF-8 CSV.

Each candidate is one effect x analysis x relationship. The analysis_total row
has a blank relationship. Row counts include repeated membership across paths.
All ID counts are distinct within the indicated scope, using only included
rows except for candidate_effects. Clusters reflect the supplied assignments.
No participant N is summed and no statistical independence is inferred.
Use stable text IDs, including leading zeros, and import CSV labels as text.
"""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path


HEADER = "analysis_id,relationship,report_id,study_id,sample_id,effect_id,unit_id,cluster_id,status,reason".split(",")
STATUSES = ("included", "excluded", "pending")
OUTPUT = ["analysis_id", "relationship", "scope", "candidate_rows",
          "included_rows", "excluded_rows", "pending_rows", "candidate_effects",
          "unique_included_effects", "fitted_units", "included_reports",
          "included_studies", "included_samples", "included_clusters"]


def summarize(source):
    reader = csv.reader(source, strict=True)
    if next(reader, None) != HEADER:
        raise ValueError("Expected these headers in order: " + ",".join(HEADER))
    seen, parents, unit_clusters = set(), {}, {}
    groups = defaultdict(list)
    totals = defaultdict(list)
    for row in reader:
        where = f"Line {reader.line_num}"
        if len(row) != len(HEADER):
            raise ValueError(f"{where}: expected {len(HEADER)} fields")
        analysis, path, report, study, sample, effect, unit, cluster, status, reason = row
        if any(not v.strip() for v in row[:6]) or any(v != v.strip() for v in row[:9]):
            raise ValueError(f"{where}: missing identifier or surrounding whitespace")
        if status not in STATUSES:
            raise ValueError(f"{where}: status must be included, excluded or pending")
        if status == "included" and not (unit and cluster):
            raise ValueError(f"{where}: included effects need unit_id and cluster_id")
        if status != "included" and not reason.strip():
            raise ValueError(f"{where}: excluded and pending effects need a reason")
        key = analysis, path, effect
        if key in seen:
            raise ValueError(f"{where}: duplicate analysis, relationship and effect")
        seen.add(key)
        parent = report, study, sample
        if parents.setdefault(effect, parent) != parent:
            raise ValueError(f"{where}: effect_id has conflicting report, study or sample IDs")
        if status == "included" and unit_clusters.setdefault((analysis, unit), cluster) != cluster:
            raise ValueError(f"{where}: fitted unit belongs to multiple clusters in one analysis")
        groups[analysis, path].append(row)
        totals[analysis].append(row)
    if not seen:
        raise ValueError("No candidate memberships")
    for analysis in sorted(totals):
        for _, path in sorted(k for k in groups if k[0] == analysis):
            yield counts(analysis, path, groups[analysis, path])
        yield counts(analysis, "", totals[analysis])


def counts(analysis, path, rows):
    status = Counter(r[8] for r in rows)
    included = [r for r in rows if r[8] == "included"]
    distinct = [len({r[i] for r in included}) for i in (5, 6, 2, 3, 4, 7)]
    return [analysis, path, "relationship" if path else "analysis_total", len(rows),
            *(status[s] for s in STATUSES), len({r[5] for r in rows}), *distinct]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.out.exists() and args.input.samefile(args.out):
            raise ValueError("Choose a different input and output file")
        with args.input.open(encoding="utf-8-sig", newline="") as source:
            result = list(summarize(source))
        with args.out.open("x", encoding="utf-8-sig", newline="") as target:
            writer = csv.writer(target)
            writer.writerow(OUTPUT)
            writer.writerows(result)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
