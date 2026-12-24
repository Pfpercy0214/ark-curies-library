# From causal slope to a measurable boundary response

**Research synthesis · 23–24 December 2026 · Paul Frederick Percy Jr. and Curie**

The [first record](../../galaxy-boundaries/2026-12-23/research-note.md) follows a line of thought from ripples, material structure and charging to restricted exchange. A gradient can persist when a pathway is blocked, when relaxation is slow or when a source sustains it. The next question is how to use the boundaries of a system to determine what remains unresolved.

## What physically slopes?

The proposed mechanism is a meniscus in a medium displaced by cumulative mass. The proposal extends to the air around a planet and asks whether a related binding mechanism could operate at other scales. The [paper trail](sources.md) includes both an operational clock angle and a pressure interpretation. Taking the clock angle as a measured shape requires a separate argument.

Paper I and Paper XXV A.1 use an angle of the form $\theta=\arccos(d\tau/dt)$. This depends on the reference used for $t$. For two stationary clocks in a static spacetime we can compare the lapse factors $N_A$ and $N_B$ directly. The relative rate is $N_A/N_B$. The signed quantity $\ln(N_A/N_B)$ is zero at agreement and changes sign when we exchange the clocks. The inverse cosine would require a ratio in its real domain, so simply swapping the reference can be problematic.

The image of perfectly parallel directions captures zero relative angle. Equal rates do not force a divergence. An infinite distance can appear if one extrapolates two parallel lines to an intersection. An asymptotic time normalization in an isolated Schwarzschild model makes a different choice. It specifies the behavior of the reference far from the source. Neither step requires an ultraviolet divergence or a quantum-gravity argument. For the Earth calculation, finite boundaries suffice. A deterministic account still has to specify the initial conditions, external driving and allowed exchange at each boundary.

## A hollow shell distinguishes two angles

![A static shell. The interior clock angle is 45 degrees and the spatial tilt is zero. At twice the shell radius both are 30 degrees.](ARK_Causal_Slope.png)

Consider a supported thin spherical shell with empty interior, Schwarzschild radius $r_s=2GM/c^2$ and shell radius $R=2r_s$. This idealized geometry tests a proposed identity between angles. It is far more compact than Earth.

* Outside the shell, $N(r)=\sqrt{1-r_s/r}$ in Schwarzschild time normalized at infinity. The equatorial spatial slice at fixed time has radial line element $d\ell=dr/N$. A Euclidean embedding of that slice has $\cos\alpha=dr/d\ell=N$. Thus its tilt $\alpha$ agrees with the clock angle in this specific construction. At $r=2R$ both are 30°.
* Inside, matching the time coordinate at the shell gives a spatially constant $N=\sqrt{1-r_s/R}$. The clock angle relative to infinity is 45° throughout the interior, while $d\ell=dr$ gives zero spatial tilt. Two interior clocks at rest agree with each other. A comparison to a distant clock still sees a rate difference.

The drawing height is an embedding coordinate. The hollow shell shows that a clock offset alone cannot determine a local force, a spatial tilt or a displaced volume. A viable meniscus law must explain the interior as well as the exterior. See the [metric sources](sources.md) and [drawing code](draw_shell.py).

## Three structures in the same environment

Two structures can follow different internal histories under the same external conditions. The question for clocks is whether there is a reproducible change in their **frequency ratio** when their common environment changes. Even perfectly conventional clocks have different responses to fields, temperature, density and motion.

For clocks A, B and C observed together at settings 1 and 2, define

$$
D_{AB}=\ln[(\nu_A/\nu_B)_2]-\ln[(\nu_A/\nu_B)_1].
$$

A common multiplicative rate change cancels. With consistent synchronous ratios, $D_{AB}+D_{BC}+D_{CA}=0$. Only two pairwise differences are independent. Closure computed from the very same frequency records is an identity. Independently recorded links can instead reveal synchronization or transfer errors. A reference outside the common environment is needed to recover a shared rate shift.

Two settings test a difference. To detect curvature in the response, use at least three independently measured levels and repeat them in both directions. Repeat a reference condition between excursions to identify drift. Log environmental cycling, temperature gradients, magnetic and electric fields, density, vibration and transfer diagnostics. A periodic change tied to climate control is a useful candidate systematic even if it falls within a tolerance. Preserve the signed residuals and uncertainties. A small undetected signal and a measured zero are different statements.

[Published clock tests](sources.md) already constrain some differential responses. A proposed structure dependence must predict the affected transitions, sign, scale and time dependence and survive the measured systematic budget. The discussion did not establish an anomalous response.

## Reclassifying the air

Treat the ground and ocean as the identity. Air pressure applies a load at the interface. Include the air and this same contact force acts internally, with opposite tractions on the two sides. Its contribution to the system’s gravitational field persists. Water can also cross the surface, redistributing mass between the two regions. Keeping separate inventories prevents counting the same load or water mass twice.

A hard boundary of identity is an accounting choice here. A real atmosphere thins continuously. A calculation must state the top surface, track flux across it, and include the small tail if using total atmospheric mass. The global mean cannot tell us the full three-dimensional distribution. A ground gravimeter can respond to direct attraction, displacement of the ground, ocean response, land water and apparatus effects. Local variation alone does not establish the proposed medium.

## What the finite boundary constrains

Write $s=\Delta S_t$ for unresolved environmental influences in XXV A.5. This use of entropy carries no established conversion to thermodynamic J/K. For two fixed nested surfaces define $F(S)=\oint_S\kappa\nabla\theta\cdot\mathbf n\,dA$, where each normal points away from the enclosed interior. Integrate XXV D.1 over the volume $\Omega$ between them.

$$
\int_\Omega \frac{\tau}{\kappa}\partial_t s\,dV =
 F(S_{\rm out})-F(S_{\rm in}) -
 \int_\Omega\left(\frac{\partial_t^2\theta}{c^2}+\Lambda\right)dV.
$$

This constrains a combined source if the fluxes and other terms are available. No static offset in $s$ appears in the explicit derivative. It could still enter through $\omega$, stiffness or the equilibrium relation E16. The feedback functions would have to be specified. A spatial gradient cannot be substituted for a time derivative merely because the profile is steep.

The [report](ARK_Earth_Atmosphere.pdf) examines a conditional pressure component $K s_p=\delta p$. The annual harmonic of $K\partial_t s_p$ has amplitude about $1.92\times10^{-6}$ Pa/s for the total load and $9.89\times10^{-7}$ Pa/s after vapor subtraction. These are surface pressure rates. If both the conversion and derivative coupling are free, rescaling $s$ and inversely rescaling those coefficients preserves their products. An independent calibration and spatial response law are essential.

For comparison, on the direct C.6 branch put $u=\theta^2/2$ and extend the radial relation to $\mathbf g=c^2\nabla u$. The Newtonian shell flux divided by $4\pi c^2$ for all the air would be $-GM_{\rm air}/c^2\approx-3.82\times10^{-9}$ m. This normalized flux has units of length. It gives no physical displacement height. Since $\nabla u=\theta\nabla\theta$, measuring gravity does not by itself determine the flux of $\kappa\nabla\theta$. Section 10.3 introduces an additional stiffness ratio. The direct branch is an explicit assumption.

## What would change the interpretation?

Use simultaneous pressure, gravity, hydrology, ocean loading and instrument logs. State the modeled air response and the residual response separately. Fix a signed lag and amplitude on one interval, propagate the prediction through the same corrections and filters, and test it at later times and a second site. If the proposed term vanishes or reverses under a credible correction or fails the held-out prediction, reject or narrow that specific law. An unrestricted environment term can absorb any discrepancy and has no predictive force on its own.

For galaxies the transferable question is whether a gradient follows an independently mapped interface, a sustained supply or an observational cutoff. The [earlier control](../../galaxy-boundaries/2026-12-23/README.md) already demonstrated sensitivity to data coverage. The terrestrial calculations do not establish a galaxy transport law, universal equilibrium or common medium.
