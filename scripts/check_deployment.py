"""Compare a live static deployment with a clean local build."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urljoin

import requests


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="https://owen-liuyuxuan.github.io/chemistry_competitions/")
    parser.add_argument("--dist", type=Path, default=ROOT / "dist")
    parser.add_argument("--revision", help="Expected full Git commit; otherwise use the local build metadata")
    args = parser.parse_args()
    local = json.loads((args.dist / "data/build.json").read_text(encoding="utf-8"))
    expected = args.revision or local["source_revision"]
    if not expected or local["source_dirty"] is not False:
        raise ValueError("Build from a clean Git checkout before verifying a deployment")
    if local["source_revision"] != expected:
        raise ValueError("Local build is from a different commit than --revision")
    base = args.base_url.rstrip("/") + "/"
    session = requests.Session()

    def get(path, stream=False):
        response = session.get(urljoin(base, path), params={"revision": expected},
                               timeout=30, stream=stream)
        response.raise_for_status()
        return response

    paths = ("index.html", "app.js", "style.css", "data/catalog.json",
             "data/teaching.json", "data/build.json")
    for path in paths:
        with get(path) as response:
            remote = response.content
        if hashlib.sha256(remote).digest() != hashlib.sha256((args.dist / path).read_bytes()).digest():
            raise ValueError(f"Deployed file differs from local build: {path}")
        print(f"MATCH {path}")
    if local["student_guides"] != local["questions"]:
        raise ValueError("Student-guide coverage is incomplete")

    catalog = json.loads((args.dist / "data/catalog.json").read_text(encoding="utf-8"))
    question = catalog["questions"][0]
    paired = next(row for row in catalog["questions"] if row.get("solution"))
    image_paths = [question["problem"]["segments"][0]["image"],
                   paired["solution"]["segments"][0]["image"]]
    for path in image_paths:
        with get(path) as response:
            if hashlib.sha256(response.content).digest() != hashlib.sha256((args.dist / path).read_bytes()).digest():
                raise ValueError(f"Deployed image differs from local build: {path}")
        print(f"MATCH {path}")
    pdf = next(row["local_path"] for row in catalog["resources"]
               if (row.get("local_path") or "").lower().endswith(".pdf"))
    with get(pdf, stream=True) as response:
        if not next(response.iter_content(chunk_size=1024), b"").startswith(b"%PDF-"):
            raise ValueError(f"Original PDF is not served as a PDF: {pdf}")
    print(f"PDF OK {pdf}")
    print(f"PASS: {expected}; {local['student_guides']}/{local['questions']} guides; live files match clean build.")


if __name__ == "__main__":
    main()
