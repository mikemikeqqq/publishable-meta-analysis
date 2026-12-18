#!/usr/bin/env python3
"""Compare appendix calls in a manuscript with headings in a supplement."""
from __future__ import annotations

import argparse
import html
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PREFIX = r"(?i:\b(?:(?:web|online|supplementary)\s+)?appendi(?:x|ces))"
ROMAN = [""] + [t + u for t in ("", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC")
                for u in ("", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX") if t + u]
ID = r"(?:\d{1,6}|[A-Z]|[IVXLCDM]{2,10})\b"
CALL = re.compile(PREFIX + r"\s+(" + ID + ")")
NEXT = re.compile(r"\s*(?:(?P<range>[-\u2013\u2014]|\b(?i:to|through)\b)|[,;]\s*(?:(?:and|or)\s+)?|and\b|or\b|&)\s*(" + ID + ")")
SECTION = re.compile(r"(?i)(?:web|online)\s+appendices\s*[:.]?")


def paragraphs(path):
    """Use one-based body paragraph numbers or physical text lines."""
    if path.suffix.lower() in (".md", ".txt"):
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    elif path.suffix.lower() == ".docx":
        with zipfile.ZipFile(path) as doc:
            body = ET.fromstring(doc.read("word/document.xml")).find(W + "body")
        if body is None:
            raise ValueError("Missing Word document body.")
        for tag in ("del", "moveFrom", "txbxContent"):
            for elem in body.iter(W + tag):
                elem.clear()
        lines = []
        for para in body.iter(W + "p"):
            style = para.find(W + "pPr/" + W + "pStyle")
            toc = style is not None and style.get(W + "val", "").lower().startswith("toc")
            lines.append("" if toc else "".join(
                (el.text or "") if el.tag == W + "t" else "\t" if el.tag == W + "tab" else " "
                for el in para.iter() if el.tag in (W + "t", W + "br", W + "tab")))
    else:
        raise ValueError("Use .docx, .md or .txt.")
    return [(n, " ".join(s.strip().lstrip("#").replace("**", "").split()))
            for n, s in enumerate(lines, 1) if s.strip()
            and not (CALL.match(s.strip()) and re.search(r"\t\s*\d+\s*$", s))]


def interval(a, b, ids):
    if a.isdecimal() and b.isdecimal():
        lo, hi = int(a), int(b)
        if 0 < hi - lo <= 200:
            return [str(i) for i in range(lo + 1, hi)]
        return None
    roman = any(len(k) > 1 and k in ROMAN for k in ids | {a, b})
    letters = any(len(k) == 1 and k.isalpha() and k not in ROMAN for k in ids)
    if a in ROMAN and b in ROMAN and not (roman ^ letters):
        return None
    order = ROMAN if roman and not letters else list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    if a in order and b in order and order.index(a) < order.index(b):
        return order[order.index(a) + 1:order.index(b)]
    return None


def scan(main, appendix):
    targets, calls, issues = defaultdict(list), [], []
    for n, line in appendix:
        m = CALL.match(line)
        if not m or NEXT.match(line, m.end()):
            continue
        tail = line[m.end():].strip()
        if tail and tail[0].islower():
            continue
        targets[m[1]].append((n, line))
    if not targets:
        issues.append("No numbered or lettered appendix headings found. Inspect the heading format.")
    for key, entries in targets.items():
        if len(entries) > 1:
            issues.append(f"Duplicate heading {key} at supplement positions " + ", ".join(str(n) for n, _ in entries))
    for n, line in main:
        for m in CALL.finditer(line):
            keys, end = [m[1]], m.end()
            while more := NEXT.match(line, end):
                key = more[2]
                if more["range"]:
                    between = interval(keys[-1], key, set(targets))
                    if between is None:
                        issues.append(f"Review ambiguous range {keys[-1]} to {key} at main position {n}. Only endpoints counted.")
                    else:
                        keys.extend(between)
                keys.append(key)
                end = more.end()
            context = line[max(0, m.start() - 65):end + 75]
            calls.extend((n, key, context) for key in keys)
    called = {key for _, key, _ in calls}
    for key in sorted(called - targets.keys()):
        issues.append(f"Missing heading for {key}.")
    for key in sorted(targets.keys() - called):
        issues.append(f"No main-text call found for {key}.")
    return targets, calls, issues


def safe(s):
    return html.escape(s, quote=False).replace("|", "&#124;")


def report(targets, calls, issues):
    lines = ["# Appendix link review", "",
             f"{len(calls)} references after range expansion, {sum(map(len, targets.values()))} candidate headings, "
             f"{len(issues)} findings.", "",
             "Inspect the meaning of each pairing. A matching label does not verify the content, model or numbers. "
             "Positions are body paragraph numbers in Word or line numbers in text, starting at 1. "
             "Only main-text calls are counted. Labels must be uppercase letters, Roman numerals or digits. "
             "Check custom labels, contents lists, text boxes, notes, images and unusual headings manually.",
             "", "## Findings", ""]
    lines += [f"- {s}" for s in issues] or ["No mechanical discrepancies detected among recognized labels."]
    lines += ["", "## Heading inventory", "", "| Label | Position | Candidate heading |",
              "|---|---|---|"]
    for key, entries in targets.items():
        lines.extend(f"| {key} | {n} | {safe(line)} |" for n, line in entries)
    lines += ["", "## References to check", "", "| Main position | Label | Calling context | Matched heading |",
              "|---|---|---|---|"]
    for n, key, context in calls:
        paired = " / ".join(f"{i}. {safe(title)}" for i, title in targets.get(key, [])) or "Missing"
        lines.append(f"| {n} | {key} | {safe(context)} | {paired} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("appendix", type=Path, nargs="?", help="Omit when the main file includes a standalone Web Appendices heading.")
    parser.add_argument("--out", type=Path, required=True, help="A new Markdown file for private review.")
    args = parser.parse_args()
    try:
        body = paragraphs(args.manuscript)
        if args.appendix:
            if args.manuscript.samefile(args.appendix):
                raise ValueError("Supply distinct inputs or use combined mode.")
            supplement = paragraphs(args.appendix)
        else:
            split = [i for i, (_, s) in enumerate(body) if SECTION.fullmatch(s)]
            if len(split) != 1:
                raise ValueError("Combined mode requires one standalone Web Appendices or Online Appendices heading.")
            body, supplement = body[:split[0]], body[split[0]+1:]
        if not body or not supplement:
            raise ValueError("The manuscript and appendix must both contain text.")
        targets, calls, issues = scan(body, supplement)
        with args.out.open("x", encoding="utf-8") as stream:
            stream.write(report(targets, calls, issues))
        print(f"{len(calls)} calls, {len(targets)} unique labels, {len(issues)} findings.")
        return 2 if issues else 0
    except (OSError, KeyError, ValueError, zipfile.BadZipFile, ET.ParseError) as error:
        print(f"Link check failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
