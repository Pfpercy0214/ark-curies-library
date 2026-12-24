"""Replay a trusted V9.5 guard and pair each galaxy with a flat rotation curve on its own grid."""
from pathlib import Path
import csv, contextlib, hashlib, io, json, os, runpy, tempfile, zipfile, argparse
import numpy as np

def run(source, data, output):
    source, data, output = source.resolve(), data.resolve(), output.resolve()
    output.mkdir(exist_ok=True,parents=True)
    capture=io.StringIO()
    with tempfile.TemporaryDirectory() as d:
        dest=Path(d)/'sparc'
        dest.mkdir()
        with zipfile.ZipFile(data) as z:
            for name in z.namelist():
                if name.endswith('_rotmod.dat'):
                    with (dest/Path(name).name).open('xb') as f:
                        f.write(z.read(name))
        original=Path.cwd()
        try:
            os.chdir(d)
            with contextlib.redirect_stdout(capture):
                m=runpy.run_path(str(source))
        finally:
            os.chdir(original)
    report=capture.getvalue()
    (output/'guard_replay.txt').write_text(report)
    print(report)
    pairs=[]
    for rec in m['frozen']:
        g=rec['g']
        r=g['r']
        flat=np.full_like(r,150.0)
        eta=m['eta_hat_from_v'](r,flat)
        transition,ratio=m['transition_and_ratio'](r,eta)
        pairs.append(dict(galaxy=g['name'],n=len(r),data_ratio=rec['ratio'],flat_ratio=ratio,
                          paired_ratio=rec['ratio']/ratio,transition_kpc=rec['r_trans'],
                          flat_transition_kpc=transition))
    with (output/'guard_same_grid.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=pairs[0].keys())
        w.writeheader()
        w.writerows(pairs)
    result=dict(guard=source.name,guard_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                n=len(pairs),flat_speed_kms=150,synthetic_original_grid=m['syn_ratios']['flat'],
                data_median=np.median([p['data_ratio'] for p in pairs]),
                matched_grid_flat_median=np.median([p['flat_ratio'] for p in pairs]),
                median_paired_ratio=np.median([p['paired_ratio'] for p in pairs]),
                n_data_above_flat=sum(int(p['paired_ratio']>1) for p in pairs))
    text=json.dumps(result,indent=2,allow_nan=False)
    (output/'guard_summary.json').write_text(text+'\n')
    print(text)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('guard',type=Path)
    parser.add_argument('sparc_zip',type=Path)
    parser.add_argument('--output',type=Path,default=Path('results'))
    args=parser.parse_args()
    run(args.guard,args.sparc_zip,args.output)
