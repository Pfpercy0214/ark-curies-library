# R2A — Mercury screening

**Private research record, 2026-12-16.** Parent: [R1 reconstruction checkpoint](https://github.com/Pfpercy0214/ark-curies-library/blob/8c3d864d269d73cc82c6999e46643254223089bf/investigations/radiation-response/2026-12-15-r1-reconstruction/CHECKPOINT.json). Library checkpoint version ID 1 read, stops at R0, no active experiment. R1 reconstruction verified by reading report and reviews. No R0/R1 rerun. The Library ZIP, report and review uploads returned AccessDeny, including retry by file ID. This is an alternative private text handoff, not a byte-identical archived ZIP or a checkpoint replacement.

## Frozen specification and method

Conditional weak-field screening, known-target exposure. Appendix C bare squared-field acceleration, not Section 10. New candidate f(u)=sqrt(1+u/u_star), u_star>0, f(0)=1; low-density regularization, not high-density saturation. kappa=A|theta|f; choose attractive negative field branch. Normalize at a uniform bath u_b with mu=GM=c² alpha M/(4pi A f(u_b)); supplied normalization, not predicted. u=u_b+D/r², D=TSI*AU²/c, U=u_star+u_b. Then g=-mu/r²/sqrt(1+D/(Ur²)). Radiation is prescribed independently of mass; mass scaling holds at fixed radiation only. Static central force added to standard weak-field orbital kinematics, no relativistic completion or compensating force. Primary metric absolute extra apsidal drift; deliberately relaxed screen 10 mas/Julian century, not a confidence interval. Weak predictions beyond that allowance fail screen unless justified additional physics. Strong branch not globally tested. No galaxy fitting, no independently determined u_star, only U constrained.

## Derivation

p=a(1-e²), q=D/(U p²), r=p/(1+e cos nu). Extra outward acceleration R=mu D/(2Ur⁴)+O(q²). Gauss integration gives Delta omega=-1/(e mu) integral Rr² cos(nu) dnu over 0..2pi. Integral of (1+e cos nu)² cos nu = 2pi e, hence Delta omega=-pi q+O(q²), retrograde. GM cancels and a constant GM shift cannot generate this central-force apsidal shift. Dimensions: u,U in J/m³, D in J/m, D/U in m². Positive stiffness with nonzero negative field background possible; b unidentifiable in this mapping.

## Source provenance

[Kopp & Lean (2011), 2008 solar minimum TSI](https://doi.org/10.1029/2010GL045777): 1360.8 ± 0.5 W/m², radiometric measurement independent of Mercury orbit; [SORCE V19 data](https://lasp.colorado.edu/sorce/data/tsi-data/) available, not ingested. u=flux/c approximates radial free streaming, solar angular size and time variability omitted. [JPL approximate elements, Table 1](https://ssd.jpl.nasa.gov/planets/approx_pos.html): a=0.38709927 AU, e=0.20563593; [NASA Mercury fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/mercuryfact.html): period 87.969 days. Geometry is derived from ephemerides, not independent gravity validation. [Fienga et al. (2011)](https://doi.org/10.1007/s10569-011-9377-8), [author manuscript Table 5, §4.3](https://arxiv.org/pdf/1108.5546#page=7): 0.4 ± 0.6 mas/cy from residual-change interval, not a Gaussian sigma. Parsed text and author-text cross-check; PDF screenshot failed. [INPOP solutions](https://www.imcce.fr/recherche/equipes/asd/inpop/download10a) available, no raw ranging refit or covariance obtained. Known-target sensitivity exercise, not prospective test. Constants exact SI c and AU; 36525 days/cy.

## Executed result

Python 3.13.5. Primary code and specification frozen before review. u(1AU)=4.539140207456453e-6 J/m³; D=1.0158379230066858e17 J/m; p=55460469129.304115 m; N=415.2030829042049 orbits/cy. q_screen=3.716759195883083e-11; U_screen=888572.6044836093 J/m³ (TSI-only uncertainty 326.489 J/m³, not total uncertainty). Perihelion solar u/U=5.402525047293244e-11; suppression=2.7012625235371696e-11; 1AU solar u/U=5.108350386397921e-12. A 10% suppression from bath needs Delta u=U*(1/0.9²-1)=208430.61092825397 J/m³ at the screen boundary. Illustrative 1e-9 J/m³ added density gives 5.627002199674756e-16 suppression if same effective U; not a measured galaxy density. Analytic -10 mas/cy, 2048/4096-point Gauss integral -9.999999999424801, zero -0.0, 100x q control -999.9999942480476. Five related checks passed (zero, agreement, resolution, wrong-control failure, weak-limit check). Exact fractional force integrated on unperturbed Kepler orbit; not exact orbit integration.

## Reproducible compact transcription of executed primary calculation

The original file hashes are recorded below; this inline transcription is functionally equivalent, not byte-identical to the inaccessible ZIP.

```python
import math
TSI=1360.8; c=299792458; AU=149597870700
N=36525/87.969; a=.38709927*AU; e=.20563593
p=a*(1-e*e); u=TSI/c; D=u*AU**2
m=math.pi/(180*3600*1000); q=10*m/(math.pi*N)
U=D/(q*p*p)
def delta(q,n):
    return -math.fsum(-math.expm1(-.5*math.log1p(q*(1+e*math.cos(2*math.pi*i/n))**2))*math.cos(2*math.pi*i/n) for i in range(n))*2*math.pi/n/e*N/m
analytic=-math.pi*q*N/m
numeric=delta(q,4096); coarse=delta(q,2048)
assert delta(0,4096)==0
assert abs(numeric/analytic-1)<1e-8
assert abs(coarse/numeric-1)<1e-12
assert abs(delta(100*q,4096))>10
assert q*(1+e)**2<1e-6
print(u,D,p,N,q,U,U*.5/TSI,-math.expm1(-.5*math.log1p(q*(1+e)**2)),u/U,U*(1/.9**2-1),-math.expm1(-.5*math.log1p(1e-9/U)),analytic,numeric,coarse,delta(100*q,4096))
```

Original frozen SHA256: specification 271bae700f7c307ed5bebe9b18fe9ac0c85569d841791b6484570073892fc6f8; reproduce.py 4c0723fadfe8717c0755a75dbf18aaf2e20b801ea778649b8afebb357b5806ae; results.json 211e98fb8fe8fdc46c6607b334b6740e0370615cf1468441dc621df72447aa01; REPORT.md aec1af2c27de56c88252b53c0517b1485fd5b0ef5f36e51f7165620a806228dc. All four verified against frozen hashes before review.

## Distinct review (same assistant, independent derivation)

Binet equation z''+z=(1+qz²)^(-1/2) for z=p/r, p=h²/mu. Expand RHS=1-qz²/2, substitute zeroth order 1+e cos phi: resonant term -q e cos phi. Frequency becomes 1+q/2, yielding extra apsidal angle -pi q. Independently computed at 60 decimal digits with q=10/(648000000*N), U=(TSI/c)/(q*[a_AU(1-e²)]²). Results q=3.7167591958830836312e-11, U=888572.604483609312833464..., relative U difference 1.4442786236869592e-17; suppression 2.70126252353717050699e-11. Two related arithmetic checks passed (both relative tolerance 1e-13). No change to frozen files. Reproduce independent arithmetic:

```python
from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=60
    N=D(36525)/D('87.969'); q=D(10)/(D(648000000)*N)
    e=D('0.20563593'); p=D('0.38709927')*(1-e*e)
    U=(D('1360.8')/D(299792458))/(q*p*p)
    s=1-1/(1+q*(1+e)**2).sqrt()
    assert abs(U/D('888572.6044836093')-1)<D('1e-13')
    assert abs(s/D('2.7012625235371696e-11')-1)<D('1e-13')
    print(q,U,s)
```

Review objection: phenomenological extra precession is not a direct likelihood for this candidate. Solar GM, solar J2, PPN parameters, asteroid masses, initial conditions covary. Need actual global fit and dynamical embedding for a statistical bound. Solar activity, radiation direction/frame, omitted finite solar size and planetary radiation effects remain. 10 mas/cy is a loose sensitivity budget, not a new confidence bound. Known target was available before test; five plus two checks not independent empirical observations. The selected candidate is not high-u saturation. Only U is bounded, not u_star without independent bath; cross-environment application assumes common u_star and ordinary small solar bath. [Fixsen 2009](https://doi.org/10.1088/0004-637X/707/2/916) CMB temperature context read, not used as input. No local spherical correction applied to disks. Verdict: retain conditional weak-branch result; not formal exclusion of arbitrary f or strong branch. No physical medium measured.

## Handoff / next discriminating test

R2A complete as bounded calculation and review; Library handoff incomplete (checkpoint unchanged, no public repository change authorized). Close simple low-density floor as a practical diffuse-radiation galaxy candidate on ordinary-bath weak branch. Next R2B: bound generic monotone high-density-saturating response using shape versus absolute normalization constraints: a plateau may hide solar radial variation but leave inter-environment offset, so independently measure normalization/contrast or controlled differential experiment; no independent per-environment calibration that erases predictions. Freeze coupling/scale only if independently defensible. Preserve unsaturated failure, unfavorable infrared cross-galaxy comparison, inconclusive bolometric, sample-sensitive resolved profiles, unconstrained M33 vertical geometry, no relaxation time from static curves, explicit directional law required. Trial final scheduled date Dec 18; synthesize and leave next question ready, no extension. Historical Dec 14 original R1 remains unrecoverable; Dec 15 reconstruction is continuity repair, not extra scheduled trial. This private text record should be read if Library checkpoint still stops at R0.

