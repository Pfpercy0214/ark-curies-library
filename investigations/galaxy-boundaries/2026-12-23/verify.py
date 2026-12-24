"""Check package bytes and recompute summary statistics from the saved rows."""
import csv
from collections import defaultdict
from hashlib import sha256
import json
from math import isclose
from pathlib import Path
from statistics import median
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "replay" / "results"


def require(value, why):
    if not value:
        raise ValueError(why)


def close(actual, expected, name):
    require(isclose(actual, expected, rel_tol=1e-11, abs_tol=1e-13),
            f"{name} differs ({actual!r} versus {expected!r})")


def rows(filename):
    with (RESULTS / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split("  ", 1)
        require(sha256((ROOT / name).read_bytes()).hexdigest() == expected, name)
    with ZipFile(ROOT / "ARK_Galaxy_Boundary_Check.zip") as archive:
        expected = {str(p.relative_to(ROOT / "replay").as_posix())
                    for p in (ROOT / "replay").rglob("*")
                    if p.is_file() and "__pycache__" not in p.parts}
        members = set(archive.namelist())
        require(len(members) == len(archive.namelist()) == 13, "ZIP member count")
        require(members <= expected, "Missing unpacked file")
        for member in members:
            require(archive.read(member) == (ROOT / "replay" / member).read_bytes(), member)

    summary = json.loads((RESULTS / "summary.json").read_text())
    endpoints = rows("endpoints.csv")
    require(len(endpoints) == len({r["galaxy"] for r in endpoints}) == 175, "endpoint count")
    require(sum(int(r["n"]) for r in endpoints) == 3391, "input count")
    require(all(float(r["last_target_kms"]) > 1 > float(r["last_pred_kms"])
                and int(r["last_scored"]) == 0 for r in endpoints), "endpoint mask")
    eligible = {r["galaxy"] for r in endpoints if int(r["n"]) >= 15}
    require(len(eligible) == 84, "sample size")
    groups = defaultdict(lambda: defaultdict(list))
    max_error = 0.0
    for r in rows("by_radius.csv"):
        groups[r["cut_fraction"]][r["galaxy"]].append(r)
        max_error = max(max_error, abs(float(r["carried_kms"]) - float(r["original_kms"])))
    close(max_error, summary["max_carry_discrepancy_kms"], "carry discrepancy")
    require(max_error < 5.41e-12, "carry tolerance")
    require(set(groups) == {"0.7", "0.8", "0.9"}, "cuts")
    reference = None
    for cut, sample in sorted(groups.items(), reverse=True):
        require(set(sample) == eligible, "galaxy membership")
        pairs = {(g, r["r_kpc"]) for g, points in sample.items() for r in points}
        require(len(pairs) == sum(map(len, sample.values())) == 1604, "radial pairs")
        if reference is None:
            reference = pairs
        require(pairs == reference, "radial match")
        for method, col in (("rerun", "rerun_kms"), ("reset", "reset_only_kms")):
            value = median(median(abs(float(r[col]) - float(r["original_kms"])) for r in points)
                           for points in sample.values())
            close(value, summary["cuts"][cut][method]["q25_median_q75_abs_kms"][1], method)
            print(f"{cut}  {method:<5}  {value:.6f} km/s")
    controls = rows("guard_same_grid.csv")
    require(len(controls) == 84 and {r["galaxy"] for r in controls} == eligible, "guard sample")
    guard = json.loads((RESULTS / "guard_summary.json").read_text())
    observed = [float(r["data_ratio"]) for r in controls]
    flat = [float(r["flat_ratio"]) for r in controls]
    paired = [a/b for a, b in zip(observed, flat)]
    close(median(observed), guard["data_median"], "observed")
    close(median(flat), guard["matched_grid_flat_median"], "matched control")
    close(median(paired), guard["median_paired_ratio"], "paired")
    require(sum(x > 1 for x in paired) == guard["n_data_above_flat"] == 51, "paired count")
    print("Verified checksums, ZIP contents, endpoints, matched radii and V9.5 controls.")


if __name__ == "__main__":
    main()
