"""Build the portable static archive served locally and by GitHub Pages."""
import json
from pathlib import Path
import shutil
import subprocess

from teaching import assemble, load_catalog, write_json


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist"


def source_version():
    try:
        revision = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
        ).strip()
        status = subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=ROOT, text=True
        )
        return revision, bool(status.strip())
    except (OSError, subprocess.CalledProcessError):
        return None, None


def main():
    data = OUTPUT / "data"
    data.mkdir(parents=True, exist_ok=True)
    # Older Windows checkouts can retain CRLF even when the Git tree is clean.
    for source, target in (
        (ROOT / "web/index.html", OUTPUT / "index.html"),
        (ROOT / "web/style.css", OUTPUT / "style.css"),
        (ROOT / "web/app.js", OUTPUT / "app.js"),
        (ROOT / "catalog/catalog.json", data / "catalog.json"),
    ):
        target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")

    teaching = assemble(*load_catalog())
    write_json(data / "teaching.json", teaching)
    revision, dirty = source_version()
    write_json(data / "build.json", {
        "source_revision": revision,
        "source_dirty": dirty,
        "repository": "https://github.com/Owen-Liuyuxuan/chemistry_competitions",
        "questions": len(teaching),
        "student_guides": sum("guide" in row for row in teaching.values()),
        "reviews": sum("review" in row for row in teaching.values()),
    })

    resources = json.loads((ROOT / "catalog/resources.json").read_text(encoding="utf-8"))
    for row in resources:
        if path := row.get("local_path"):
            destination = OUTPUT / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / path, destination)

    images = OUTPUT / "derived"
    if images.exists():
        shutil.rmtree(images)
    shutil.copytree(ROOT / "derived", images)
    (OUTPUT / ".nojekyll").touch()
    print("Built", OUTPUT)


if __name__ == "__main__":
    main()
