"""Sensitivity of the ARK V9.4 mixed_slope inverse to radial coverage.
Run with a trusted archived V9.4 Python file and the SPARC rotmod ZIP.
"""
import argparse
import csv
import hashlib
import json
import platform
import sys
from dataclasses import replace
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import numpy as np
import scipy
from scipy.integrate import cumulative_trapezoid

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load_archive(path):
    spec=spec_from_file_location('archived_v94',path)
    module=module_from_spec(spec)
    sys.modules[spec.name]=module
    spec.loader.exec_module(module)
    return module

def capture(a,g):
    # Copy the archived solver's input to its last integral on function return.
    record={}
    def save_return(frame,event,arg):
        if event=='return' and frame.f_code is a.solve.__code__:
            for key in ('integrand','theta_bar','r'):
                record[key]=frame.f_locals[key].copy()
    old=sys.getprofile()
    try:
        sys.setprofile(save_return)
        result=a.solve(g,'mixed_slope')
    finally:
        sys.setprofile(old)
    return result['v_pred_kms'],record['integrand'],record['theta_bar'],record['r']

def reconstruct(a,r,values,edge=0.0):
    cum=cumulative_trapezoid(values,r,initial=0.0)
    field=np.maximum((cum[-1]-cum)+edge,a.EPS)
    return np.sqrt(np.maximum(r*(a.C**2*field*np.abs(np.gradient(field,r))),0))/1e3

def write_csv(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)

def run(source,data,output):
    a=load_archive(source)
    galaxies=a.load_galaxies(data)
    output.mkdir(exist_ok=True,parents=True)
    info=dict(solver=source.name,input_zip=data.name,sha256_source=sha(source),sha256_data=sha(data),
              python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
              galaxies=len(galaxies),points=sum(g.n for g in galaxies),
              eligible_galaxies=sum(g.n>=15 for g in galaxies))
    for key,yd,yb in [('original',.5,.7),('fixed_replay',.475,.35)]:
        a.Y_DISK,a.Y_BULGE=yd,yb
        summary,_,_,_=a.evaluate(galaxies,'mixed_slope')
        info[key]=dict(yd=yd,yb=yb,points=summary['n_radial_points'],
                       rms_kms=summary['global_rms_kms'])
    rows,by_radius,endpoints=[],[],[]
    maximum_error=0.0
    for g in galaxies:
        v,I,theta,r=capture(a,g)
        np.testing.assert_allclose(v,reconstruct(a,r,I),rtol=1e-10,atol=1e-10)
        assert np.all(np.diff(r)>0)
        target=a.compute_sparc_baryonic(g)
        endpoints.append(dict(galaxy=g.name,n=g.n,last_kpc=g.r_kpc[-1],last_pred_kms=v[-1],
                              last_target_kms=target[-1],last_scored=int(v[-1]>1 and target[-1]>1)))
        if g.n<15:
            continue
        x=g.r_kpc
        for frac in (.9,.8,.7):
            n=int(np.sum(x<=frac*x[-1]))
            # Fixed original inner half. Never include the shortened endpoint.
            use=np.flatnonzero((x<=.5*x[-1]) & (np.arange(g.n)<n-1))
            if n<3 or not len(use):
                continue
            short=replace(g,**{k:y[:n].copy() for k,y in vars(g).items() if isinstance(y,np.ndarray)})
            rerun=a.solve(short,'mixed_slope')['v_pred_kms'][use]
            reset=reconstruct(a,r[:n],I[:n])[use]
            carried=reconstruct(a,r[:n],I[:n],edge=theta[n-1])[use]
            maximum_error=max(maximum_error,float(np.max(np.abs(carried-v[use]))))
            np.testing.assert_allclose(carried,v[use],rtol=1e-9,atol=1e-8)
            assert np.all(reset<=v[use]+1e-8)
            diff=rerun-v[use]
            shift=reset-v[use]
            rows.append(dict(galaxy=g.name,cut_fraction=frac,n_full=g.n,n_short=n,n_compare=len(use),
                          original_kpc=x[-1],new_kpc=x[n-1],retained_fraction=x[n-1]/x[-1],
                          edge_from_original=theta[n-1],
                          rerun_median_abs_kms=np.median(abs(diff)),rerun_median_signed_kms=np.median(diff),
                          reset_median_abs_kms=np.median(abs(shift)),reset_median_signed_kms=np.median(shift)))
            for j,k in enumerate(use):
                by_radius.append(dict(galaxy=g.name,cut_fraction=frac,r_kpc=x[k],
                                original_kms=v[k],rerun_kms=rerun[j],reset_only_kms=reset[j],
                                carried_kms=carried[j],target_fixed_replay_kms=target[k]))
    info['max_carry_discrepancy_kms']=maximum_error
    info['last_scored']=sum(e['last_scored'] for e in endpoints)
    info['last_target_exceeds_1']=sum(int(e['last_target_kms']>1) for e in endpoints)
    info['last_pred_max_kms']=float(max(e['last_pred_kms'] for e in endpoints))
    info['cuts']={}
    for frac in (.9,.8,.7):
        sample=[row for row in rows if row['cut_fraction']==frac]
        result=dict(galaxies=len(sample),compared_points=sum(row['n_compare'] for row in sample),
                    actual_fraction_median=float(np.median([row['retained_fraction'] for row in sample])))
        for case in ('rerun','reset'):
            abs_deltas=[row[case+'_median_abs_kms'] for row in sample]
            signed=[row[case+'_median_signed_kms'] for row in sample]
            result[case]=dict(q25_median_q75_abs_kms=np.percentile(abs_deltas,[25,50,75]).tolist(),
                              median_signed_kms=float(np.median(signed)),galaxies_median_lower=int(np.sum(np.array(signed)<0)))
        info['cuts'][str(frac)]=result
    write_csv(output/'by_galaxy.csv',rows)
    write_csv(output/'by_radius.csv',by_radius)
    write_csv(output/'endpoints.csv',endpoints)
    text=json.dumps(info,indent=2,allow_nan=False)
    (output/'summary.json').write_text(text+'\n')
    print(text)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('solver',type=Path)
    parser.add_argument('sparc_zip',type=Path)
    parser.add_argument('--output',type=Path,default=Path('results'))
    args=parser.parse_args()
    run(args.solver,args.sparc_zip,args.output)
