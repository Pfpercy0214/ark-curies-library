#!/usr/bin/env python3
"""Verify the package's SHA256SUMS without extra dependencies."""
from pathlib import Path
import hashlib

root = Path(__file__).resolve().parent
count = 0
failures = []
for line in (root / "SHA256SUMS").read_text().splitlines():
    expected, name = line.split("  ", 1)
    path = (root / name).resolve()
    if root not in path.parents:
        failures.append(name + ": path outside package")
        continue
    if not path.is_file():
        failures.append(name + ": missing")
        continue
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    count += 1
    if actual != expected:
        failures.append(name + ": checksum mismatch")
if failures:
    print("\n".join(failures))
    raise SystemExit(1)
print(f"Package integrity verified: {count} files match SHA-256 manifest.")
