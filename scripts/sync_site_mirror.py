"""Refresh the existing lightweight Sites mirror from a verified local build."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from teaching_packets import ROOT, read_json, write_json

ASSET_BASE = "https://owen-liuyuxuan.github.io/chemistry_competitions/"


def refresh(checkout):
    source = ROOT / "dist"
    target = checkout / "dist"
    config_path = Path(".openai/hosting.json")
    if read_json(checkout / config_path) != read_json(ROOT / config_path):
        raise ValueError("Selected checkout does not match the Chemistry Atlas Site")
    catalog = read_json(source / "data" / "catalog.json")
    public_catalog = json.loads(subprocess.check_output(
        ["git", "show", "origin/main:catalog/catalog.json"], cwd=ROOT
    ))
    public_images = {
        segment["image"]: segment["sha256"]
        for question in public_catalog["questions"]
        for role in ("problem", "solution")
        for segment in (question.get(role) or {}).get("segments", [])
    }
    public_originals = {
        row["local_path"]: row["sha256"] for row in public_catalog["resources"] if row.get("local_path")
    }

    def asset_url(path, sha256, published):
        if published.get(path) == sha256:
            return urljoin(ASSET_BASE, path)
        destination = target / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / path, destination)
        return path

    for question in catalog["questions"]:
        for role in ("problem", "solution"):
            for segment in (question.get(role) or {}).get("segments", []):
                segment["image"] = asset_url(segment["image"], segment["sha256"], public_images)
    for resource in catalog["resources"]:
        if resource.get("local_path"):
            path = resource["local_path"]
            resource["local_path"] = asset_url(path, resource["sha256"], public_originals)

    # Follow-up citations point directly into the archive, outside the catalog URLs.
    for entry in read_json(source / "data/teaching.json").values():
        for stage in ("review", "followup"):
            citation = entry.get(stage, {}).get("reference", {}).get("url", "")
            if citation.startswith("originals/"):
                path = urlsplit(citation).path
                destination = target / path
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source / path, destination)

    for path in ("index.html", "app.js", "style.css", "data/teaching.json", "data/build.json"):
        shutil.copy2(source / path, target / path)
    write_json(target / "data" / "catalog.json", catalog)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    refresh(parser.parse_args().checkout)


if __name__ == "__main__":
    main()
