#!/usr/bin/env python3
"""Draw a reconciled single-stream evidence flow from JSON at the specified stage."""

from __future__ import annotations

import argparse
import json
import sys
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
                     "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.dpi": 320})


def checked(value, name):
    if type(value) is not int or value < 0:
        raise ValueError(f"{name} requires a nonnegative integer. Keep pending stages explicit.")
    return value


def flow_rows(d):
    """Each row contains a stage, primary node, and optional side node."""
    stage = d.get("stage", "complete")
    if stage not in ("screening", "retrieval", "eligibility", "complete"):
        raise ValueError("Expected screening, retrieval, eligibility or complete")

    def n(key):
        if key not in d:
            raise ValueError(f"Missing count {key}. Use zero only for a verified zero.")
        return checked(d[key], key)

    def check(total, parts, step):
        if total != sum(parts):
            raise ValueError(f"{step} does not reconcile ({total} vs {sum(parts)}).")

    db, other = n("identified_databases"), n("identified_other")
    dup, removed = n("removed_duplicates"), n("removed_other")
    screened, excluded = n("screened"), n("screened_excluded")
    check(db + other, [dup, removed, screened], "Identification")
    pending = n("screening_pending") if "screening_pending" in d else 0
    retained = screened - excluded - pending
    checked(retained, "Records retained")
    if "retained_records" in d:
        check(retained, [n("retained_records")], "Retained records")
    if pending and stage == "complete":
        raise ValueError("Resolve pending records before marking the flow complete.")
    rows = [
        ("Identification", [f"Records identified (n = {db+other:,})",
                            f"Databases (n = {db:,})", f"Other sources (n = {other:,})"],
         ["Removed before screening", f"Duplicates (n = {dup:,})", f"Other removals (n = {removed:,})"]),
        ("Screening", [f"Records screened (n = {screened:,})"],
         [f"Records excluded (n = {excluded:,})"] + ([f"Decision pending (n = {pending:,})"] if pending else []))
    ]
    if stage == "screening":
        rows.append(("Next stage", [f"Records retained (n = {retained:,})",
                                    "Full-text retrieval, assessment and inclusion pending"], []))
        return rows
    sought, missed = n("reports_sought"), n("not_retrieved")
    check(retained, [sought], "Records to reports (use a custom flow for many-to-one links)")
    waiting = n("retrieval_pending") if "retrieval_pending" in d else 0
    retrieved = checked(sought - missed - waiting, "Reports retrieved")
    if "reports_retrieved" in d:
        check(retrieved, [n("reports_retrieved")], "Retrieval")
    rows.append(("Retrieval", [f"Reports sought (n = {sought:,})"],
                 [f"Reports not retrieved (n = {missed:,})"] +
                 ([f"Retrieval pending (n = {waiting:,})"] if waiting else [])))
    if stage == "retrieval":
        rows.append(("Next stage", [f"Reports retrieved (n = {retrieved:,})",
                                    "Eligibility assessment and inclusion pending"], []))
        return rows
    assessed = n("full_text_assessed")
    unassessed = checked(retrieved - assessed, "Reports awaiting assessment")
    undecided = n("eligibility_pending") if "eligibility_pending" in d else 0
    reasons = d.get("full_text_exclusion_reasons")
    if not isinstance(reasons, dict):
        raise ValueError("Provide full_text_exclusion_reasons as a reason-to-count mapping.")
    rejected = sum(checked(v, k) for k, v in reasons.items())
    included = n("included_reports")
    check(assessed, [rejected, included, undecided], "Eligibility")
    if (unassessed or undecided or waiting) and stage == "complete":
        raise ValueError("Use the eligibility stage while any decisions remain pending.")
    if unassessed:
        rows.append(("Retrieval", [f"Reports retrieved (n = {retrieved:,})"],
                     [f"Awaiting assessment (n = {unassessed:,})"]))
    left = [f"Reports assessed (n = {assessed:,})"]
    if undecided:
        left.append(f"Decision pending (n = {undecided:,})")
    rows.append(("Eligibility", left, [f"Reports excluded (n = {rejected:,})"] +
                 [f"{k} (n = {v:,})" for k, v in reasons.items()]))
    label = "Eligible reports" if stage == "eligibility" else "Included reports"
    final = [f"{label} (n = {included:,})"]
    for key, label in (("included_studies", "Studies"), ("independent_samples", "Independent samples"),
                       ("synthesis_reports", "Reports contributing effects"), ("effects", "Effects")):
        if key in d:
            value = n(key)
            if key == "synthesis_reports" and value > included:
                raise ValueError("Contributing reports exceed eligible reports.")
            final.append(f"{label} (n = {value:,})")
    rows.append(("Eligible" if stage == "eligibility" else "Included", final, []))
    return rows


def draw(d, output):
    rows = flow_rows(d)
    def wrap(lines):
        return [part for line in lines for part in textwrap.wrap(line, width=36)]
    rows = [(label, wrap(left), wrap(right)) for label, left, right in rows]
    heights = [max(len(l), len(r)) * .255 + .44 for _, l, r in rows]
    total = sum(heights) + .54 * (len(rows)-1) + .24
    fig, ax = plt.subplots(figsize=(10.8, total))
    ax.set(xlim=(0, 10.8), ylim=(0, total))
    ax.axis("off")
    fig.subplots_adjust(0, 0, 1, 1)
    title = d.get("title")
    if title:
        ax.set_title(textwrap.fill(title, 76), fontsize=14, fontweight="bold", pad=12)
    x, x2, width = 1.62, 6.53, 4.15
    def box(left, center, lines):
        h = len(lines)*.255 + .44
        ax.add_patch(Rectangle((left, center-h/2), width, h, fill=False, linewidth=1))
        top = center + .255*(len(lines)-1)/2
        for j, line in enumerate(lines):
            ax.text(left+width/2, top-j*.255, line, ha="center", va="center",
                    fontsize=12, fontweight="bold" if j == 0 else "normal")
        return center+h/2, center-h/2
    def arrow(start, end):
        ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", color="black",
                                     shrinkA=0, shrinkB=1, mutation_scale=12, linewidth=1))
    y = total-.12
    previous = None
    for (label, left, right), step in zip(rows, heights):
        center = y - step/2
        ax.text(x-.15, center, label, ha="right", va="center", fontsize=12, fontweight="bold")
        high, low = box(x, center, left)
        if previous is not None:
            arrow((x+width/2, previous), (x+width/2, high))
        previous = low
        if right:
            box(x2, center, right)
            arrow((x+width, center), (x2, center))
        y -= step + .54
    fig.savefig(output, bbox_inches="tight", pad_inches=.15)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path, default=Path("prisma-flow.svg"))
    args = parser.parse_args()
    try:
        if args.input.resolve() == args.out.resolve():
            raise ValueError("Choose a separate output file.")
        draw(json.loads(args.input.read_text(encoding="utf-8-sig")), args.out)
        print(f"Wrote {args.out}")
        return 0
    except Exception as exc:
        print(f"Figure generation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
