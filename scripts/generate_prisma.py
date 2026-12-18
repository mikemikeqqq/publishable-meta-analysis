#!/usr/bin/env python3
"""Render one reconciled study-selection stream and its optional count ledger."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.textpath import TextToPath

STYLE = {"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
         "svg.fonttype": "none", "pdf.fonttype": 42, "text.parse_math": False, "text.hinting": "none"}
TITLE = "Study identification and selection"
STAGES = ("screening", "retrieval", "eligibility", "complete")


def checked(value, name):
    if type(value) is not int or value < 0:
        raise ValueError(f"{name} requires a nonnegative integer. Keep pending stages explicit.")
    return value


def reconcile(total, expected, step):
    if total != expected:
        raise ValueError(f"{step} does not reconcile ({total} vs {expected}, difference {total-expected:+d}).")


def line(label, count):
    return f"{label} (n = {count:,})"


def flow_rows(d, ledger=None):
    """Validate counts before drawing. Rows stop at the last verified stage."""
    stage = d.get("stage", "complete")
    if stage not in STAGES:
        raise ValueError("Expected screening, retrieval, eligibility or complete.")
    notes = d.get("source_notes", {})
    if not isinstance(notes, dict):
        raise ValueError("source_notes must map count keys to source locations.")

    def log(key, value, unit, rule="Reported count"):
        if ledger is not None:
            ledger.append([key, unit, value, notes.get(key, key), rule])
        return value

    def n(key, unit="records", rule="Reported count"):
        if key not in d:
            raise ValueError(f"Missing count {key}. Use zero only for a verified zero.")
        return log(key, checked(d[key], key), unit, rule)

    def items(key, unit):
        vals = d.get(key)
        if not isinstance(vals, dict):
            raise ValueError(f"Provide {key} as a label-to-count mapping.")
        out = {}
        for label, value in vals.items():
            name = label.strip()
            if not name or name in out:
                raise ValueError(f"Empty or duplicate label in {key}.")
            out[name] = log(f"{key}.{name}", checked(value, name), unit)
        return out

    db, other = n("identified_databases"), n("identified_other")
    sources = {"Databases": db, "Other sources": other}
    if "source_counts" in d:
        sources = items("source_counts", "records")
        if not sources:
            raise ValueError("Supply at least one source or omit source_counts.")
        reconcile(sum(sources.values()), db + other, "Source breakdown")
    dup, removed = n("removed_duplicates"), n("removed_other")
    unique = checked(db + other - dup - removed, "Remaining source records")
    cited = n("citation_searches", rule="New unique records after cross-source deduplication") if "citation_searches" in d else 0
    screened = n("screened", rule=f"{db} + {other} - {dup} - {removed} + {cited}")
    reconcile(screened, unique + cited, "Identification")
    excluded = n("screened_excluded")
    pending = n("screening_pending") if "screening_pending" in d else 0
    retained = checked(screened - excluded - pending, "Records retained")
    if "retained_records" in d:
        reconcile(retained, checked(d["retained_records"], "retained_records"), "Retained records")
    log("retained_records", retained, "records", f"{screened} - {excluded} - {pending}")
    selected = checked(d.get("reports_selected", retained), "reports_selected")
    note = str(d.get("record_to_report_note") or "").strip()
    if selected != retained and not note:
        raise ValueError("Document the nonunique record-to-report mapping in record_to_report_note.")
    if bool(selected) != bool(retained):
        raise ValueError("Check the mapping between retained records and selected reports.")
    log("reports_selected", selected, "reports", note or "One retained record per report")
    if pending and stage == "complete":
        raise ValueError("Resolve pending records before marking the flow complete.")

    rows = [
        ("Identification", [line(k, v) for k, v in sources.items()],
         [line("Duplicates removed", dup)] + ([line("Other removals", removed)] if removed else [])),
        ("Screening", [line("Title/abstract screening", screened)],
         [line("Records excluded at title/abstract screening", excluded)]
         + ([line("Decision pending", pending)] if pending else [])),
    ]
    if "citation_searches" in d:
        rows.insert(1, ("Citations", [], [line("Citation searches", cited)]))

    def pending_nodes(*keys):
        for key in keys:
            if key in d:
                raise ValueError(f"{key} belongs to a later stage. Omit it or update stage.")
            log(key, "Pending", "reports", "Awaiting this stage")

    if stage == "screening":
        rows.append(("Next stage", [line("Reports selected for full-text retrieval", selected)], []))
        pending_nodes("reports_sought", "not_retrieved", "full_text_assessed",
                      "full_text_exclusion_reasons", "included_reports", "synthesis_reports")
        return rows

    untried = n("not_yet_sought", "reports") if "not_yet_sought" in d else 0
    sought = n("reports_sought", "reports", f"{selected} - {untried}")
    reconcile(selected, sought + untried, "Selected reports")
    missed = n("not_retrieved", "reports")
    waiting = n("retrieval_pending", "reports") if "retrieval_pending" in d else 0
    got = checked(sought - missed - waiting, "Reports retrieved")
    if "reports_retrieved" in d:
        reconcile(got, checked(d["reports_retrieved"], "reports_retrieved"), "Retrieval")
    log("reports_retrieved", got, "reports", f"{sought} - {missed} - {waiting}")
    left = [line("Reports sought for retrieval", sought)]
    if untried:
        left.append(line("Not yet sought", untried))
    right = [line("Reports not retrieved", missed)]
    if waiting:
        right.append(line("Retrieval pending", waiting))
    rows.append(("Retrieval", left, right))
    if stage == "retrieval":
        rows.append(("Next stage", [line("Reports retrieved", got)], []))
        pending_nodes("full_text_assessed", "full_text_exclusion_reasons", "included_reports", "synthesis_reports")
        return rows

    assessed = n("full_text_assessed", "reports")
    unassessed = checked(got - assessed, "Reports awaiting assessment")
    log("awaiting_assessment", unassessed, "reports", f"{got} - {assessed}")
    undecided = n("eligibility_pending", "reports") if "eligibility_pending" in d else 0
    reasons = items("full_text_exclusion_reasons", "reports")
    rejected = log("full_text_excluded", sum(reasons.values()), "reports", "Sum of mutually exclusive primary reasons")
    if "full_text_excluded" in d:
        reconcile(checked(d["full_text_excluded"], "full_text_excluded"), rejected, "Exclusion reasons")
    eligible = n("included_reports", "reports", f"Eligible for coding: {assessed} - {rejected} - {undecided}")
    reconcile(assessed, rejected + eligible + undecided, "Eligibility")
    if stage == "complete" and (untried or unassessed or undecided or waiting):
        raise ValueError("Complete flows cannot have pending retrieval or eligibility decisions.")
    assessment = [line("Full-text reports assessed for eligibility", assessed)]
    if unassessed:
        assessment.append(line("Awaiting assessment", unassessed))
    if undecided:
        assessment.append(line("Eligibility pending", undecided))
    rows.append(("Eligibility", assessment, [line("Full-text reports excluded", rejected)]
                 + [line(k, v) for k, v in reasons.items() if v]))
    if stage == "eligibility":
        rows.append(("Eligible", [line("Reports eligible for quantitative coding", eligible)], []))
        pending_nodes("synthesis_reports")
        return rows

    actual = checked(d.get("synthesis_reports", eligible), "synthesis_reports")
    outside = checked(eligible - actual, "Eligible reports outside the synthesis")
    log("synthesis_reports", actual, "reports", f"Contributing reports: {eligible} - {outside}")
    if outside:
        assessment.append(line("Eligible reports outside synthesis", outside))
        log("eligible_not_contributing", outside, "reports", f"{eligible} - {actual}")
    for key, unit in (("included_studies", "studies"), ("independent_samples", "samples"), ("effects", "effects")):
        if key in d:
            n(key, unit)
    rows.append(("Included", [line("Reports included in the meta-analysis", actual)], []))
    return rows


def diagram_rows(rows):
    """Keep future nodes visible without creating observations for them."""
    nodes = {name: (left[:], right[:]) for name, left, right in rows}
    if "Retrieval" not in nodes:
        nodes["Retrieval"] = (nodes["Next stage"][0], ["Reports not retrieved (Pending)"])
    elif "Next stage" in nodes:
        nodes["Retrieval"][0].extend(nodes["Next stage"][0])
    if "Eligibility" not in nodes:
        nodes["Eligibility"] = (["Full-text reports assessed for eligibility (Pending)"],
                                ["Full-text reports excluded (Pending)"])
    if "Eligible" in nodes:
        nodes["Eligibility"][0].extend(nodes["Eligible"][0])
    nodes.setdefault("Included", (["Reports included in the meta-analysis (Pending)"], []))
    return nodes


def render(rows, title=TITLE):
    """Use point coordinates and the installed font's metrics for the two columns."""
    nodes = diagram_rows(rows)
    fig = plt.figure(figsize=(10, 9), dpi=72, facecolor="white")
    metrics = TextToPath()
    ink, border = "#111B24", "#354958"
    yellow, blue = "#FFDC38", "#A6CEEA"
    left, right, rail = (56, 325), (419, 286), (6, 32)
    axis = left[0] + left[1] / 2
    step = 16.6
    plain, bold, heading = (FontProperties(size=12), FontProperties(size=12, weight="bold"),
                            FontProperties(size=15, weight="bold"))

    def wrap(text, width, font):
        def fits(s):
            return metrics.get_text_width_height_descent(s, font, ismath=False)[0] <= width - 24
        result, current = [], ""
        for token in re.findall(r"\(n = [\d,]+\)|\S+", text):
            candidate = (current + token).strip()
            if current and not fits(candidate):
                result.append((current, font))
                current = ""
            if fits(token):
                current += token + " "
                continue
            for char in token:
                if not fits(current + char):
                    result.append((current, font))
                    current = ""
                current += char
            current += " "
        if current:
            result.append((current.strip(), font))
        return result

    def format_lines(lines, width, sources=False):
        result = []
        for i, text in enumerate(lines):
            if sources or i:
                result.extend(wrap(text, width, plain))
                continue
            match = re.fullmatch(r"(.+) \((n = [0-9,]+|Pending)\)", text)
            if not match:
                raise ValueError(f"Invalid flow label: {text}")
            result.extend(wrap(match[1], width, bold))
            result.append(("Pending" if match[2] == "Pending" else f"({match[2]})",
                           bold if match[1] == "Full-text reports excluded" else plain))
        return result

    boxes, arrows, bands = [], [], []

    def box(column, texts, min_height, color="white", sources=False):
        x, width = column
        content = format_lines(texts, width, sources)
        height = max(min_height, len(content) * step + 14)
        return x, width, height, content, color

    def place(spec, center):
        x, width, height, lines, color = spec
        boxes.append((x, center - height/2, width, height, lines, color))

    def side_arrow(center):
        arrows.append(((left[0] + left[1], center), (right[0], center)))

    banner = wrap(title or TITLE, right[0] + right[1] - left[0], heading)
    banner_h = max(36, step * len(banner) + 16)
    top = 7 + banner_h + 14
    sources, removals = nodes["Identification"]
    source_box = box(left, sources, 80 if "Citations" in nodes else 101, sources=True)
    removal_box = box(right, removals, 56)
    center = top + max(source_box[2], removal_box[2])/2 + 2
    place(source_box, center)
    place(removal_box, center)
    side_arrow(center)
    bottom = center + source_box[2]/2
    end = max(bottom, center + removal_box[2]/2)
    if "Citations" in nodes:
        cites = box(right, nodes["Citations"][1], 48)
        cy = max(end + 22, center + removal_box[2]/2 + 17 + cites[2]/2)
        place(cites, cy)
        arrows.append(((right[0], cy), (axis, cy)))
        end = cy + cites[2]/2
    bands.append(("Identification", top, end))
    y = start = end + 17
    for name, h1, h2, color, gap in (
        ("Screening", 59, 59, "#FFF8E6", 34),
        ("Retrieval", 55, 55, "white", 21),
        ("Eligibility", 60, 144, "white", 32),
        ("Included", 58, 0, "#EFF7FF", 0),
    ):
        main, aside = nodes[name]
        primary = box(left, main, h1, color)
        extra = box(right, aside, h2) if aside else None
        height = max(primary[2], extra[2] if extra else 0)
        center = y + height/2
        place(primary, center)
        if extra:
            place(extra, center)
            side_arrow(center)
        arrows.append(((axis, bottom), (axis, center - primary[2]/2)))
        bottom = center + primary[2]/2
        if name == "Eligibility":
            bands.append(("Screening", start, y + height))
        if name == "Included":
            bands.append(("Included", y, y + height))
        y += height + gap

    total = y + 15
    fig.set_size_inches(10, total/72)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 720), ylim=(total, 0))
    ax.set_axis_off()

    def rect(x, y, width, height, face, edge=border, radius=6):
        ax.add_patch(FancyBboxPatch((x, y), width, height,
                     boxstyle=f"round,pad=0,rounding_size={radius}",
                     linewidth=.95, edgecolor=edge, facecolor=face))

    def label(x, y, lines):
        for i, (s, font) in enumerate(lines):
            ax.text(x, y + (i - (len(lines)-1)/2)*step, s.strip(), fontproperties=font,
                    ha="center", va="center", color=ink)

    rect(56, 7, 649, banner_h, yellow, "#93770D")
    label(380.5, 7 + banner_h/2, banner)
    for name, a, b in bands:
        rect(rail[0], a, rail[1], b-a, blue, "none", 4)
        ax.text(22, (a+b)/2, name, rotation=90, fontproperties=bold, color=ink,
                ha="center", va="center")
    for x, y0, w, h, lines, color in boxes:
        rect(x, y0, w, h, color)
        label(x + w/2, y0 + h/2, lines)
    for start, stop in arrows:
        ax.add_patch(FancyArrowPatch(start, stop, arrowstyle="-|>", color=border,
                     shrinkA=0, shrinkB=0, mutation_scale=9, linewidth=.95))
    return fig


def write_ledger(path, rows):
    def cell(v):
        # Protect spreadsheet users when a label or source location starts with a formula.
        if isinstance(v, str) and v.lstrip().startswith(("=", "+", "-", "@")):
            return "'" + v
        return v

    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Node", "Unit", "Count", "Source or input key", "Basis"])
        writer.writerows([cell(v) for v in row] for row in rows)


def draw(d, output, bundle=False):
    output = Path(output)
    paths = [output.with_suffix(s) for s in (".svg", ".pdf", ".png")] if bundle else [output]
    ledger = []
    rows = flow_rows(d, ledger)
    with plt.rc_context(STYLE):
        fig = render(rows, d.get("title", TITLE))
        try:
            for target in paths:
                fig.savefig(target, dpi=600, facecolor="white")
        finally:
            plt.close(fig)
    if bundle:
        table = output.with_name(output.stem + "-counts.csv")
        write_ledger(table, ledger)
        paths.append(table)
    return paths


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate JSON key: {key}")
        obj[key] = value
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path, default=Path("prisma-flow.svg"))
    parser.add_argument("--bundle", action="store_true", help="Write SVG, PDF, 600 dpi PNG and a counts CSV.")
    args = parser.parse_args()
    try:
        targets = [args.out]
        if args.bundle:
            targets = [args.out.with_suffix(s) for s in (".svg", ".pdf", ".png")]
            targets.append(args.out.with_name(args.out.stem + "-counts.csv"))
        if any(path.resolve() == args.input.resolve() for path in targets):
            raise ValueError("Choose a separate output file.")
        if args.out.suffix.lower() not in (".svg", ".pdf", ".png"):
            raise ValueError("Choose an SVG, PDF or PNG filename.")
        data = json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
        paths = draw(data, args.out, args.bundle)
        print("Wrote", ", ".join(map(str, paths)))
        return 0
    except Exception as exc:
        print(f"Figure generation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
