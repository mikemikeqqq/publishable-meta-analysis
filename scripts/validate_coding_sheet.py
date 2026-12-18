#!/usr/bin/env python3
"""Validate a meta-analysis coding sheet against a reusable schema."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

import pandas as pd


def load_table(path: Path, sheet: str | int | None = None) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix in {".xlsx", ".xlsm", ".xls"}:
        return pd.read_excel(path, sheet_name=sheet if sheet is not None else 0,
                             dtype={"publication_id": str, "study_id": str})
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in {".tsv", ".txt"}:
        return pd.read_csv(path, sep="\t")
    raise ValueError(f"Unsupported input format: {suffix}")


def is_blank(value: Any) -> bool:
    return pd.isna(value) or (isinstance(value, str) and not value.strip())


def check_study_logs(path: Path, effects: pd.DataFrame) -> tuple[list[str], list[str]]:
    """Check the bundled workbook's links. A reader must verify the actual passages."""
    separate = "Check the screening rationale and full-text evidence in the separate screening and eligibility records."
    if path.suffix.lower() not in {".xlsx", ".xlsm", ".xls"}:
        return [], [separate]
    with pd.ExcelFile(path) as book:
        required = {
            "screening": ["PaperID", "Reason", "Screening decision"],
            "eligibility": ["PaperID", "StudyID", "Design", "Notes", "Source location", "Coding status",
                            "Original empirical study", "Full text assessed"],
        }
        if not set(required).intersection(book.sheet_names):
            return [], [separate]
        logs = {}
        for name, fields in required.items():
            if name not in book.sheet_names:
                return [f"Missing linked worksheet `{name}`."], []
            log = book.parse(name, dtype=str, keep_default_na=False)
            missing = [c for c in fields if c not in log.columns]
            if missing:
                return [f"Missing fields on `{name}`: " + ", ".join(missing)], []
            logs[name] = log[fields].apply(lambda col: col.str.strip())

    def documented(series: pd.Series) -> pd.Series:
        return ~series.str.lower().isin({"", "-", "?", "na", "n/a", "nr", "none", "unclear", "pending",
                                        "unknown", "not reported", "待核", "待确认", "不明", "未报告"})

    screened = logs["screening"]
    advanced = screened["Screening decision"].str.lower().isin({"advance", "进入全文获取阶段"})
    # A relevant title can justify retrieval even without an abstract.
    reports = set(screened.loc[advanced & documented(screened["Reason"]), "PaperID"])

    studies = logs["eligibility"]
    ready = studies["Coding status"].str.lower().isin({"ready", "可进入编码"})
    yes = {"1", "yes", "true", "是"}
    original = studies["Original empirical study"].str.lower().isin(yes)
    assessed = studies["Full text assessed"].str.lower().isin(yes)
    located = documented(studies["Notes"]) & documented(studies["Source location"])
    keys = ["PaperID", "StudyID", "Design"]
    unique = ~studies.duplicated(keys[:2], keep=False)
    verified = set(studies.loc[ready & original & assessed & located & unique, keys].itertuples(index=False, name=None))

    errors = []
    for row, (paper, study, design) in enumerate(
        effects[["publication_id", "study_id", "design"]].itertuples(index=False, name=None), start=2
    ):
        if str(paper).strip() not in reports:
            errors.append(f"Row {row} lacks a decision to advance with a recorded screening reason (topic match or empirical clue).")
        if (str(paper).strip(), str(study).strip(), str(design).strip()) not in verified:
            errors.append(f"Row {row} lacks a unique study cleared for coding with matching design and full-text evidence.")
    return errors, []


def md_table(df: pd.DataFrame, max_rows: int = 25) -> str:
    if df.empty:
        return "_None._"
    shown = df.head(max_rows).copy()
    cols = list(shown.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for _, row in shown.iterrows():
        values = []
        for col in cols:
            value = row[col]
            if pd.isna(value):
                text = ""
            else:
                text = str(value).replace("|", "\\|").replace("\n", " ")
            values.append(text)
        lines.append("| " + " | ".join(values) + " |")
    if len(df) > max_rows:
        lines.append(f"\n_Showing {max_rows} of {len(df)} rows._")
    return "\n".join(lines)


def validate(df: pd.DataFrame, schema: dict[str, Any]) -> tuple[list[str], list[str], dict[str, pd.DataFrame], dict[str, Any]]:
    errors: list[str] = []
    warnings: list[str] = []
    details: dict[str, pd.DataFrame] = {}

    df.columns = [str(c).strip() for c in df.columns]
    required = schema.get("required_columns", [])
    missing_cols = [c for c in required if c not in df.columns]
    if missing_cols:
        errors.append("Missing required columns: " + ", ".join(missing_cols))
        return errors, warnings, details, {}

    if df.empty:
        errors.append("The analysis input has headers but contains no effects.")
        return errors, warnings, details, {}

    blank_required_rows = []
    for col in required:
        mask = df[col].map(is_blank)
        if mask.any():
            errors.append(f"Required column `{col}` has {int(mask.sum())} blank value(s).")
            tmp = df.loc[mask, list(dict.fromkeys(c for c in ["publication_id", "sample_id", "effect_id", col] if c in df.columns))].copy()
            tmp.insert(0, "row", tmp.index + 2)
            blank_required_rows.append(tmp)
    if blank_required_rows:
        details["Blank required values"] = pd.concat(blank_required_rows, ignore_index=True)

    if "effect_id" in df.columns:
        dup = df[df["effect_id"].duplicated(keep=False)].sort_values("effect_id")
        if not dup.empty:
            errors.append(f"Duplicate `effect_id` values occur in {dup['effect_id'].nunique()} identifier(s).")
            details["Duplicate effect IDs"] = dup[[c for c in ["effect_id", "publication_id", "sample_id", "predictor", "outcome"] if c in dup.columns]]

    numeric_rules = schema.get("numeric_rules", {})
    for col, rule in numeric_rules.items():
        if col not in df.columns:
            continue
        numeric = pd.to_numeric(df[col], errors="coerce")
        bad_numeric = ~df[col].map(is_blank) & ~numeric.map(lambda v: pd.notna(v) and math.isfinite(v))
        if bad_numeric.any():
            errors.append(f"Column `{col}` contains {int(bad_numeric.sum())} nonnumeric or nonfinite value(s).")
        if "min" in rule:
            bad = numeric.notna() & (numeric < rule["min"])
            if bad.any():
                errors.append(f"Column `{col}` contains {int(bad.sum())} value(s) below {rule['min']}.")
        if "max" in rule:
            bad = numeric.notna() & (numeric > rule["max"])
            if bad.any():
                errors.append(f"Column `{col}` contains {int(bad.sum())} value(s) above {rule['max']}.")
        if rule.get("integer"):
            bad = numeric.notna() & ((numeric % 1).abs() > 1e-12)
            if bad.any():
                errors.append(f"Column `{col}` contains {int(bad.sum())} non-integer value(s).")

    allowed_types = set(schema.get("allowed_effect_size_types", []))
    if "effect_size_type" in df.columns and allowed_types:
        values = df["effect_size_type"].astype(str).str.lower().str.strip()
        invalid = ~values.isin(allowed_types)
        if invalid.any():
            bad_values = sorted(values[invalid].unique().tolist())
            errors.append("Unsupported effect-size type(s): " + ", ".join(bad_values))

    if {"effect_size_type", "effect_size"}.issubset(df.columns):
        types = df["effect_size_type"].astype(str).str.lower().str.strip()
        vals = pd.to_numeric(df["effect_size"], errors="coerce")
        bounded = types.isin({"r", "correlation"})
        bad_r = bounded & vals.notna() & ((vals <= -1) | (vals >= 1))
        if bad_r.any():
            errors.append(f"Correlation field has {int(bad_r.sum())} value(s) at or outside the admissible correlation range. Check whether the metric is mislabeled.")
        bad_or = types.isin({"or", "odds_ratio"}) & (vals <= 0)
        if bad_or.any():
            errors.append(f"Odds ratios must be positive in {int(bad_or.sum())} row(s).")
        is_f = types.eq("f")
        if (is_f & (vals < 0)).any():
            errors.append("F statistics must be nonnegative.")

        def colnum(name: str) -> pd.Series:
            return pd.to_numeric(df.get(name, pd.Series(float("nan"), index=df.index)), errors="coerce")

        if (is_f & ((colnum("df1") != 1) | ~colnum("sign").isin([-1, 1]))).any():
            errors.append("Signed F conversion requires numerator df1 = 1 and explicit sign = -1 or 1.")
        if (is_f & colnum("df_error").isna() & colnum("df").isna()).any():
            errors.append("Supply denominator df_error for each F conversion.")
        if (types.eq("t") & colnum("df").isna()).any():
            errors.append("Supply df for each t conversion.")
        group_metric = types.isin({"d", "g", "or", "odds_ratio", "lnor", "log_odds_ratio"})
        if (group_metric & (colnum("n1").isna() | colnum("n2").isna())).any():
            warnings.append("Group sizes are missing for some effects. Check the requirements of the chosen conversion.")
        if ((bounded | types.isin({"fisher_z", "z"})) & (colnum("n") <= 3)).any():
            warnings.append("The simple Fisher variance 1/(n - 3) is undefined at n ≤ 3. Check the variance method.")
        if types.eq("z").any():
            warnings.append("Verify that z denotes a Fisher-transformed correlation, not a test statistic.")

    for col in schema.get("reliability_columns", []):
        if col in df.columns:
            vals = pd.to_numeric(df[col], errors="coerce")
            bad = ~df[col].map(is_blank) & (vals.isna() | (vals <= 0) | (vals > 1))
            if bad.any():
                errors.append(f"Reliability column `{col}` has {int(bad.sum())} value(s) outside (0, 1].")
            missing_rate = float(vals.isna().mean())
            if missing_rate > schema.get("reliability_missing_warning", 0.30):
                warnings.append(f"Reliability column `{col}` is missing for {missing_rate:.1%} of rows; review applicability and missing-value rules before any correction.")

    for col in schema.get("dummy_columns", []):
        if col in df.columns:
            vals = pd.to_numeric(df[col], errors="coerce")
            bad = ~df[col].map(is_blank) & ~vals.isin([0, 1])
            if bad.any():
                errors.append(f"Dummy moderator `{col}` has {int(bad.sum())} value(s) other than 0 or 1.")

    strict = set(schema.get("strict_categories", []))
    for col, allowed in schema.get("categorical_values", {}).items():
        if col in df.columns:
            normalized = df[col].dropna().astype(str).str.strip()
            bad = ~normalized.isin(allowed)
            if bad.any():
                issues = errors if col in strict else warnings
                issues.append(f"Column `{col}` contains unrecognized value(s): {', '.join(sorted(normalized[bad].unique()))}")

    provenance_cols = [c for c in schema.get("provenance_columns", []) if c in df.columns]
    if provenance_cols:
        all_blank = df[provenance_cols].apply(lambda row: all(is_blank(v) for v in row), axis=1)
        if all_blank.any():
            warnings.append(f"{int(all_blank.sum())} row(s) lack page, table, figure, or source-location provenance.")

    relationship_cols = [c for c in ["sample_id", "predictor", "outcome", "timepoint", "subgroup"] if c in df.columns]
    if {"sample_id", "predictor", "outcome"}.issubset(df.columns):
        counts = df.groupby(relationship_cols, dropna=False).size().reset_index(name="effects_in_cluster")
        repeated = counts[counts["effects_in_cluster"] > 1].sort_values("effects_in_cluster", ascending=False)
        if not repeated.empty:
            warnings.append(f"{len(repeated)} within-sample relationship cluster(s) contain multiple effects. Specify aggregation, multilevel, multivariate, or robust-variance handling.")
            details["Dependent-effect clusters"] = repeated

    if {"publication_id", "sample_id"}.issubset(df.columns):
        sample_to_publications = df.groupby("sample_id")["publication_id"].nunique()
        overlap = sample_to_publications[sample_to_publications > 1]
        if not overlap.empty:
            warnings.append(f"{len(overlap)} sample ID(s) occur across multiple publication IDs. Confirm that these intentionally identify overlapping reports.")

    missingness = pd.DataFrame({
        "column": df.columns,
        "missing_n": [int(df[c].isna().sum() + df[c].astype(str).str.strip().eq("").sum()) for c in df.columns],
    })
    missingness["missing_pct"] = missingness["missing_n"] / max(len(df), 1)
    details["Missingness"] = missingness.sort_values(["missing_pct", "column"], ascending=[False, True])

    summary = {
        "rows": len(df),
        "publications": int(df["publication_id"].nunique()) if "publication_id" in df.columns else None,
        "distinct_sample_ids": int(df["sample_id"].nunique()) if "sample_id" in df.columns else None,
        "effect_ids": int(df["effect_id"].nunique()) if "effect_id" in df.columns else None,
        "relationships": int(df[[c for c in ["predictor", "outcome"] if c in df.columns]].drop_duplicates().shape[0]) if {"predictor", "outcome"}.issubset(df.columns) else None,
    }
    return errors, warnings, details, summary


def build_report(path: Path, errors: list[str], warnings: list[str], details: dict[str, pd.DataFrame], summary: dict[str, Any]) -> str:
    lines = [f"# Coding-Sheet Audit: {path.name}", ""]
    status = "FAIL" if errors else ("PASS WITH WARNINGS" if warnings else "PASS")
    lines += [f"**Status:** {status}", ""]
    if summary:
        lines += ["## Dataset summary", ""]
        for key, value in summary.items():
            if value is not None:
                lines.append(f"- **{key.replace('_', ' ').title()}:** {value}")
        lines.append("")
    lines += ["## Critical errors", ""]
    lines += [f"- {x}" for x in errors] if errors else ["_None._"]
    lines += ["", "## Warnings", ""]
    lines += [f"- {x}" for x in warnings] if warnings else ["_None._"]
    for title, table in details.items():
        lines += ["", f"## {title}", "", md_table(table)]
    lines += ["", "## Required action", ""]
    if errors:
        lines.append("Correct all critical errors before analysis. Preserve the original extraction file and document every correction in an adjudication or derivation log.")
    elif warnings:
        lines.append("Resolve or explicitly justify each warning in the analysis plan before estimating focal models.")
    else:
        lines.append("The structural checks passed. Continue with conceptual, source-provenance, and statistical review. This validator cannot determine whether coding decisions are theoretically correct.")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Coding sheet (.xlsx, .csv, or .tsv)")
    parser.add_argument("--schema", type=Path, required=True, help="JSON validation schema")
    parser.add_argument("--sheet", help="Excel sheet name; defaults to first sheet")
    parser.add_argument("--out", type=Path, default=Path("coding-audit.md"), help="Markdown report path")
    args = parser.parse_args()

    try:
        if args.out.resolve() in (args.input.resolve(), args.schema.resolve()):
            raise ValueError("Choose a separate report path.")
        schema = json.loads(args.schema.read_text(encoding="utf-8"))
        df = load_table(args.input, args.sheet)
        errors, warnings, details, summary = validate(df, schema)
        if schema.get("check_study_logs") and not errors:
            log_errors, log_warnings = check_study_logs(args.input, df)
            errors.extend(log_errors)
            warnings.extend(log_warnings)
        report = build_report(args.input, errors, warnings, details, summary)
        args.out.write_text(report, encoding="utf-8")
        status = "FAIL" if errors else ("PASS WITH WARNINGS" if warnings else "PASS")
        print(f"Wrote {args.out} ({status})")
        return 2 if errors else 0
    except Exception as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
