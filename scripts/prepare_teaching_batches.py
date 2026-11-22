"""Prepare isolated question packets for work that has not reached the blind freeze."""
from collections import Counter, defaultdict

from teaching import assemble, load_catalog
from teaching_packets import (
    PACKETS,
    check_blind_fragment,
    make_packet,
    read_json,
    shares_combined_slice,
    write_json,
)


def main():
    questions, papers = load_catalog()
    started = set(assemble(questions, papers))
    packets = {}
    for manifest in sorted(PACKETS.glob("*/blind/input.json")):
        for qid, record in read_json(manifest).items():
            question = questions.get(qid)
            if question and qid not in started and not shares_combined_slice(question):
                expected = [segment["page"] for segment in question["problem"]["segments"]]
                pages = [fragment["page"] for fragment in record["fragments"]]
                if pages != expected:
                    raise ValueError(f"{manifest}: source boundaries changed for {qid}; retire this packet")
                for fragment in record["fragments"]:
                    check_blind_fragment(qid, fragment)
                packets[qid] = manifest.parents[1].name

    pending = defaultdict(list)
    blocked = {}
    for qid, question in questions.items():
        if qid in started or qid in packets:
            continue
        if shares_combined_slice(question):
            blocked[qid] = "题答切片相同"
            continue
        pending[question["paper_id"]].append(question)

    for paper_id, items in pending.items():
        batches = []
        size = 30 if paper_id.endswith("-national-i") else 3
        for question in sorted(items, key=lambda row: row["number"]):
            if (not batches or len(batches[-1]) == size or
                    batches[-1][-1]["number"] + 1 != question["number"]):
                batches.append([])
            batches[-1].append(question)
        for batch in batches:
            name = f'{paper_id.lower()}-q{batch[0]["number"]:02}-{batch[-1]["number"]:02}'
            make_packet(name, "blind", batch)
            for question in batch:
                packets[question["id"]] = name

    write_json(PACKETS / "ready.json", {"question_packets": packets, "awaiting_clean_source": blocked})
    print("Prepared or reused", len(packets), "question inputs across", len(set(packets.values())), "batches.")
    print("Question/answer slices still shared:", dict(Counter(questions[qid]["paper_id"] for qid in blocked)))
    assert len(started) + len(packets) + len(blocked) == len(questions)


if __name__ == "__main__":
    main()
