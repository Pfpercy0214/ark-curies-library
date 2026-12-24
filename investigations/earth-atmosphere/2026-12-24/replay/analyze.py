#!/usr/bin/env python3
"""Recalculate the Earth/atmosphere comparisons. Python 3.9+, standard library."""
import csv, cmath, itertools, json, math, statistics as stat
from pathlib import Path
root=Path(__file__).resolve().parent
out=root/'outputs'
out.mkdir(exist_ok=True)
def read(name):
    with (root/'inputs'/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))
def write(name,rows):
    with (out/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows({k:(f"{v:.10g}" if isinstance(v,float) else v) for k,v in r.items()} for r in rows)
def centered(a):
    return [v-stat.mean(a) for v in a]
def annual(a):
    return 2*sum(v*cmath.exp(-2j*math.pi*j/len(a)) for j,v in enumerate(centered(a)))/len(a)
def rank(x):
    # One-based midranks for tied data
    z=sorted(x)
    return [1+z.index(v)+(z.count(v)-1)/2 for v in x]
def spearman(x,y):
    a,b=centered(rank(x)),centered(rank(y))
    return sum(i*j for i,j in zip(a,b))/math.sqrt(sum(i*i for i in a)*sum(j*j for j in b))
C=json.loads((root/'inputs/constants.json').read_text())
year=C['Julian_year_days']*86400
omega=2*math.pi/year
k=C['kg_per_hPa']/100
G,c,mu,M=C['G_SI'],C['c_m_s'],C['GM_earth_m3_s2'],C['mass_air_kg']
results={'global':{
    'air_fraction_ppm':1e6*G*M/mu,
    'air_GM_m3_s2':G*M, 'nonair_GM_m3_s2_by_subtraction':mu-G*M,
    'shell_integral_normalized_by_4pi_m':-G*M/c**2,
    'paper_monthly_dry_anomaly_mass_equivalent_sd_kg':k*C['paper_monthly_dry_anomaly_sd_Pa'],
    'paper_monthly_dry_anomaly_sd_ppm_of_total':1e6*C['paper_monthly_dry_anomaly_sd_Pa']/C['mean_pressure_Pa'],
    'published_rounded_mass_nonclosure_kg':M-C['mass_dry_kg']-C['mass_vapor_kg']}}
rows=read('pressure.csv')
assert len(rows)==12
series={col:[round(100*float(row['p_'+col+'_hPa'])) for row in rows] for col in ('total','vapor','dry')}
series['remainder']=[s-w for s,w in zip(series['total'],series['vapor'])]
assert max(abs(x-y) for x,y in zip(series['dry'],series['remainder']))<=1
season={}
for key,a in series.items():
    h=annual(a)
    season[key]={'mean_Pa':stat.mean(a),'population_sd_Pa':stat.pstdev(a),
                 'peak_to_peak_Pa':max(a)-min(a),'annual_amplitude_Pa':abs(h),
                 'annual_rate_amplitude_Pa_per_s':omega*abs(h),'mass_equivalent_sd_kg':k*stat.pstdev(a)}
write('monthly.csv',[dict(month=r['month'],**{s+'_departure_Pa':centered(a)[i] for s,a in series.items()}) for i,r in enumerate(rows)])
results['seasonal']=season
results['july_minus_january_Pa']={key:a[6]-a[0] for key,a in series.items()}
# Each printed input can err by +/- 0.5 Pa under nearest rounding.
# The norm of a linear map of a box has its maximum at a vertex.
max_pert=max(abs(annual(x)) for x in itertools.product([-1,1],repeat=12))
amp=season['remainder']['annual_amplitude_Pa']
results['subtraction']={
    'variance_reduction':1-stat.pvariance(series['remainder'])/stat.pvariance(series['total']),
    'annual_rounding_only_max_vector_error_Pa':max_pert,
    'annual_rounding_only_amplitude_envelope_Pa':[amp-max_pert,amp+max_pert],
    'annual_rounding_only_rate_envelope_Pa_per_s':[(amp-max_pert)*omega,(amp+max_pert)*omega]}
meta={r['station']:r for r in read('stations.csv')}
a=read('ground.csv')
assert len(meta)==len(a)==17 and set(meta)=={r['station'] for r in a}
ground={}
allrows=[]
models=['fixed','atmacs','eost','atmacs_ocean','eost_ocean']
for band in ['2_10','10_40']:
    values={m:[float(r[m+'_'+band]) for r in a] for m in models}
    d=[float(meta[r['station']]['distance_km']) for r in a]
    comparison={}
    for m,y in values.items():
        v=values['fixed']
        comparison[m]={'median':stat.median(y),'min':min(y),'max':max(y),
              'n_below_fixed':sum(x<t for x,t in zip(y,v)),
              'median_paired_SD_drop_frac':stat.median(1-x/t for x,t in zip(y,v)),
              'median_paired_variance_drop_frac':stat.median(1-(x/t)**2 for x,t in zip(y,v)),
              'coast_Spearman_all':spearman(d,y)}
        for cutoff in [1,20,50,100]:
            near=[i for i,z in enumerate(d) if z<cutoff]
            far=[i for i,z in enumerate(d) if z>=cutoff]
            comparison[m]['split_km_'+str(cutoff)]={'near_count':len(near),
                'near_median':stat.median(y[i] for i in near),'far_median':stat.median(y[i] for i in far),
                'far_Spearman':spearman([d[i] for i in far],[y[i] for i in far])}
    z=values['atmacs_ocean']
    for i,r in enumerate(a):
        row=dict(meta[r['station']],period_days=band,**{m:values[m][i] for m in models})
        row['drop_in_SD_frac']=1-z[i]/values['fixed'][i]
        row['residual_SD_over_c2_m_inv']=z[i]*1e-9/c**2
        allrows.append(row)
    gap=[abs(g-h) for g,h in zip(z,values['eost_ocean'])]
    comparison['largest_service_SD_gap']=max(gap)
    comparison['largest_gap_site']=a[gap.index(max(gap))]['station']
    comparison['n_improve_ocean_vs_atmacs']=sum(x<t for x,t in zip(z,values['atmacs']))
    ground[band]=comparison
write('stations_by_band.csv',allrows)
results['ground_SD_nm_s2']=ground
# Triangle/correlation sensitivity. Numbers are post-processing sample SDs, not CIs.
sensitivity=[]
for band in ['2_10','10_40']:
    for case in ('YS','ST','MO','NY','OS'):
        obs=next(r for r in allrows if r['station']==case and r['period_days']==band)
        for model in ['atmacs_ocean','eost_ocean']:
            upper=obs[model]+0.05
            for rho in [0,0.5,0.9,0.99]:
                limit=upper/math.sqrt(1-rho*rho)
                sensitivity.append(dict(station=case,period_days=band,model=model,
                    upper_rounded_SD_nm_s2=upper,minimum_allowed_correlation=-rho,
                    ceiling_h_SD_nm_s2=limit,conditional_C6_ceiling_m_inv=limit*1e-9/c**2,
                    required_anticorrelation_magnitude_for_1_nm_s2=math.sqrt(max(0,1-upper*upper))))
write('cancellation.csv',sensitivity)
b,s=C['GRACE_HAP_slope']-1,C['GRACE_HAP_quoted_pm']
results['plateau']={'slope_relative_to_unity':b,'quoted_width':s,
  'aligned_excess_within_one_quoted_width':[b-s,b+s],
  'sensitivity_if_gaussian_standard_error_1_96':[b-1.96*s,b+1.96*s],
  'chi2_fractional_decline':1-C['GRACE_HAP_chi2_after']/C['GRACE_HAP_chi2_before']}
write('plateau_sensitivity.csv',[dict(assumed_abs_aligned_bias=L,minimum_excess=b-s-L,maximum_excess=b+s+L)
   for L in [0,.05,.1,.2,.5]])
(out/'results.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
# Independent checks for normalization, source transcription and conditional calculations
assert math.isclose(abs(annual([math.sin(j*math.pi/6) for j in range(12)])),1)
assert math.isclose(abs(annual(series['total'])-annual(series['vapor'])-annual(series['remainder'])),0,abs_tol=1e-10)
assert math.isclose(stat.pvariance(series['total']),52)
assert results['july_minus_january_Pa']==dict(total=21,vapor=29,dry=-8,remainder=-8)
assert max(series['remainder'])-min(series['remainder'])==11
assert math.isclose(annual(series['remainder']).real,annual([v+125 for v in series['remainder']]).real,abs_tol=1e-10)
assert math.isclose(spearman([1,1,3],[2,2,0]),-1)
assert ground['2_10']['atmacs_ocean']['n_below_fixed']==ground['10_40']['atmacs_ocean']['n_below_fixed']==17
assert next(r['atmacs_ocean'] for r in allrows if r['station']=='YS' and r['period_days']=='2_10')==0.4
assert len(allrows)==34 and len(sensitivity)==80
assert abs((mu-G*M)+G*M-mu)<1
print('Checks passed. 12 monthly means, 17 sites in each of 2 bands, 2 ocean services, 80 cancellation scenarios.')
print('Remainder seasonal SD and annual rate amplitude:',season['remainder']['population_sd_Pa'],amp*omega)
print('Rounding-only amplitude envelope:',results['subtraction']['annual_rounding_only_amplitude_envelope_Pa'])
print('YS SD upper with zero or positive sample covariance:',sensitivity[0])
