"""Print a numbered prompt or list the stages without running any analysis."""
import argparse
from pathlib import Path
import re
import sys


def read_stages():
    library = Path(__file__).resolve().parents[1] / "references" / "staged-prompts-zh.md"
    sections = re.split(r"^## ", library.read_text(encoding="utf-8"), flags=re.M)
    prompts = {}
    for section in sections:
        heading, _, body = section.partition("\n")
        match = re.fullmatch(r"([0-9]{2})\s+(.+)", heading)
        if not match:
            continue
        key, title = match.groups()
        blocks = re.findall(r"^```text\n(.*?)\n```$", body, flags=re.M | re.S)
        if key in prompts or len(blocks) != 1 or not blocks[0].startswith("$publishable-meta-analysis "):
            raise ValueError(f"Invalid or duplicate prompt for stage {key}")
        prompts[key] = (title, blocks[0])
    if list(prompts) != [f"{number:02d}" for number in range(1, 23)]:
        raise ValueError("Expected one prompt per stage from 01 to 22 in order")
    return prompts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group(required=True)
    options.add_argument("--list", action="store_true", help="Show the stage numbers and titles")
    options.add_argument("stage", nargs="?", help="Stage number from 01 to 22")
    args = parser.parse_args()
    try:
        stages = read_stages()
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args.list:
        for number, (title, _) in stages.items():
            print(number, title)
    else:
        key = args.stage.zfill(2)
        if key not in stages:
            parser.error("Choose a stage from 01 to 22 or use --list")
        print(stages[key][1])


if __name__ == "__main__":
    main()
