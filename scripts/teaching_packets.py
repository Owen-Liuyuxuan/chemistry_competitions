"""Prepare question and reference packets for a two-stage teaching review."""
import argparse
import json
import re
import shutil
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKETS = ROOT / "output" / "teaching"
REFERENCE_HEADING = re.compile(
    r"(?:acknowledg(?:e)?ments(?:\s*(?:&|and)\s*references)?|(?:general\s+)?references|"
    r"scoring guides?|mark schemes?|answer keys?)\s*[:.]?", re.IGNORECASE,
)


def read_json(path):
    return json.loads(path.read_bytes())


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


@cache
def resource_pages(resource_id):
    path = ROOT / "catalog" / "pages" / f"{resource_id}.json"
    return {page["page"]: page for page in read_json(path)} if path.exists() else {}


def crop_text(page, clip):
    x0, y0, x1, y1 = clip
    lines = []
    for line in page.get("lines", []):
        left, top, right, bottom = line["bbox"]
        if left >= x0 - 2 and right <= x1 + 2 and y0 <= (top + bottom) / 2 < y1:
            lines.append(line["text"])
    return "\n".join(lines)


def check_blind_fragment(qid, fragment):
    if any(REFERENCE_HEADING.fullmatch(line.strip()) for line in fragment["text"].splitlines()):
        raise ValueError(f'{qid}: possible reference material on page {fragment["page"]}')


def shares_combined_slice(question):
    problem = question["problem"]
    answer = question.get("solution") or {}
    if problem["resource_id"] != answer.get("resource_id"):
        return False
    problem_images = {segment["sha256"] for segment in problem["segments"]}
    answer_images = {segment["sha256"] for segment in answer["segments"]}
    return bool(problem_images & answer_images)


def make_packet(batch, stage, questions):
    field = {"blind": "problem", "review": "solution"}[stage]
    directory = PACKETS / batch / stage
    manifest = {}
    for question in questions:
        qid = question["id"]
        block = question.get(field) or {}
        pages = resource_pages(block["resource_id"]) if block.get("resource_id") else {}
        fragments = []
        for index, segment in enumerate(block.get("segments", []), 1):
            page = segment["page"]
            fragment = {"page": page, "text": crop_text(pages.get(page, {}), segment["clip"])}
            if stage == "blind":
                check_blind_fragment(qid, fragment)
            if segment.get("image"):
                source = ROOT / segment["image"]
                target = directory / qid / f"{index:02}{source.suffix}"
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
                fragment["image"] = target.relative_to(directory).as_posix()
            fragments.append(fragment)
        manifest[qid] = {"number": question["number"], "fragments": fragments}
    write_json(directory / "input.json", manifest)
    if stage == "review":
        registry = ROOT / "catalog" / "teaching" / "external-references.json"
        reference = read_json(registry).get(questions[0]["paper_id"]) if registry.exists() else None
        if reference:
            write_json(directory / "external-reference.json", reference)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch")
    parser.add_argument("stage", choices=("blind", "review"))
    parser.add_argument("paper", help="Exact paper_id from catalog/questions.json")
    parser.add_argument("first", type=int)
    parser.add_argument("last", type=int)
    args = parser.parse_args()
    if not args.batch.replace("-", "").replace("_", "").isalnum():
        parser.error("Use letters, digits, dashes or underscores in the batch name")
    questions = [
        q for q in read_json(ROOT / "catalog" / "questions.json")
        if q["paper_id"] == args.paper and args.first <= q["number"] <= args.last
    ]
    if not questions:
        parser.error("No eligible questions found")
    if args.stage == "blind":
        combined = [q["id"] for q in questions if shares_combined_slice(q)]
        if combined:
            parser.error("Question and solution share an identical slice. Prepare answer-free source crops: "
                         + ", ".join(combined))
    if args.stage == "review":
        frozen = ROOT / "catalog" / "teaching" / "blind" / f"{args.batch}.json"
        if not frozen.exists() or set(read_json(frozen)["entries"]) != {q["id"] for q in questions}:
            parser.error("Freeze the blind submission for the same questions before releasing references")
    make_packet(args.batch, args.stage, questions)
    print(f"{args.batch} {args.stage}: {len(questions)} questions")


if __name__ == "__main__":
    main()
