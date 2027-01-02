# Implementation correction after attempt 001

The first execution on 2026-12-15 stopped in the constant-stiffness case M=1,r=0.5. The exact numerical root coincided with the upper bracket, but a strict-interior safeguard rejected that Newton proposal. It then used bisection and exhausted the 128-iteration budget before the 1e-52 root-residual tolerance.

Correction: permit a Newton proposal on either bracket endpoint; its residual is checked on the following iteration. This changes the numerical safeguard, not the mathematical model, test grid, or acceptance tolerances. The failed execution log and receipt are retained alongside the code snapshot.
