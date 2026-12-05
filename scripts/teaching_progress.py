from collections import Counter, defaultdict
import argparse
import json
from pathlib import Path
from teaching import assemble, load_catalog

parser = argparse.ArgumentParser(description="Report frozen records and student-guide coverage.")
parser.add_argument("--output", type=Path, help="Save a portable JSON progress report")
args = parser.parse_args()
questions, papers = load_catalog()
teaching = assemble(questions, papers)
by_competition = defaultdict(Counter)
for qid, question in questions.items():
    totals = by_competition[question["competition"]]
    totals["total"] += 1
    if question.get("solution"):
        totals["paired"] += 1
    if qid in teaching:
        totals["blind"] += 1
        if "review" in teaching[qid]:
            totals["review"] += 1
        if "guide" in teaching[qid]:
            totals["guide"] += 1
steps = ["total", "paired", "blind", "review", "guide"]
print(f"{'Competition':<12}", *(f"{field:>8}" for field in steps))
for competition, totals in sorted(by_competition.items()):
    print(f"{competition:<12}", *(f"{totals[field]:>8}" for field in steps))
print(f"{'All':<12}", *(f"{sum(totals[field] for totals in by_competition.values()):>8}" for field in steps))
print("\nRemaining by paper (blind, review, guide):")
remaining = []
for paper_id, paper in papers.items():
    ids = paper["question_ids"]
    blind = sum(qid not in teaching for qid in ids)
    review = sum("review" not in teaching.get(qid, {}) for qid in ids)
    missing_guides = [qid for qid in ids if "guide" not in teaching.get(qid, {})]
    if blind or review or missing_guides:
        print(f"{paper_id}: {blind}, {review}, {len(missing_guides)}")
        remaining.append({"paper": paper_id, "blind": blind, "review": review,
                          "missing_guides": missing_guides})
if args.output:
    args.output.parent.mkdir(parents=True, exist_ok=True)
    report = {"totals": {field: sum(row[field] for row in by_competition.values())
                         for field in steps},
              "by_competition": {key: dict(value) for key, value in sorted(by_competition.items())},
              "remaining": remaining}
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
