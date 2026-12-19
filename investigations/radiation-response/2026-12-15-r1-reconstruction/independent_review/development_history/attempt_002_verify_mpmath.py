"""Fresh independent numerical check for the reconstructed ARK R1 audit.

Run: python verify_mpmath.py

The numerical route integrates and inverts stiffness before differentiating
the field. Closed forms appear only in the separate comparison functions.
All quantities in this program are explicitly dimensionless.
"""

from __future__ import annotations

import csv
from datetime import datetime, timezone
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import platform
import sys
import time

import mpmath as mp


ROOT = Path(__file__).resolve().parent
SPEC_PATH = ROOT / "test_spec.json"
SPEC = json.loads(SPEC_PATH.read_text())
mp.mp.dps = SPEC["arithmetic_decimal_digits"]
REL_STEP = mp.mpf(SPEC["finite_difference_relative_step"])
ROOT_TOL = mp.mpf(SPEC["root_relative_residual_tolerance"])
STATS = {"field_solutions": 0, "root_iterations": 0, "max_root_iterations": 0,
         "max_scaled_root_residual": mp.mpf("0")}


def num(value):
    return mp.mpf(str(value))


def show(value):
    return mp.nstr(value, 50)


def relative_error(value, reference):
    if reference == 0:
        return abs(value - reference)
    return abs((value - reference) / reference)


def intrinsic_stiffness(case, x):
    kind = case["kind"]
    if kind == "constant":
        return mp.mpf(1)
    if kind in {"proportional", "radiation"}:
        return x
    if kind == "additive":
        return 1 + x
    if kind == "power":
        return x ** num(case["p"])
    raise ValueError(kind)


def stiffness_integral(case, b, x):
    """Numerical integral from b to x, without using an antiderivative."""
    if x == b:
        return mp.mpf(0)
    if x < b:
        raise ValueError("The attractive-source root must satisfy x >= b.")
    if case["kind"] == "power" and num(case["p"]) < 0 and b == 0:
        # y=x*t^2 regularizes the integrable endpoint for p=-1/2.
        return mp.quad(lambda t: 2*x*t*intrinsic_stiffness(case, x*t*t),
                       [0, 1], method="gauss-legendre")
    width = x - b
    return width * mp.quad(lambda t: intrinsic_stiffness(case, b + width*t),
                          [0, 1], method="gauss-legendre")


@lru_cache(maxsize=None)
def radiation_integral(a, u_background, radius, outer_radius):
    """Integral of 1/(r^2*f(r)) by s=1/r, using numerical quadrature."""
    s = 1 / radius
    if u_background == 0:
        if outer_radius <= radius:
            raise ValueError("A finite streaming boundary must exceed the test radius.")
        lo, hi = mp.log(1 / outer_radius), mp.log(s)
        # Log coordinates avoid a near-singular lower endpoint. The integrand
        # is evaluated from f; the logarithmic antiderivative is not used.
        return mp.quad(lambda y: mp.exp(y) / mp.sqrt(a * mp.exp(2*y)),
                       [lo, hi], method="gauss-legendre")
    return s * mp.quad(lambda t: 1 / mp.sqrt(a*(s*t)**2 + u_background),
                       [0, 1], method="gauss-legendre")


def solve_field_magnitude(case, mass, radius):
    """Solve H(x)-H(b)=M/r, or M times the radiation integral, numerically."""
    b = num(case["b"])
    if case["kind"] == "radiation":
        a, u_background = num(case["a"]), num(case["u_background"])
        outer_radius = num(case.get("R_outer", "0"))
        rhs = mass * radiation_integral(a, u_background, radius, outer_radius)
    else:
        rhs = mass / radius
    lo, hi = b, b + 1
    while stiffness_integral(case, b, hi) < rhs:
        hi = b + 2*(hi-b)
    x = (lo+hi)/2
    for iteration in range(1, SPEC["root_max_iterations"] + 1):
        residual = stiffness_integral(case, b, x) - rhs
        scaled_residual = abs(residual)/(1+abs(rhs))
        if scaled_residual <= ROOT_TOL:
            STATS["field_solutions"] += 1
            STATS["root_iterations"] += iteration
            STATS["max_root_iterations"] = max(STATS["max_root_iterations"], iteration)
            STATS["max_scaled_root_residual"] = max(STATS["max_scaled_root_residual"], scaled_residual)
            return x
        if residual > 0:
            hi = x
        else:
            lo = x
        candidate = x - residual / intrinsic_stiffness(case, x)
        if not (lo <= candidate <= hi):
            candidate = (lo+hi)/2
        x = candidate
    raise RuntimeError(f"Root did not converge: {case['id']}, M={mass}, r={radius}")


def actual_stiffness(case, x, radius):
    value = intrinsic_stiffness(case, x)
    if case["kind"] == "radiation":
        value *= mp.sqrt(num(case["a"])/radius**2 + num(case["u_background"]))
    return value


def evaluate_numeric(case, mass, radius):
    x = solve_field_magnitude(case, mass, radius)
    h = REL_STEP*radius
    theta_values = [-solve_field_magnitude(case, mass, radius + j*h)
                    for j in (-2, -1, 1, 2)]
    derivative = (theta_values[0] - 8*theta_values[1] +
                  8*theta_values[2] - theta_values[3])/(12*h)
    theta = -x
    stiffness = actual_stiffness(case, x, radius)
    flux = radius**2 * stiffness * derivative
    acceleration = theta*derivative
    return {"theta": theta, "theta_derivative": derivative,
            "kappa": stiffness, "flux": flux, "g_r": acceleration}


def comparison_closed_form(case, mass, radius):
    """Closed-form predictions used only for comparison with the numerical route."""
    b = num(case["b"])
    q = mass/radius
    kind = case["kind"]
    if kind == "constant":
        x = b+q
        g = -mass*x/radius**2
    elif kind == "proportional":
        x = mp.sqrt(b*b+2*q)
        g = -mass/radius**2
    elif kind == "additive":
        x = b+2*q/(mp.sqrt((1+b)**2+2*q)+(1+b))
        g = -mass*x/((1+x)*radius**2)
    elif kind == "power":
        p = num(case["p"])
        x = ((p+1)*q)**(1/(p+1))
        g = -mass*x**(1-p)/radius**2
    elif kind == "radiation":
        a, u = num(case["a"]), num(case["u_background"])
        if u == 0:
            integral = mp.log(num(case["R_outer"])/radius)/mp.sqrt(a)
        else:
            integral = mp.asinh(mp.sqrt(a)/(mp.sqrt(u)*radius))/mp.sqrt(a)
        x = mp.sqrt(b*b + 2*mass*integral)
        g = -mass/(radius**2*mp.sqrt(a/radius**2+u))
    else:
        raise ValueError(kind)
    return {"theta": -x, "g_r": g}


def main():
    started_utc = datetime.now(timezone.utc).isoformat()
    timer = time.perf_counter()
    cases = SPEC["cases"]
    case_by_id = {case["id"]: case for case in cases}
    masses = list(map(num, SPEC["mass_grid"]))
    radii = list(map(num, SPEC["radius_grid"]))
    rows, records = [], {}
    error_max = {"field": mp.mpf(0), "flux": mp.mpf(0), "acceleration": mp.mpf(0)}

    for case in cases:
        for mass in masses:
            for radius in radii:
                observed = evaluate_numeric(case, mass, radius)
                expected = comparison_closed_form(case, mass, radius)
                errors = {
                    "field": relative_error(observed["theta"], expected["theta"]),
                    "flux": relative_error(observed["flux"], mass),
                    "acceleration": relative_error(observed["g_r"], expected["g_r"]),
                }
                for name, value in errors.items():
                    error_max[name] = max(error_max[name], value)
                records[(case["id"], mass, radius)] = observed
                rows.append({"case": case["id"], "mass": show(mass), "r": show(radius),
                             "b": case["b"], "theta": show(observed["theta"]),
                             "kappa": show(observed["kappa"]),
                             "theta_prime_numeric": show(observed["theta_derivative"]),
                             "flux_numeric": show(observed["flux"]),
                             "force_numeric": show(observed["g_r"]),
                             "theta_expected": show(expected["theta"]),
                             "force_expected": show(expected["g_r"]),
                             **{f"relative_{key}_error": show(value) for key, value in errors.items()}})

    tolerances = SPEC["acceptance_tolerances"]
    checks = []

    def check(name, passed, observed, tolerance=None, note=None):
        entry = {"name": name, "passed": bool(passed), "observed": observed}
        if tolerance is not None:
            entry["tolerance"] = str(tolerance)
        if note:
            entry["note"] = note
        checks.append(entry)

    check("grid_count", len(rows) == SPEC["grid_evaluations"], len(rows))
    for category in error_max:
        tol = num(tolerances[f"grid_relative_{category}_error"])
        check(f"grid_{category}_agreement", error_max[category] <= tol,
              show(error_max[category]), show(tol))
    check("attractive_positive_stiffness_branch",
          all(v["theta"] < 0 and v["theta_derivative"] > 0 and v["g_r"] < 0 and v["kappa"] > 0
              for v in records.values()), "theta<0, theta'>0, g_r<0, kappa>0 at every grid point")

    exact_exponents = {
        "constant_zero": (num(2), num(3)),
        "proportional_zero": (num(1), num(2)),
        "proportional_background": (num(1), num(2)),
        "power_minus_half": (num(4), num(5)),
        "power_two": (num(2)/3, num(5)/3),
        "radiation_stream_zero": (num(1), num(1)),
        "radiation_stream_background": (num(1), num(1)),
    }
    scaling = []
    scale_tol = num(tolerances["exact_scaling_exponent_error"])
    for case_id, (mass_power, radius_power) in exact_exponents.items():
        low = abs(records[(case_id, masses[0], num(1))]["g_r"])
        high = abs(records[(case_id, masses[-1], num(1))]["g_r"])
        measured_mass = mp.log(high/low)/mp.log(masses[-1]/masses[0])
        near = abs(records[(case_id, num(1), num(1))]["g_r"])
        far = abs(records[(case_id, num(1), num(100))]["g_r"])
        measured_radius = -mp.log(far/near)/mp.log(100)
        scaling.append({"case": case_id, "mass_power": show(measured_mass),
                        "mass_power_expected": show(mass_power),
                        "radius_decay_power": show(measured_radius),
                        "radius_decay_power_expected": show(radius_power)})
        check(case_id+"_mass_scaling", abs(measured_mass-mass_power) <= scale_tol,
              show(measured_mass-mass_power), show(scale_tol))
        check(case_id+"_radius_scaling", abs(measured_radius-radius_power) <= scale_tol,
              show(measured_radius-radius_power), show(scale_tol))

    for zero_id, bg_id in SPEC["additional_checks"]["background_force_pairs"]:
        largest = max(relative_error(records[(bg_id, m, r)]["g_r"], records[(zero_id, m, r)]["g_r"])
                      for m in masses for r in radii)
        tol = num(tolerances["background_force_invariance_relative_error"])
        check(bg_id+"_force_independent_of_theta_background", largest <= tol, show(largest), show(tol))

    floor_ratio = max(abs(records[(case_id, m, r)]["g_r"])*r**3/m**2
                      for case_id in ("constant_zero", "additive_zero")
                      for m in masses for r in radii)
    floor_tol = num(tolerances["positive_floor_bound_roundoff_allowance"])
    check("positive_floor_zero_background_bound", floor_ratio <= 1+floor_tol, show(floor_ratio),
          show(floor_tol), "For these kappa>=1 cases, |g| <= M^2/r^3.")

    r1, r2 = map(num, SPEC["additional_checks"]["asymptotic_radii"])
    expected_asymptotic = {
        "constant_background": (num(2), num("0.5")),
        "additive_zero": (num(3), num(1)),
        "additive_background": (num(2), num(1)/3),
        "radiation_bath_zero": (num(2), num(2)),
        "radiation_bath_background": (num(2), num(2)),
    }
    asymptotics = []
    for case_id, (power, coefficient) in expected_asymptotic.items():
        first = evaluate_numeric(case_by_id[case_id], num(1), r1)
        second = evaluate_numeric(case_by_id[case_id], num(1), r2)
        measured_power = -mp.log(abs(second["g_r"]/first["g_r"]))/mp.log(r2/r1)
        measured_coefficient = abs(second["g_r"])*r2**power
        asymptotics.append({"case": case_id, "r_near": show(r1), "r_far": show(r2),
                            "decay_power": show(measured_power), "expected_power": show(power),
                            "far_coefficient": show(measured_coefficient),
                            "expected_coefficient": show(coefficient),
                            "kappa_near": show(first["kappa"]), "kappa_far": show(second["kappa"])})
        tol_power = num(tolerances["asymptotic_exponent_error"])
        tol_coeff = num(tolerances["asymptotic_coefficient_relative_error"])
        check(case_id+"_asymptotic_power", abs(measured_power-power) <= tol_power,
              show(measured_power-power), show(tol_power))
        check(case_id+"_asymptotic_coefficient", relative_error(measured_coefficient, coefficient) <= tol_coeff,
              show(relative_error(measured_coefficient, coefficient)), show(tol_coeff))

    cutoff_records = []
    for outer in SPEC["additional_checks"]["streaming_outer_cutoffs"]:
        case = dict(case_by_id["radiation_stream_zero"], R_outer=outer)
        x = solve_field_magnitude(case, num(1), num(1))
        cutoff_records.append({"outer_radius": outer, "theta_squared": show(x*x)})
    monotone = all(num(a["theta_squared"]) < num(b["theta_squared"])
                   for a, b in zip(cutoff_records, cutoff_records[1:]))
    check("streaming_field_grows_with_outer_cutoff", monotone, cutoff_records,
          note="A finite-cutoff sequence is a diagnostic; the logarithmic divergence follows from the analytic integral.")

    bath_zero = evaluate_numeric(case_by_id["radiation_bath_zero"], num(1), r2)
    bath_background = evaluate_numeric(case_by_id["radiation_bath_background"], num(1), r2)
    check("radiation_bath_zero_theta_does_not_create_stiffness_floor", bath_zero["kappa"] < num("1e-3"),
          show(bath_zero["kappa"]), "1e-3", "kappa continues toward zero with zero theta at infinity.")
    check("radiation_bath_nonzero_theta_has_positive_asymptotic_stiffness",
          relative_error(bath_background["kappa"], num("0.25")) <= num("1e-6"),
          show(bath_background["kappa"]), "relative 1e-6 about 0.25")

    results_dir = ROOT / "results"
    results_dir.mkdir(exist_ok=True)
    with (results_dir/"grid.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for filename, values in [("scaling.csv", scaling), ("asymptotics.csv", asymptotics),
                             ("streaming_cutoff.csv", cutoff_records)]:
        with (results_dir/filename).open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(values[0]))
            writer.writeheader()
            writer.writerows(values)
    summary = {
        "record_type": SPEC["record_type"],
        "started_utc": started_utc,
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": time.perf_counter()-timer,
        "python": platform.python_version(),
        "mpmath": mp.__version__,
        "arithmetic_decimal_digits": mp.mp.dps,
        "specification_sha256": hashlib.sha256(SPEC_PATH.read_bytes()).hexdigest(),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "grid_evaluations": len(rows),
        "check_count": len(checks),
        "passed_check_count": sum(x["passed"] for x in checks),
        "all_passed": all(x["passed"] for x in checks),
        "maximum_relative_errors": {k: show(v) for k, v in error_max.items()},
        "solver_statistics": {k: show(v) if isinstance(v, mp.mpf) else v for k, v in STATS.items()},
        "checks": checks,
        "limitations": SPEC["limitations"],
    }
    (results_dir/"summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps({k: v for k, v in summary.items() if k not in {"checks", "limitations"}}, indent=2))
    for item in checks:
        if not item["passed"]:
            print("FAILED:", json.dumps(item))
    return 0 if summary["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
