# R3A — A finite enclosure and a signed torsion-balance contrast

## Question and boundary model
Can a fixed saturating response be distinguished from the null by reversing the same source masses under controlled radiation states? The physical gate remains open; this session solves a prospective specified geometry and assesses sensitivity, not an actual instrument fit. ASRP trigger: treating a cold suspension as a cold gravitational interaction volume would mistake a temperature proxy for exposure. Corrective checks: finite shell transmission, explicit torque, warm-leak threshold, and ordinary torque controls.

The inherited negative-branch transformation gives Phi=c² theta|theta|/2, g=−grad Phi, div(f grad Phi)=4 pi G0 rho. Positive f and G0, fixed compact mass proxy rho and negative additive background. C.6 mapping only, not Section 10.3; the source proxy and nonzero background differ from historical C.3–C.5. Boundary at infinity: decaying physical perturbation with fixed negative background. The local harmonic expansion is valid inside the external source radii. f=1+B h(u/s), B=1/9, s=1e−9 J/m³; h=3x²−2x³ on 0≤x≤1 and unity above. These are the prior synthetic parameters, not independently determined. G_w=6.67430e−11 SI is an illustrative fixed warm calibration, G0=G_w f_w. No per-state fit. Null: f constant and same warm G.

Three concentric regions: cavity radius a=0.10 m, outer shell radius b=0.12 m, external warm f_w=10/9. Shell coefficient f_s=1 fixed across all states, a chosen effective coefficient, not a measured material property. Source pair: antipodal homogeneous 1 kg spheres of radius 0.025 m, centers at D=0.25 m, azimuth ±45° for mirrored configurations. Test pair: antipodal 0.05 kg spheres radius 0.01 m at x=±0.04 m. Both source spheres are entirely outside the shell; test spheres entirely inside cavity. No overlap. Sphere exterior field is that of its central point mass in the constant exterior; linear superposition adds the interface scattering. The test bodies are treated as passive fixed density samplers not new stiffness inclusions. Their own background and self-gravity contributions cancel in the ideal source reversal. Real test material may violate these assumptions.

## Exact spatial transfer (each harmonic)
For incident amplitude one, choose inner d_l r^l, shell C r^l+D_s r^(−l−1), exterior r^l+E r^(−l−1). Match potential and normal f times gradient at a and b with no surface source. At a:
C/d_l=(l+1+l f_c/f_s)/(2l+1)=A_l,
D_s/(d_l a^(2l+1))=l(1−f_c/f_s)/(2l+1)=Q_l.
Matching at b and eliminating E gives
d_l=(2l+1)f_w / [(l f_s+(l+1)f_w) A_l+(l+1)(f_w−f_s) Q_l (a/b)^(2l+1)].
The denominator is positive for the chosen coefficients. For all equal coefficients d_l=1; for f_s=f_w recover R2B. This solves the two interfaces, not a local G(T) multiplier. Flux continuity includes both sides once, as required by the Earth handoff.

## Integrated torque
Source pair potential in the cavity, apart from constants:
Phi(r,phi)=−2 G_w M/D sum over even l of d_l (r/D)^l P_l(cos(phi−beta)).
The volume torque is integral rho_test [r_vec cross (−grad Phi)]_z dV. For a homogeneous spherical test body wholly in a harmonic region, the gradient mean-value property gives the force as mass times central gradient. The internal lever-arm integral vanishes: integrate r'_i partial_j Phi by parts; the boundary term is proportional to n_i n_j, the volume term to delta_ij, both annihilated by the antisymmetric cross product. Thus the volume integral is exact for the stipulated passive homogeneous spheres, not a point-test approximation. Source reversal at fixed orientation yields signed difference
Delta T = 8 m G_w M/D sin(beta) sum over even l≥2 d_l (r/D)^l P'_l(cos beta).
The l=0 potential contributes no torque, odd modes cancel, and reversing beta reverses sign. Sum to l=40, compare l=20. Primary recurrence differentiates the Legendre recurrence. The no-interface Newtonian direct pairwise expression is 4mG_w M D r sin(beta) [(D²+r²−2Dr cos beta)^(-3/2)−(D²+r²+2Dr cos beta)^(-3/2)]. No target data entered.

## Computed sensitivity
Ideal blackbody u=4 sigma T^4/c. Keep exterior and shell unchanged. Warm 300 K reversal torque 4.1336590678e−12 N m; 4 K reversal torque 4.3129707868e−12 N m, difference +1.7931171901e−13 N m. Null same-apparatus contrast 0; homogeneous Newtonian source-reversal torque 4.1402753748e−12 N m. Relative contrast, not absolute G:

| Cavity ideal bath | Contrast vs 300 K |
|---|---:|
| 4 K | +4.3378449% |
| 20 K | +4.1552551% |
| 30 K | +1.4065962% |
| 40 K | 0 |
| 77 K | 0 |
| 300 K | 0 |

Replacing the finite shell by exterior coefficient throughout gives +4.1711093%, while retaining only quadrupole for the fixed shell gives +4.3328113%. Geometry is consequential; uniform-bath prediction +11.111% cannot be used as apparatus prediction. Exact synthetic saturation T=(s c/(4 sigma))^(1/4)=33.906834 K. In a deliberately uniform mixture u=(1−e)u_4+e u_300, e=0.0001631473 (0.0163147% energy-weighted warm admixture) reaches plateau. At e=1e−4 the contrast falls to 1.4054%; at e=1e−3 zero. This is NOT a real aperture-area or emissivity tolerance; a localized leak is anisotropic and requires radiative transfer and a spatial field solution. A 77 K shield alone would fail to cross this arbitrary plateau even with perfect blackbody equilibrium. Neither 33.9 K nor leakage threshold is universal: both depend on the uncalibrated s.

## Empirical feasibility and controls
Newman 2014 is a time-of-swing measurement with cold suspension and external source rings (R2B audit); no spatial radiation map was established. NIST/BIPM 2026 same apparatus replication had different configurations/locations, not a controlled radiation cycling experiment. Journal reports 57 ppm relative standard uncertainty; institutional abstract inconsistent, so use neither as radiation constraint. Carbone et al. 2007 and Pollack et al. 2006 experimentally demonstrate thermal-gradient torque pathways including gas/radiometer effects, outgassing and radiation pressure. No measured differential radiation map plus calibrated source geometry plus same-apparatus torque series found in inspected literature. The desired empirical comparison is underdetermined.

Prospective protocol: fix and survey source/test masses, centers, shell boundary and wall temperature/emissivity; measure spectral/angular radiance and view factors throughout the interacting regions (u=integral I_nu dnu dOmega /c), including apertures, optical readout and material regions. Hold mass geometry and one force calibration; alternate source configurations within each thermal condition, alternate cold/reference/intermediate/reference conditions in both directions (randomized or counterbalanced), repeat to detect drift, and keep measured temperature and pressure history. Define y=Delta T(state)/Delta T(reference)−1 after conventional corrections; propagate covariance from common reference, geometry, calibration and repeated measurements. Calibrate gradients and thermal expansion/position, fibre anelasticity or feedback gain, residual gas pressure and pressure extrapolation, outgassing, electromagnetic/electrostatic effects, optical power and radiation pressure. Run source-fixed and source-removed dummy cycles, independent radiance injection, temperature gradient reversal, pressure sweeps, repeated metrology; preserve source-synchronous backgrounds and their covariance. A rough directed absorbing-light scale 2 r pi R_test² u_300=1.54e−10 N m is ~859 times the illustrative difference; isotropic radiation cancels net force, specular reflection may double momentum transfer, and this scale is not a prediction of residual torque. Added ideal photon energy mass equivalent inside a=0.1 m is 2.86e−25 kg; this is not a full GR stress-energy budget; shell/support heat energy and moving equipment also require accounting. A perfect concentric ordinary Newtonian uniform shell has no interior gravity, but real nonuniform shell does. No double counting of material mass and radiation energy.

Use a single calibration and predeclared covariance-aware detection threshold. As planning illustration, 100 ppm contrast at 5 standard deviations needs <=20 ppm combined standard uncertainty plus a justified systematic error model; not a statistical claim for this apparatus. If both actual exposures are on plateau, a null cannot reject the stipulated law. If exposures genuinely straddle the frozen response and computed signed contrast is excluded by blind corrected data at predefined uncertainty, reject that candidate. With unknown f_s, material dependence, B, s, or actual u(x), results are sensitivity only. No fitted free boundary. R3B: obtain an independent exposure map and fixed measured geometry (or explicitly document absence), construct calibrated radiative transfer with finite apertures/wall emission, then solve the nonuniform elliptic field and integrated torque before a data test. Defer galaxies, lensing and clock/dynamic closures.

## Execution
Primary JavaScript calculation ran in a standalone execution call (IEEE-754); 7/7 checks. Distinct review call solved four interface equations numerically and differentiated energy; 4/4 checks. Both re-executed on assembly. See frozen code and JSON. No raw measurement, actual apparatus model, external validation, relaxation-time inference or empirical bound.
