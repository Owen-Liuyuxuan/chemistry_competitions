"""Freeze independent solutions and assemble supervised teaching notes."""
import argparse
import hashlib
from datetime import datetime, timezone
from functools import cache

from teaching_packets import PACKETS, ROOT, check_blind_fragment, read_json, write_json

TEACHING = ROOT / "catalog" / "teaching"
BLIND_STATES = {"solved", "partial", "blocked"}
REVIEW_STATES = {"matches", "corrected", "alternative", "source_issue",
                 "partial", "no_reference", "open_project", "withdrawn"}
GUIDE_MODULES = {
    "晶体结构与晶胞",
    "滴定与定量分析",
    "物化热动电",
    "有机机理与立体",
    "无机结构与表征",
}
FORBIDDEN_GUIDE_TERMS = (
    "盲解",
    "盲稿",
    "冻稿",
    "本批",
    "题包",
    "评分图",
    "评分表",
    "口径",
    "未声称参考确认",
    "候选题",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot_digest(path):
    # Keep the hash stable if Git checks out text files with CRLF.
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def text_list(value, minimum=0):
    return isinstance(value, list) and len(value) >= minimum and all(map(nonempty, value))


def validate_blind(qid, row):
    require(nonempty(row.get("title")), f"{qid}: missing title")
    require(row.get("status") in BLIND_STATES, f"{qid}: invalid blind status")
    steps = row.get("steps")
    require(isinstance(steps, list) and all(
        isinstance(step, dict) and nonempty(step.get("label")) and nonempty(step.get("body"))
        for step in steps
    ), f"{qid}: invalid steps")
    require(steps or row["status"] == "blocked", f"{qid}: missing derivation")
    require(text_list(row.get("uncertainties"), int(row["status"] != "solved")),
            f"{qid}: invalid uncertainties")


@cache
def external_references():
    path = TEACHING / "external-references.json"
    return read_json(path) if path.exists() else {}


def validate_review(qid, row, question, paper, blind):
    verdict = row.get("verdict")
    require(verdict in REVIEW_STATES, f"{qid}: invalid verdict")
    external = external_references().get(paper["id"])
    if "reference_page" in row:
        require(external is not None and verdict != "withdrawn", f"{qid}: unexpected reference page")
    if paper.get("format") == "open_project":
        require(verdict == "open_project", f"{qid}: open project has no unique key")
    elif external:
        if question["number"] in external["withdrawn"]:
            require(verdict == "withdrawn", f"{qid}: withdrawn problem must not be scored")
        else:
            require(verdict not in {"no_reference", "open_project", "withdrawn"},
                    f"{qid}: compare the published supplemental reference")
            page = row.get("reference_page")
            require(type(page) is int and 1 <= page <= external["pages"],
                    f"{qid}: supplemental reference page is required")
    elif not question.get("solution"):
        require(verdict == "no_reference", f"{qid}: no answer is paired")
    else:
        require(verdict not in {"no_reference", "open_project", "withdrawn"}, f"{qid}: expected a comparison")
    require(blind["status"] == "solved" or verdict not in {"matches", "alternative"},
            f"{qid}: incomplete blind attempt cannot fully match the key")
    require(nonempty(row.get("comparison")), f"{qid}: missing comparison")
    for key in ("pitfalls", "teaching"):
        require(text_list(row.get(key), 1), f"{qid}: missing {key}")
    require(text_list(row.get("checks")), f"{qid}: invalid checks")
    if verdict in {"no_reference", "open_project"}:
        require(row["checks"], f"{qid}: independent checks required")


def _iter_guide_strings(row):
    for key in ("title", "module", "opening_insight"):
        val = row.get(key)
        if isinstance(val, str):
            yield val
    for step in row.get("steps") or []:
        if isinstance(step, dict):
            for key in ("label", "body"):
                val = step.get(key)
                if isinstance(val, str):
                    yield val
    for key in ("pitfalls", "takeaways", "errata"):
        for val in row.get(key) or []:
            if isinstance(val, str):
                yield val


def validate_guide(qid, row):
    """Validate a student-facing teaching guide entry and block internal audit jargon."""
    require(nonempty(row.get("title")), f"{qid}: guide missing title")
    require(row.get("module") in GUIDE_MODULES, f"{qid}: invalid guide module {row.get('module')!r}")
    require(nonempty(row.get("opening_insight")), f"{qid}: guide missing opening_insight")
    steps = row.get("steps")
    require(
        isinstance(steps, list) and bool(steps) and all(
            isinstance(step, dict) and nonempty(step.get("label")) and nonempty(step.get("body"))
            for step in steps
        ),
        f"{qid}: invalid guide steps",
    )
    require(text_list(row.get("pitfalls"), 1), f"{qid}: guide missing pitfalls")
    require(text_list(row.get("takeaways"), 1), f"{qid}: guide missing takeaways")
    if "errata" in row and row["errata"] is not None:
        require(text_list(row["errata"], 0), f"{qid}: invalid guide errata")
    for text in _iter_guide_strings(row):
        for bad in FORBIDDEN_GUIDE_TERMS:
            require(bad not in text, f"{qid}: forbidden audit term {bad!r} in guide")


def source_fingerprints(questions, ids, field):
    return {
        qid: [(segment.get("image"), segment.get("sha256"), segment["page"])
              for segment in (questions[qid].get(field) or {}).get("segments", [])]
        for qid in ids
    }


def packet_fingerprints(directory, manifest, sources):
    for qid, record in manifest.items():
        require(len(record["fragments"]) == len(sources[qid]), f"{qid}: incomplete packet")
        for fragment, (_, sha256, page) in zip(record["fragments"], sources[qid]):
            require(fragment["page"] == page, f"{qid}: changed packet page")
            if sha256:
                require(digest(directory / fragment["image"]) == sha256, f"{qid}: changed packet image")
    return digest(directory / "input.json")


def freeze(batch, stage, questions, papers, agent):
    target = TEACHING / stage / f"{batch}.json"
    require(not target.exists(), f"Snapshot already exists: {target}")
    directory = PACKETS / batch / stage
    manifest = read_json(directory / "input.json")
    submission = read_json(directory / "submission.json")
    require(set(submission) == set(manifest), "Submission must cover every question in the packet")
    field = "problem" if stage == "blind" else "solution"
    sources = source_fingerprints(questions, submission, field)
    snapshot = {
        "agent": agent,
        "frozen_at": timestamp(),
        "packet_sha256": packet_fingerprints(directory, manifest, sources),
        "sources": sources,
        "entries": submission,
    }
    if stage == "blind":
        require(not (PACKETS / batch / "review" / "input.json").exists(),
                "Reference packet already existed before the blind freeze")
        for qid, record in manifest.items():
            for fragment in record["fragments"]:
                check_blind_fragment(qid, fragment)
        for qid, row in submission.items():
            validate_blind(qid, row)
    else:
        blind_path = TEACHING / "blind" / target.name
        blind = read_json(blind_path)
        require(set(submission) == set(blind["entries"]), "Review and blind scope differ")
        snapshot["blind_sha256"] = snapshot_digest(blind_path)
        for qid, row in submission.items():
            validate_review(qid, row, questions[qid], papers[questions[qid]["paper_id"]],
                            blind["entries"][qid])
    write_json(target, snapshot)
    print(f"{stage} freeze {batch}: {len(submission)} questions, SHA-256 {snapshot_digest(target)}")


def assemble(questions, papers):
    result = {}
    blind_snapshots = {}
    for path in sorted((TEACHING / "blind").glob("*.json")):
        batch = read_json(path)
        blind_snapshots[path.name] = batch, snapshot_digest(path)
        require(set(batch["entries"]) <= questions.keys(), f"{path.name}: unknown question")
        require(batch["sources"] == json_sources(questions, batch, "problem"),
                f"{path.name}: problem slices changed since blind freeze")
        for qid, blind in batch["entries"].items():
            require(qid not in result, f"{qid}: duplicate blind record")
            validate_blind(qid, blind)
            result[qid] = {
                "title": blind["title"],
                "blind": blind,
                "blind_frozen_at": batch["frozen_at"],
            }

    for path in sorted((TEACHING / "review").glob("*.json")):
        batch = read_json(path)
        require(path.name in blind_snapshots, f"{path.name}: blind freeze missing")
        blind, blind_hash = blind_snapshots[path.name]
        require(batch["blind_sha256"] == blind_hash, f"{path.name}: blind snapshot changed")
        require(batch["frozen_at"] >= blind["frozen_at"], f"{path.name}: review preceded blind freeze")
        require(batch["entries"].keys() == blind["entries"].keys(), f"{path.name}: inconsistent scope")
        require(batch["sources"] == json_sources(questions, batch, "solution"),
                f"{path.name}: reference slices changed since review freeze")
        for qid, review in batch["entries"].items():
            question = questions[qid]
            validate_review(qid, review, question, papers[question["paper_id"]], result[qid]["blind"])
            if "reference_page" in review:
                external = external_references()[question["paper_id"]]
                review = {
                    **review,
                    "reference": {"label": external["label"], "url": f'{external["url"]}#page={review["reference_page"]}'}
                }
            result[qid]["review"] = review
            result[qid]["review_frozen_at"] = batch["frozen_at"]
    for path in sorted((TEACHING / "followup").glob("*.json")):
        followup = read_json(path)
        reference = followup["reference"]
        source = ROOT / reference["path"]
        require(source.is_file() and digest(source) == reference["sha256"],
                f"{path.name}: supplemental reference changed")
        for qid, entry in followup["entries"].items():
            require(qid in result and "review" in result[qid], f"{qid}: initial review missing")
            previous = TEACHING / "review" / entry["previous_review_batch"]
            require(digest(previous) == entry["previous_review_sha256"],
                    f"{qid}: previous review changed")
            require(qid in read_json(previous)["entries"], f"{qid}: wrong previous review")
            require(followup["frozen_at"] >= result[qid]["review_frozen_at"],
                    f"{qid}: follow-up preceded initial review")
            require("followup" not in result[qid], f"{qid}: duplicate follow-up")
            pages = entry["reference_pages"]
            require(text_list(entry["checks"], 1) and pages and all(
                type(page) is int and 1 <= page <= reference["pages"] for page in pages),
                f"{qid}: supplemental checks or page references missing")
            question = {**questions[qid], "solution": {"resource_id": "supplemental"}}
            validate_review(qid, entry, question, papers[question["paper_id"]], result[qid]["blind"])
            result[qid]["followup"] = {
                **entry,
                "frozen_at": followup["frozen_at"],
                "reference": {"label": reference["label"],
                              "url": reference["path"] + f"#page={pages[0]}"},
            }
    guide_dir = TEACHING / "guide"
    if guide_dir.exists():
        for path in sorted(guide_dir.glob("*.json")):
            batch = read_json(path)
            generated_at = batch.get("generated_at")
            require(nonempty(generated_at), f"{path.name}: guide missing generated_at")
            entries = batch.get("entries") or {}
            require(set(entries) <= result.keys(), f"{path.name}: guide references unknown question")
            for qid, entry in entries.items():
                require("guide" not in result[qid], f"{qid}: duplicate guide record")
                validate_guide(qid, entry)
                result[qid]["guide"] = entry
                result[qid]["guide_updated_at"] = generated_at
    return result


def json_sources(questions, snapshot, field):
    fingerprints = source_fingerprints(questions, snapshot["entries"], field)
    return {qid: [list(row) for row in rows] for qid, rows in fingerprints.items()}


def load_catalog():
    data = read_json(ROOT / "catalog" / "catalog.json")
    return ({row["id"]: row for row in data["questions"]},
            {row["id"]: row for row in data["papers"]})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("blind", "review"))
    parser.add_argument("batch")
    parser.add_argument("agent")
    args = parser.parse_args()
    if not args.batch.replace("-", "").replace("_", "").isalnum():
        parser.error("Invalid batch name")
    freeze(args.batch, args.stage, *load_catalog(), args.agent)


if __name__ == "__main__":
    main()
