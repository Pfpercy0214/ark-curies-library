#!/usr/bin/env python3
"""Fresh R1 reconstruction: synthetic exterior tests, not the missing original run.

Run: python3 reproduce.py --output /path/to/new/results
Dependencies: numpy, scipy. Does not read galaxy observations or make network calls.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import platform
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent


def closed_field(case, mass, radius):
    """Return x=-theta, kappa, and signed inward acceleration."""
    b = case["b"]
    family = case["family"]
    if family == "power":
        p = case["p"]
        x = (b ** (p + 1) + (p + 1) * mass / radius) ** (1 / (p + 1))
        kappa = x ** p
    elif family == "additive":
        h0 = 1 + b
        increment = (2 * mass / radius) / (h0 + math.sqrt(h0 * h0 + 2 * mass / radius))
        x = b + increment
        kappa = 1 + x
    else:
        a, bath = case["a"], case["bath"]
        if bath == 0:
            if radius >= case["outer_radius"]:
                raise ValueError("Streaming field requires r < finite outer radius")
            integral = math.log(case["outer_radius"] / radius) / math.sqrt(a)
        else:
            integral = math.asinh(math.sqrt(a / bath) / radius) / math.sqrt(a)
        x = math.sqrt(b * b + 2 * mass * integral)
        kappa = x * math.sqrt(a / radius ** 2 + bath)
    return x, kappa, -mass * x / (kappa * radius ** 2)


def numeric_field(case, mass, radius, spec):
    b = case["b"]
    params = spec["numerical_methods"]
    settings = {"epsabs": params["quad_epsabs"], "epsrel": params["quad_epsrel"], "limit": 200}
    if case["family"] == "radiation":
        # t=1/s maps the infinite outer boundary to t=0 without a truncated tail.
        low = 0 if case["bath"] > 0 else 1 / case["outer_radius"]
        integral = quad(lambda t: 1 / math.sqrt(case["a"] * t * t + case["bath"]), low, 1 / radius, **settings)[0]
        return math.sqrt(b * b + 2 * mass * integral)
    if case["family"] == "additive":
        stiffness = lambda x: 1 + x
    else:
        stiffness = lambda x: x ** case["p"]
    target = mass / radius
    def residual(x):
        return quad(stiffness, b, x, **settings)[0] - target
    high = max(1, b + 1)
    while residual(high) < 0:
        high *= 2
    return brentq(residual, b, high, xtol=np.nextafter(0.0, 1.0), rtol=params["root_rtol"])


def numeric_force(case, mass, radius, spec):
    x = numeric_field(case, mass, radius, spec)
    h = spec["numerical_methods"]["relative_step"] * radius
    values = [-numeric_field(case, mass, radius + offset * h, spec) for offset in (-2, -1, 1, 2)]
    derivative = (values[0] - 8 * values[1] + 8 * values[2] - values[3]) / (12 * h)
    if case["family"] == "power":
        kappa = x ** case["p"]
    elif case["family"] == "additive":
        kappa = 1 + x
    else:
        kappa = x * math.sqrt(case["a"] / radius ** 2 + case["bath"])
    return x, kappa, derivative, -x * derivative


def relative(actual, expected):
    return abs(actual - expected) / max(abs(expected), 1e-300)


def run(output):
    started = datetime.now(timezone.utc).isoformat()
    timer = time.perf_counter()
    spec_bytes = (HERE / "specification.json").read_bytes()
    spec = json.loads(spec_bytes)
    output.mkdir(parents=True, exist_ok=True)
    checks = []
    rows = []

    def check(name, observed, limit, relation="<=", detail=""):
        passed = observed <= limit if relation == "<=" else observed >= limit
        checks.append({"name": name, "observed": float(observed), "limit": float(limit), "relation": relation, "passed": bool(passed), "detail": detail})

    for case in spec["cases"]:
        for mass in spec["masses"]:
            for log_radius in spec["radii_log10"]:
                radius = 10 ** log_radius
                x_ref, k_ref, g_ref = closed_field(case, mass, radius)
                x, kappa, derivative, force = numeric_force(case, mass, radius, spec)
                field_error = relative(x, x_ref)
                flux_error = relative(radius * radius * kappa * derivative, mass)
                force_error = relative(force, g_ref)
                rows.append({"case": case["name"], "mass": mass, "radius": radius, "theta_closed": -x_ref, "theta_numeric": -x, "kappa_numeric": kappa, "theta_prime_numeric": derivative, "g_closed": g_ref, "g_numeric": force, "field_relative_error": field_error, "flux_relative_error": flux_error, "force_relative_error": force_error})
        selected = [row for row in rows if row["case"] == case["name"]]
        for quantity in ("field", "flux", "force"):
            key = quantity + "_relative_error"
            check(case["name"] + ":" + quantity, max(row[key] for row in selected), spec["acceptance"][key])

    # Radius and source-mass scalings from the computed finite-difference force.
    for name in ("constant_zero", "linear_zero", "power_minus_half", "power_two"):
        case = next(c for c in spec["cases"] if c["name"] == name)
        p = case["p"]
        selected = [r for r in rows if r["case"] == name and r["mass"] == 1]
        slope_r = np.polyfit(np.log([r["radius"] for r in selected]), np.log([-r["g_numeric"] for r in selected]), 1)[0]
        selected = [r for r in rows if r["case"] == name and r["radius"] == 1]
        slope_m = np.polyfit(np.log([r["mass"] for r in selected]), np.log([-r["g_numeric"] for r in selected]), 1)[0]
        check(name + ":radius_exponent", abs(slope_r + (p + 3) / (p + 1)), spec["acceptance"]["slope_absolute_error"], detail=f"measured={slope_r:.16g}")
        check(name + ":mass_exponent", abs(slope_m - 2 / (p + 1)), spec["acceptance"]["slope_absolute_error"], detail=f"measured={slope_m:.16g}")

    # Check a nonconstant positive floor using a separate exterior radial integral.
    ratios = []
    for mass in spec["masses"]:
        for exponent in spec["radii_log10"]:
            r = 10 ** exponent
            # kappa(s)=1+3/(1+s), always >=1, tends to 1.
            x = mass * quad(lambda t: 1 / (1 + 3 * t / (1 + t)), 0, 1 / r, epsabs=1e-13, epsrel=1e-12)[0]
            force = mass * x / ((1 + 3 / (1 + r)) * r * r)
            ratios.append(force / (mass * mass / r ** 3))
    check("variable_floor:upper_envelope", max(ratios), 1 + spec["acceptance"]["floor_envelope_relative_slack"])

    # Finite-radius asymptotic checks; analytic proofs are in REPORT.md.
    case_by_name = {c["name"]: c for c in spec["cases"]}
    for name in ("constant_zero", "additive_zero"):
        g = -closed_field(case_by_name[name], 1, 1e8)[2]
        check(name + ":far_r_cubed", abs(g * 1e24 - 1), 5e-8)
    for name in ("constant_background", "additive_background"):
        case = case_by_name[name]
        b = case["b"]
        expected = b if name.startswith("constant") else b / (1 + b)
        g = -closed_field(case, 1, 1e8)[2]
        check(name + ":far_r_squared", abs(g * 1e16 / expected - 1), 5e-8)

    for prefix in ("stream", "bath"):
        differences = []
        for mass in spec["masses"]:
            for exponent in spec["radii_log10"]:
                r = 10 ** exponent
                g0 = numeric_force(case_by_name[prefix + "_zero"], mass, r, spec)[3]
                gb = numeric_force(case_by_name[prefix + "_background"], mass, r, spec)[3]
                differences.append(relative(g0, gb))
        check(prefix + ":field_background_cancels_from_force", max(differences), 1e-5)
    stream = case_by_name["stream_zero"]
    r = 3.0
    larger = dict(stream, outer_radius=stream["outer_radius"] * math.e)
    x1 = numeric_field(stream, 1, r, spec)
    x2 = numeric_field(larger, 1, r, spec)
    check("stream:log_outer_boundary_increment", abs((x2 * x2 - x1 * x1) - 2 / math.sqrt(stream["a"])), 2e-10)
    bath = case_by_name["bath_zero"]
    g = -closed_field(bath, 1, 1e8)[2]
    check("bath:far_inverse_square_coefficient", abs(g * 1e16 * math.sqrt(bath["bath"]) - 1), 1e-10)

    # Deliberately wrong hypotheses must be rejected, not silently counted as passes.
    constant = case_by_name["constant_zero"]
    radius_ratio = abs(numeric_force(constant, 1, 2, spec)[3] / numeric_force(constant, 1, 1, spec)[3])
    mass_ratio = abs(numeric_force(constant, 2, 1, spec)[3] / numeric_force(constant, 1, 1, spec)[3])
    check("wrong_control:constant_floor_is_inverse_square_rejected", abs(radius_ratio - 0.25), 0.1, ">=", f"actual ratio={radius_ratio:.16g}; wrong target=0.25")
    check("wrong_control:constant_floor_is_mass_linear_rejected", abs(mass_ratio - 2), 1, ">=", f"actual ratio={mass_ratio:.16g}; wrong target=2")

    with (output / "grid.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    (output / "checks.json").write_text(json.dumps(checks, indent=2) + "\n")
    summary = {
        "run_id": spec["run_id"], "reconstruction": True,
        "started_utc": started, "completed_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": time.perf_counter() - timer,
        "grid_evaluations": len(rows), "formulations": len(spec["cases"]),
        "checks_passed": sum(c["passed"] for c in checks), "checks_total": len(checks),
        "max_field_relative_error": max(r["field_relative_error"] for r in rows),
        "max_flux_relative_error": max(r["flux_relative_error"] for r in rows),
        "max_force_relative_error": max(r["force_relative_error"] for r in rows),
        "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
        "specification_sha256": hashlib.sha256(spec_bytes).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "interpretation": "Synthetic mathematical and numerical checks only. No independent empirical validation. Original missing run counts are not reused."
    }
    (output / "execution.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0 if all(c["passed"] for c in checks) else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "rerun-results")
    arguments = parser.parse_args()
    raise SystemExit(run(arguments.output))
