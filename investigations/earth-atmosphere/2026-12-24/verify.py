"""Verify the archive and rerun a temporary copy. Uses only the Python standard library."""
import csv
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parent
replay = root / 'replay'


def check(condition, label):
    if not condition:
        raise ValueError(label)


def files(folder):
    return {p.relative_to(folder).as_posix(): p for p in folder.rglob('*') if p.is_file()}


def matches(a, b):
    if isinstance(a, dict):
        return isinstance(b, dict) and a.keys() == b.keys() and all(matches(v, b[k]) for k, v in a.items())
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(matches(x, y) for x, y in zip(a, b))
    try:
        return math.isclose(float(a), float(b), rel_tol=1e-9, abs_tol=1e-38)
    except (ValueError, TypeError):
        return a == b


def load(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return json.load(stream) if path.suffix == '.json' else list(csv.reader(stream))


def main():
    entries = (root / 'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    for entry in entries:
        digest, name = entry.split('  ', 1)
        check(hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name)
    with zipfile.ZipFile(root / 'ARK_Earth_Atmosphere_Checks.zip') as archive:
        members = [a for a in archive.infolist() if not a.is_dir()]
        saved = files(replay)
        check(len(members) == 13 and {a.filename for a in members} == saved.keys(), 'ZIP inventory')
        for member in members:
            check(archive.read(member) == saved[member.filename].read_bytes(), member.filename)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        shutil.copyfile(replay / 'analyze.py', work / 'analyze.py')
        shutil.copytree(replay / 'inputs', work / 'inputs')
        subprocess.run([sys.executable, 'analyze.py'], check=True, cwd=work, stdout=subprocess.PIPE)
        old = files(replay / 'outputs')
        new = files(work / 'outputs')
        check(len(old) == 5 and old.keys() == new.keys(), 'Output inventory')
        exact = 0
        for name, src in old.items():
            check(matches(load(src), load(new[name])), name)
            exact += int(src.read_bytes() == new[name].read_bytes())
    # Independent arithmetic and geometry checks
    with (replay / 'inputs/pressure.csv').open(encoding='utf-8') as stream:
        p = list(csv.DictReader(stream))
    residual = [round(100 * (float(row['p_total_hPa']) - float(row['p_vapor_hPa']))) for row in p]
    check(residual[6] - residual[0] == -8, 'Seasonal sign')
    with (replay / 'outputs/stations_by_band.csv').open(encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))
    for band in ['2_10', '10_40']:
        data = [r for r in rows if r['period_days'] == band]
        check(len(data) == len({r['station'] for r in data}) == 17, band)
        for model, expected in [('atmacs_ocean', 17), ('eost_ocean', 16)]:
            check(sum(float(r[model]) < float(r['fixed']) for r in data) == expected, model)
    # Set r_s = 1, R = 2, test at 2R. Tilt is the angle of the spatial embedding.
    inner_angle = math.degrees(math.acos(math.sqrt(1 - 1/2)))
    outer_angle = math.degrees(math.acos(math.sqrt(1 - 1/4)))
    outer_tilt = math.degrees(math.atan(1/math.sqrt(4 - 1)))
    check(matches([inner_angle, outer_angle, outer_tilt], [45, 30, 30]), 'Shell angles')
    print(f'{len(entries)} digests, {len(members)} archive files, 5 numerical outputs ({exact} byte-exact).')
    print('Seasonal sign, station counts and shell angles passed.')


if __name__ == '__main__':
    main()
