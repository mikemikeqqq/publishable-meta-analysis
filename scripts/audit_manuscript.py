#!/usr/bin/env python3
"""Audit a meta-analysis manuscript for structural and reporting risks."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import yaml
from docx import Document


def read_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        doc = Document(path)
        blocks = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                blocks.append("\t".join(cell.text for cell in row.cells))
        return "\n".join(blocks)
    return path.read_text(encoding="utf-8", errors="replace")


def load_manifest(path: Path | None) -> dict[str, Any]:
    if path is None:
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def find_number_gaps(text: str, label: str) -> list[int]:
    nums = sorted({int(x) for x in re.findall(rf"\b{label}\s+(\d+)\b", text, flags=re.I)})
    if not nums:
        return []
    return [n for n in range(1, max(nums) + 1) if n not in nums]


def audit(text: str, manifest: dict[str, Any]) -> dict[str, list[str]]:
    fatal: list[str] = []
    major: list[str] = []
    moderate: list[str] = []
    minor: list[str] = []

    lower = text.lower()
    full = manifest.get("full_manuscript") is True
    required_sections = manifest.get("required_sections") or ([
        "abstract", "introduction", "method", "results", "discussion", "references"
    ] if full else [])
    for section in required_sections:
        if section.lower() not in lower:
            major.append(f"Required section not detected: {section}")

    # Journal placement markers can be intentional. Preserve other checks.
    inspect_text = re.sub(r"(?i:\bappendix)\s+X{2,3}\b", "Appendix", text)
    if manifest.get("allow_placement_markers") is True:
        inspect_text = re.sub(r"(?i)\binsert\s+(?:table|figure)\s+\d+[a-z]?\b", "", inspect_text)
    placeholders = re.findall(r"(?i)(?:\bTODO\b|\bTBD\b|insert\s+(?:table|figure)|\[value\]|\[citation\]|\bXX+\b)", inspect_text)
    if placeholders:
        major.append(f"Unresolved placeholder(s): {len(placeholders)}")

    table_gaps = find_number_gaps(text, "Table")
    figure_gaps = find_number_gaps(text, "Figure")
    appendix_gaps = find_number_gaps(text, "Appendix")
    letters = sorted(set(re.findall(r"\b(?:web\s+)?appendix\s+([A-Z])\b", text, re.I)))
    roman_series = re.search(r"(?i:\bappendix)\s+[IVXLCDM]{2,}\b", text)
    if full and letters and not roman_series:
        seen = {x.upper() for x in letters}
        gaps = [chr(n) for n in range(ord("A"), ord(max(seen)) + 1) if chr(n) not in seen]
        if gaps:
            moderate.append(f"Check lettered appendix references for possible gaps: {gaps}")
    if full and table_gaps:
        moderate.append(f"Table numbering gap(s): {table_gaps}")
    if full and figure_gaps:
        moderate.append(f"Figure numbering gap(s): {figure_gaps}")
    if full and appendix_gaps:
        moderate.append(f"Appendix numbering gap(s): {appendix_gaps}")

    causal_terms = re.findall(r"\b(causes?|caused|drives?|driven|leads? to|results? in|determines?|impacts?)\b", lower)
    design = str(manifest.get("evidence_design", "")).lower()
    if causal_terms and design in {"correlational", "observational", "meta-analysis of correlations"}:
        major.append(f"Detected {len(causal_terms)} causal-language occurrence(s) although the manifest labels the primary evidence as {design}.")

    unsupported_absolutes = re.findall(r"\b(always|never|proves?|definitively|universally|all consumers|all studies)\b", lower)
    if unsupported_absolutes:
        moderate.append(f"Detected {len(unsupported_absolutes)} potentially absolute claim(s).")

    p_without_value = re.findall(r"\bp\s*[<=>]\s*\.?\d+", text)
    if full and not p_without_value and "results" in lower:
        minor.append("No conventional p-value expressions detected; verify that uncertainty and test statistics are reported where required.")

    ci_mentions = len(re.findall(r"\b(?:95%\s*)?CI\b|confidence interval", text, flags=re.I))
    heterogeneity_mentions = len(re.findall(r"\bI[²2]\b|tau[²2]|heterogeneity|\bQ\s*[=(]", text, flags=re.I))
    if full and "meta-analysis" in lower and ci_mentions == 0:
        major.append("No confidence-interval reporting detected.")
    if full and "meta-analysis" in lower and heterogeneity_mentions == 0:
        major.append("No heterogeneity reporting detected.")

    if re.search(r"\bdf\s*=\s*0\b", lower) and re.search(r"\b(?:cfi|tli|rmsea|srmr|perfect fit|excellent fit)\b", lower):
        moderate.append("Check that global fit claims refer to a testable model and that the df = 0 specification is explained separately.")
    if re.search(r"\b(?:workbook|spreadsheet|codex|user.confirmed|internal draft|file cannot verify)\b", lower):
        minor.append("Check whether internal workflow language belongs in the submission text.")
    constructs = manifest.get("constructs") or {}
    for canonical, spec in constructs.items():
        aliases = spec.get("aliases", []) if isinstance(spec, dict) else []
        found_aliases = [a for a in aliases if re.search(rf"\b{re.escape(a)}\b", text, flags=re.I)]
        if found_aliases:
            moderate.append(f"Check alias use outside definitions or coding tables for `{canonical}` detected: {', '.join(found_aliases)}")

    hypothesis_labels = re.findall(r"\bH(\d+[a-z]?)\b", text, flags=re.I)
    counts = Counter(x.lower() for x in hypothesis_labels)
    singletons = [h for h, c in counts.items() if c == 1]
    if full and singletons:
        minor.append("Hypothesis labels appearing only once may lack a results decision: " + ", ".join(sorted(singletons)))

    citations = re.findall(r"\(([A-Z][A-Za-z'\-]+(?:\s+et al\.)?(?:\s*&\s*[A-Z][A-Za-z'\-]+)?),?\s*(\d{4}[a-z]?)\)", text)
    if full and "references" in lower and not citations:
        moderate.append("Reference section detected but no simple author-year parenthetical citations were parsed; check citation formatting or matching manually.")

    if full and len(text.split()) < 1500:
        minor.append("The manuscript is short for a full meta-analysis; confirm that this is not an outline or extended abstract.")

    return {"fatal": fatal, "major": major, "moderate": moderate, "minor": minor}


def render(path: Path, issues: dict[str, list[str]], word_count: int) -> str:
    lines = [f"# Manuscript Audit: {path.name}", "", f"**Word count (approximate):** {word_count}", ""]
    status = "READY FOR MANUAL REVIEW"
    if issues["fatal"]:
        status = "BLOCKED"
    elif issues["major"]:
        status = "MAJOR REVISION REQUIRED"
    elif issues["moderate"]:
        status = "REVISION REQUIRED"
    lines += [f"**Automated status:** {status}", ""]
    for level in ["fatal", "major", "moderate", "minor"]:
        lines += [f"## {level.title()} issues", ""]
        lines += [f"- {x}" for x in issues[level]] if issues[level] else ["_None detected._"]
        lines.append("")
    lines += [
        "## Scope of this audit",
        "",
        "This script checks structure, placeholders, selected reporting terms, numbering, causal language, and manifest-based construct aliases. It cannot verify theoretical novelty, statistical correctness, source support, reference authenticity, or numerical agreement with analysis output. Complete those checks manually using the journal-readiness audit.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--out", type=Path, default=Path("manuscript-audit.md"))
    args = parser.parse_args()
    try:
        if args.out.resolve() in (args.input.resolve(), args.manifest.resolve() if args.manifest else None):
            raise ValueError("Choose a separate report path.")
        text = read_text(args.input)
        manifest = load_manifest(args.manifest)
        issues = audit(text, manifest)
        args.out.write_text(render(args.input, issues, len(text.split())), encoding="utf-8")
        print(f"Wrote {args.out}")
        return 2 if issues["fatal"] or issues["major"] else 0
    except Exception as exc:
        print(f"Audit failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
