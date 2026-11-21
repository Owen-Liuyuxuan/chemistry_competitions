from collections import Counter, defaultdict
from teaching import assemble, load_catalog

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
steps = ["total", "paired", "blind", "review"]
print(f"{'Competition':<12}", *(f"{field:>8}" for field in steps))
for competition, totals in sorted(by_competition.items()):
    print(f"{competition:<12}", *(f"{totals[field]:>8}" for field in steps))
print(f"{'All':<12}", *(f"{sum(totals[field] for totals in by_competition.values()):>8}" for field in steps))
print("\nRemaining by paper (blind, review):")
for paper_id, paper in papers.items():
    ids = paper["question_ids"]
    blind = sum(qid not in teaching for qid in ids)
    review = sum("review" not in teaching.get(qid, {}) for qid in ids)
    if review:
        print(f"{paper_id}: {blind}, {review}")
