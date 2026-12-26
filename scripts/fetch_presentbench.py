"""Download only three SlideDuet tasks and separate the generation inputs.
Python 3.9+ • run from repository root: python scripts/fetch_presentbench.py
Original sources retain their terms. Task prompts and rubrics by Chen et al.,
PresentBench, CC BY-NC 4.0. https://huggingface.co/datasets/PresentBench/PresentBench
"""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
import shutil

REVISION = "3c6e01f563165d3a364a459f9777cd7286f42cd8"
URL = "https://huggingface.co/datasets/PresentBench/PresentBench/resolve/" + REVISION + "/"
CASES = {
    "ACA": ("academia/CVPR_2023/Canonical_Fields_Self-Supervised_Learning_of_Pose-Canonicalized_Neural_Fields",
            "1426792366a33ce60e7206178861a3cacfa0cef02731e0898a26c37130f01995"),
    "ECO": ("economics/Alphabet_Investor_Relations/2024q1",
            "314881a72319fadddcf44a57ba4b186d2d3570daa5e837b1116a6dc7b0bad4ed"),
    "EDU": ("education/CSAPP-Lectures_2015Fall/Lecture01",
            "93419ee7df0fe8e2abc41d14501cf91ea1e4a13bd436d01d56d59a1afe605220"),
}


def files():
    for code, (case, checksum) in CASES.items():
        domain = case.split("/")[0]
        yield code, case + "/material.pdf", checksum
        for name in ("instructions.md", "judge_prompt.json", "statistics.yaml"):
            yield code, case + "/generation_task/" + name, None
        for name in ("common_judge_prompt.json", "judge_weights.yaml"):
            yield code, domain + "/" + name, None


def download(url):
    request = Request(url, headers={"User-Agent": "SlideDuet/1.0"})
    with urlopen(request, timeout=90) as response:
        return response.read()


def prepare(target, fetch=download):
    if target.exists():
        raise FileExistsError(f"Choose an unused folder with --out. Already exists: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    report = {"revision": REVISION, "files": []}
    with TemporaryDirectory(dir=target.parent) as tmp:
        stage = Path(tmp) / "cases"
        for code, rel, expected in files():
            print(code, rel, flush=True)
            data = fetch(URL + rel)
            digest = hashlib.sha256(data).hexdigest()
            if not data or data.lstrip().lower().startswith((b"<!doctype html", b"<html")):
                raise ValueError("No usable response for " + rel)
            if expected and (digest != expected or not data.startswith(b"%PDF-")):
                raise ValueError("PDF checksum mismatch for " + rel)
            if rel.endswith(".json") and not isinstance(json.loads(data), dict):
                raise ValueError("Invalid rubric " + rel)
            path = stage / "pb" / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            if path.name in {"material.pdf", "instructions.md"}:
                dest = stage / "input" / code
                dest.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, dest / path.name)
            report["files"].append({"path": rel, "sha256": digest, "case": code})
        (stage / "manifest.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        if target.exists():
            raise FileExistsError(target)
        stage.rename(target)
    print("Verified. Give each generation agent only its subfolder in", target / "input")
    print("Keep the full dataset and scoring keys private in", target / "pb")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("private/presentbench-three"))
    parser.add_argument("--list", action="store_true", help="Print URLs without downloading")
    args = parser.parse_args()
    if args.list:
        for _, path, _ in files():
            print(URL + path)
    else:
        prepare(args.out)
