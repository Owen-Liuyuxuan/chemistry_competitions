"""Check student-guide coverage and report wording and formatting defects."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

from teaching import _iter_guide_strings, assemble, load_catalog


FILLER = (
    "值得注意的是", "需要指出的是", "综上所述", "不难发现", "由此可见",
    "显而易见", "毫无疑问", "换句话说", "进一步地", "本质上",
    "从本质上讲", "归根结底", "核心在于", "至关重要", "巧妙地",
    "完美地", "深入剖析", "这并不意味着",
)
LEADING_DECIMAL = re.compile(r"(?<![A-Za-z0-9_.])\.\d+")
UNSPACED_UNIT = re.compile(
    r"(?<![A-Za-z0-9.])\d+(?:\.\d+)?(?:mmol|μmol|nmol|mol|mL|μL|nL|kJ|MJ|kPa|MPa|Pa|mV|V|K|"
    r"nm|pm|cm|mm|mg|μg|kg|g|ns|ms|min|eV|Å)(?![A-Za-z0-9_₀₁₂₃₄₅₆₇₈₉])"
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-complete", action="store_true")
    parser.add_argument("--strict", action="store_true", help="Fail on wording defects even during partial rollout")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    questions, papers = load_catalog()
    records = assemble(questions, papers)
    covered = {qid: row["guide"] for qid, row in records.items() if "guide" in row}
    issues = []
    openings = defaultdict(list)
    by_competition = Counter()
    for qid, guide in covered.items():
        by_competition[questions[qid]["competition"]] += 1
        openings[guide["opening_insight"].strip()].append(qid)
        for text in _iter_guide_strings(guide):
            for phrase in FILLER:
                if phrase in text:
                    issues.append({"question": qid, "kind": "filler", "match": phrase})
            for kind, pattern in (("leading_decimal", LEADING_DECIMAL),
                                  ("unspaced_unit", UNSPACED_UNIT)):
                for match in pattern.finditer(text):
                    # In algebra, n/(2V) and 2V(O₂) use V as a volume variable.
                    if (kind == "unspaced_unit" and re.fullmatch(r"\d+(?:\.\d+)?V", match.group())
                            and text[match.end():match.end()+1] in ("(", ")", "]", "}")):
                        continue
                    issues.append({"question": qid, "kind": kind, "match": match.group(),
                                   "context": text[max(0, match.start()-25):match.end()+25]})
    repeated = [ids for ids in openings.values() if len(ids) > 1]
    report = {
        "total": len(questions), "guides": len(covered),
        "by_competition": dict(sorted(by_competition.items())),
        "missing": sorted(questions.keys() - covered.keys()),
        "issues": issues, "repeated_openings": repeated,
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n",
                               encoding="utf-8", newline="\n")
    print(f"Student guides: {len(covered)}/{len(questions)}")
    print("By competition:", dict(sorted(by_competition.items())))
    print("Wording/format issues:", len(issues), "Repeated openings:", len(repeated))
    if ((args.require_complete and report["missing"])
            or ((args.strict or args.require_complete) and (issues or repeated))):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
