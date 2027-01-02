#!/usr/bin/env python3
"""Compare SciPy reconstruction with the separately generated mpmath grid.

This evaluates the independent review's declared parameters; the two original
grids intentionally differ. Both implementations share the mathematical model.
"""
import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from reproduce import numeric_force, relative

HERE = Path(__file__).resolve().parent


def convert_case(source):
    name, b = source["id"], float(source["b"])
    if name.startswith("constant_"):
        return {"family": "power", "p": 0, "b": b}
    if name.startswith("proportional_"):
        return {"family": "power", "p": 1, "b": b}
    if name.startswith("additive_"):
        return {"family": "additive", "b": b}
    if name == "power_minus_half":
        return {"family": "power", "p": float(source["p"]), "b": b}
    if name == "power_two":
        return {"family": "power", "p": float(source["p"]), "b": b}
    if name.startswith("radiation_stream_"):
        return {"family": "radiation", "a": float(source["a"]), "bath": float(source["u_background"]), "outer_radius": float(source["R_outer"]), "b": b}
    if name.startswith("radiation_bath_"):
        return {"family": "radiation", "a": float(source["a"]), "bath": float(source["u_background"]), "b": b}
    raise ValueError("Unknown independent case " + name)


def main(output):
    spec = json.loads((HERE / "specification.json").read_text())
    review_grid = HERE / "independent_review" / "results" / "grid.csv"
    review_spec = json.loads((HERE / "independent_review" / "test_spec.json").read_text())
    review_cases = {case["id"]: case for case in review_spec["cases"]}
    rows = []
    with review_grid.open() as handle:
        for row in csv.DictReader(handle):
            case = convert_case(review_cases[row["case"]])
            if case["b"] != float(row["b"]):
                raise ValueError("Boundary value differs between review specification and output")
            mass, radius = float(row["mass"]), float(row["r"])
            x, kappa, derivative, force = numeric_force(case, mass, radius, spec)
            rows.append({"case": row["case"], "mass": mass, "radius": radius, "field_relative_difference": relative(-x, float(row["theta"])), "kappa_relative_difference": relative(kappa, float(row["kappa"])), "derivative_relative_difference": relative(derivative, float(row["theta_prime_numeric"])), "force_relative_difference": relative(force, float(row["force_numeric"]))})
    maxima = {key: max(row[key] for row in rows) for key in rows[0] if key.endswith("difference")}
    field_limit, derivative_limit = 2e-10, 5e-6
    checks = {key: value <= (derivative_limit if key.startswith(("derivative", "force")) else field_limit) for key, value in maxima.items()}
    checks["expected_grid_size"] = len(rows) == 216
    output.mkdir(parents=True, exist_ok=True)
    with (output / "comparison.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    summary = {"executed_utc": datetime.now(timezone.utc).isoformat(), "grid_comparisons": len(rows), "maxima": maxima, "thresholds": {"field_and_kappa": field_limit, "derivative_and_force": derivative_limit}, "checks": checks, "all_passed": all(checks.values()), "independent_grid_sha256": hashlib.sha256(review_grid.read_bytes()).hexdigest(), "comparison_code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "interpretation": "Cross-implementation agreement for a shared synthetic model, not an empirical replication. The primary run is evaluated at the independent review's separate grid and parameters."}
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if summary["all_passed"] else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "rerun-cross-comparison")
    args = parser.parse_args()
    raise SystemExit(main(args.output))
