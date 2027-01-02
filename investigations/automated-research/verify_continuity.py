"""Check a local automated-research checkout without writing or running archived code."""
import hashlib
import json
import re
import zipfile
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(ok, label):
    if not ok:
        raise ValueError(label)


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def check_manifest(folder):
    folder = folder.resolve()
    expected = set()
    for row in (folder / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = row.split(maxsplit=1)
        item = (folder / name.lstrip("*")).resolve()
        require(folder in item.parents and item not in expected, f"Invalid entry {name}")
        require(hashlib.sha256(item.read_bytes()).hexdigest() == digest, f"Digest mismatch {item}")
        expected.add(item)
    require(expected, f"Empty manifest {folder}")
    actual = {p.resolve() for p in folder.rglob("*") if p.is_file() and
              p != folder / "SHA256SUMS" and "__pycache__" not in p.parts}
    require(actual == expected, f"Manifest inventory mismatch {folder}")
    return len(expected)


def main():
    research = read("CHECKPOINT.json")
    attempts = read("RUNNING_STATE.json")
    literature = read("literature/CHECKPOINT.json")
    index = (ROOT / "RESEARCH_INDEX.md").read_text(encoding="utf-8")
    require(attempts["accepted_checkpoint_revision"] == research["revision"], "Revisions diverge")
    accepted = research["accepted_research_through"]
    require(attempts["last_completed_research"] == accepted, "Attempt mismatch")
    require(accepted == research["completed"][-1]["id"], "History mismatch")
    require(accepted in index and research["next_ready_question"]["id"] in index, "Research handoff")
    for step in research["completed"]:
        if "record" in step:
            record = ROOT / step["record"]
            require(record.is_file(), "Missing record " + step["id"])
            require((record.parent / "SHA256SUMS").is_file(), "Missing research manifest")
    for ref in re.findall(r"\]\(([^)]+)\)", index):
        if "://" not in ref and not ref.startswith("#"):
            require((ROOT / ref.split("#")[0]).exists(), "Broken index link " + ref)
    trial = research["trial"]
    start = date.fromisoformat(trial["planned_dates"][0])
    stop = date.fromisoformat(trial["authorized_through_local_date"])
    dates = [start + timedelta(days=i) for i in range((stop-start).days+1)]
    slots = [d.isoformat() for d in dates if d.weekday() in (0, 2, 4)]
    require(slots == trial["planned_dates"] and slots[-1] == trial["last_planned_session"], "Dates")
    require(not trial["automatic_extension_authorized"], "Expiry")
    entries = literature["records"]
    require(literature["last_completed_shortlist"] == entries[-1]["date"], "Latest literature")
    require(literature["last_covered_local_date"] == entries[-1]["coverage_end"], "Coverage end")
    keys = set()
    boundary = None
    for entry in entries:
        require(entry["date"] not in keys, "Duplicate literature date")
        keys.add(entry["date"])
        require(boundary is None or entry["coverage_start"] <= boundary, "Unreported coverage gap")
        require(entry["coverage_end"] >= entry["coverage_start"], "Reversed coverage")
        boundary = entry["coverage_end"]
        target = ROOT / "literature" / entry["record"]
        require((target.parent / "SHA256SUMS").is_file(), "Missing literature manifest")
        require(target.is_file() and "literature/" + entry["record"] in index, "Literature handoff")
    require((ROOT / "backfill/2026-12-14-r0/SHA256SUMS").is_file(), "Missing R0 export manifest")
    total = 0
    for path in ("runs", "literature", "backfill"):
        for manifest in (ROOT / path).glob("*/SHA256SUMS"):
            total += check_manifest(manifest.parent)
    with zipfile.ZipFile(ROOT / "backfill/2026-12-14-r0/ARK_R0_Scientific_Record.zip") as archive:
        lines = archive.read("analysis/SHA256SUMS").decode().splitlines()
        require(len(lines) == 53, "R0 manifest count")
        for line in lines:
            digest, name = line.split(maxsplit=1)
            require(hashlib.sha256(archive.read("analysis/"+name)).hexdigest() == digest, "R0 " + name)
    print(f"Research through {accepted}, next {research['next_ready_question']['id']}. "
          f"{len(slots)} research dates through {slots[-1]}. "
          f"{len(entries)} literature records through {boundary}. "
          f"{total} manifest entries and 53 R0 analysis hashes verified.")


if __name__ == "__main__":
    main()
