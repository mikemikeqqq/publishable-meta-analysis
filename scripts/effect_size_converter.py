#!/usr/bin/env python3
"""Convert common study statistics to correlations and Fisher's z values."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

import pandas as pd


class ConversionError(ValueError):
    pass


def require(value: Any, name: str) -> float:
    if value is None or (isinstance(value, float) and math.isnan(value)):
        raise ConversionError(f"`{name}` is required for this conversion")
    number = float(value)
    if not math.isfinite(number):
        raise ConversionError(f"`{name}` must be finite")
    return number


def convert_to_r(kind: str, value: float, *, n: float | None = None, df: float | None = None,
                 df_error: float | None = None, df1: float | None = None, n1: float | None = None,
                 n2: float | None = None, sign: float | None = None) -> tuple[float, str]:
    kind = kind.lower().strip()
    value = require(value, "value")
    if kind in {"d", "g", "or", "odds_ratio", "lnor", "log_odds_ratio"}:
        for key, size in (("n1", n1), ("n2", n2)):
            number = require(size, key)
            if not number.is_integer() or number <= 0:
                raise ConversionError(f"{key} must be a positive whole number")

    if kind in {"r", "correlation"}:
        r = value
        note = "Directly reported correlation."
    elif kind in {"fisher_z", "z"}:
        r = math.tanh(value)
        note = "Back-transformed from Fisher's z."
    elif kind == "t":
        dff = require(df, "df")
        if dff <= 0:
            raise ConversionError("df must be positive")
        r = value / math.sqrt(value * value + dff)
        note = "Converted from t using r=t/sqrt(t^2+df)."
    elif kind == "f":
        if require(df1, "df1") != 1.0:
            raise ConversionError("F-to-r conversion is implemented only for numerator df=1")
        dfe = require(df_error if df_error is not None else df, "df_error")
        direction = require(sign, "sign")
        if direction not in (-1, 1) or dfe <= 0:
            raise ConversionError("F conversion needs a sign of -1 or 1 and positive error df")
        if value < 0:
            raise ConversionError("F must be nonnegative")
        r = direction * math.sqrt(value / (value + dfe))
        note = "Converted from F with numerator df=1; sign supplied separately."
    elif kind in {"d", "g"}:
        nn1 = require(n1, "n1")
        nn2 = require(n2, "n2")
        a = ((nn1 + nn2) ** 2) / (nn1 * nn2)
        r = value / math.sqrt(value * value + a)
        note = f"Approximated from {kind} using group sizes."
        if kind == "g":
            note += " Treating g as d ignores the small-sample adjustment."
    elif kind in {"or", "odds_ratio"}:
        if value <= 0:
            raise ConversionError("Odds ratio must be positive")
        nn1 = require(n1, "n1")
        nn2 = require(n2, "n2")
        d = math.log(value) * math.sqrt(3.0) / math.pi
        a = ((nn1 + nn2) ** 2) / (nn1 * nn2)
        r = d / math.sqrt(d * d + a)
        note = "Approximated OR→d→r; use sensitivity analysis when consequential."
    elif kind in {"lnor", "log_odds_ratio"}:
        nn1 = require(n1, "n1")
        nn2 = require(n2, "n2")
        d = value * math.sqrt(3.0) / math.pi
        a = ((nn1 + nn2) ** 2) / (nn1 * nn2)
        r = d / math.sqrt(d * d + a)
        note = "Approximated log(OR)→d→r; use sensitivity analysis when consequential."
    else:
        raise ConversionError(f"Unsupported effect-size type: {kind}")

    if not -1 < r < 1:
        raise ConversionError(f"Converted r={r} is outside (-1, 1); verify metric and inputs")
    return r, note


def derive(kind: str, value: float, **kwargs: Any) -> dict[str, Any]:
    alpha_x = kwargs.get("alpha_x")
    alpha_y = kwargs.get("alpha_y")
    conversion_kwargs = {k: v for k, v in kwargs.items() if k not in {"alpha_x", "alpha_y"}}
    r_raw, note = convert_to_r(kind, value, **conversion_kwargs)
    r_corrected = None
    correction_note = ""
    if alpha_x is not None or alpha_y is not None:
        ax = require(alpha_x, "alpha_x")
        ay = require(alpha_y, "alpha_y")
        if not (0 < ax <= 1 and 0 < ay <= 1):
            raise ConversionError("Reliabilities must lie in (0, 1]")
        r_corrected = r_raw / math.sqrt(ax * ay)
        correction_note = "Reliability correction applied; preserve uncapped value for audit."

    analysis_r = r_corrected if r_corrected is not None else r_raw
    admissible = abs(analysis_r) < 1
    fisher_z = math.atanh(analysis_r) if admissible else None
    n = kwargs.get("n")
    vi_z = None
    variance_note = "Supply a variance appropriate for this conversion, design and correction."
    if n is not None:
        nn = require(n, "n")
        if nn <= 0 or not nn.is_integer():
            raise ConversionError("n must be a positive whole number")
        if r_corrected is None and kind.strip().lower() in {"r", "correlation", "z", "fisher_z"}:
            if nn <= 3:
                raise ConversionError("n must exceed 3 for Var(Fisher z)=1/(n-3)")
            vi_z = 1.0 / (nn - 3.0)
            variance_note = "Assumes a simple Pearson r with independent observations."
    if not admissible:
        correction_note += " Inadmissible corrected r. Withheld analysis fields pending review."

    return {
        "r_raw": r_raw,
        "r_corrected": r_corrected,
        "r_for_analysis": analysis_r if admissible else None,
        "fisher_z": fisher_z,
        "vi_z": vi_z,
        "conversion_note": note,
        "correction_note": correction_note,
        "variance_note": variance_note,
        "was_capped_for_fisher_z": False,
        "requires_review": not admissible or vi_z is None,
    }


def convert_batch(input_path: Path, output_path: Path) -> int:
    if input_path.resolve() == output_path.resolve():
        raise ConversionError("Choose a new output path to preserve the source file")
    df = pd.read_csv(input_path) if input_path.suffix.lower() == ".csv" else pd.read_excel(input_path)
    required = {"effect_size_type", "effect_size"}
    missing = required - set(df.columns)
    if missing:
        raise ConversionError("Batch file is missing: " + ", ".join(sorted(missing)))

    if df.empty:
        raise ConversionError("Batch input contains no effects")
    rows = []
    for idx, row in df.iterrows():
        kwargs = {k: row.get(k) for k in ["n", "df", "df_error", "df1", "n1", "n2", "sign", "alpha_x", "alpha_y"]}
        kwargs = {k: (None if pd.isna(v) else v) for k, v in kwargs.items()}
        try:
            result = derive(str(row["effect_size_type"]), float(row["effect_size"]), **kwargs)
            result["conversion_error"] = ""
        except Exception as exc:
            result = {"r_raw": None, "r_corrected": None, "r_for_analysis": None, "fisher_z": None,
                      "vi_z": None, "conversion_note": "", "correction_note": "",
                      "was_capped_for_fisher_z": False, "variance_note": "",
                      "requires_review": True, "conversion_error": str(exc)}
        rows.append(result)
    if set(df.columns).intersection(pd.DataFrame(rows).columns):
        raise ConversionError("Input already contains derived columns. Use a fresh source copy.")
    out = pd.concat([df.reset_index(drop=True), pd.DataFrame(rows)], axis=1)
    if output_path.suffix.lower() == ".csv":
        out.to_csv(output_path, index=False)
    else:
        out.to_excel(output_path, index=False)
    return sum(bool(r["conversion_error"]) or r["r_for_analysis"] is None for r in rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Batch .csv or .xlsx file")
    parser.add_argument("--out", type=Path, help="Batch output file or single-result JSON file")
    parser.add_argument("--type", dest="kind", help="r, fisher_z, t, F, d, g, OR, or lnOR")
    parser.add_argument("--value", type=float)
    parser.add_argument("--n", type=float)
    parser.add_argument("--df", type=float)
    parser.add_argument("--df-error", type=float)
    parser.add_argument("--df1", type=float)
    parser.add_argument("--n1", type=float)
    parser.add_argument("--n2", type=float)
    parser.add_argument("--sign", type=float, choices=[-1, 1])
    parser.add_argument("--alpha-x", type=float)
    parser.add_argument("--alpha-y", type=float)
    args = parser.parse_args()

    try:
        if args.input:
            if not args.out:
                raise ConversionError("--out is required for batch conversion")
            failures = convert_batch(args.input, args.out)
            print(f"Wrote {args.out}. Rows without a usable point estimate: {failures}. Inspect requires_review before pooling.")
            if failures:
                return 2
            return 0
        if args.kind is None or args.value is None:
            raise ConversionError("Provide --type and --value, or provide --input and --out")
        result = derive(args.kind, args.value, n=args.n, df=args.df, df_error=args.df_error,
                        df1=args.df1, n1=args.n1, n2=args.n2, sign=args.sign,
                        alpha_x=args.alpha_x, alpha_y=args.alpha_y)
        text = json.dumps(result, indent=2)
        if args.out:
            args.out.write_text(text + "\n", encoding="utf-8")
            print(f"Wrote {args.out}")
        else:
            print(text)
        return 2 if result["r_for_analysis"] is None else 0
    except Exception as exc:
        print(f"Conversion failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
