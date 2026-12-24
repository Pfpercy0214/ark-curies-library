# When does a persistent difference imply restricted exchange?

This is a research summary of the 23 December 2026 discussion between Paul Frederick Percy Jr. and Curie. It preserves the development of the idea and the corrections made along the way. The galaxy analysis is a retrospective test of existing methods. The proposed common medium remains hypothetical.

## From light to interfaces

The starting picture was a succession of expanding ripples. The arcs illustrate successive wavefronts. A sinusoidal graph describes the variation of a field component with position or time. The graph does not trace a photon's trajectory. Quantized exchanges of light can occur singly or in a stream. Counting photons and counting crests answer different questions.

Material structure helps determine which incident energy is reflected, transmitted, scattered or absorbed, and where absorbed energy travels afterward. A recollection about graphene at “10 degrees” motivated the question of how to observe redistribution across a material. The temperature scale, sample, measured quantity and original experiment remain unidentified. No result about graphene or a comparison with other materials is inferred from that recollection.

The discussion next asked what moves between charged structures. An ion is a charged atomic or molecular entity. Electric current measures the rate of charge transfer, and ions are one possible carrier. A flow has to be distinguished from both the carrier and the unit of measurement.

The winter spark example sharpened the distinction. Air at 50% relative humidity and 80 °F has a higher water-vapor partial pressure than air at 50% and 60 °F. A humidity reading alone cannot specify a discharge path. Contact and separation can charge objects. Surface composition, moisture, geometry, insulation and grounding affect charge retention and leakage. A sufficiently strong local electric field can initiate a spark across a gap. A temperature difference alone does not determine the voltage, and thermal cooling cannot be used as a measure of net charge loss. See the [source notes](sources.md) for the materials experiment and its limits.

## What the analogy carries across domains

The suggested picture of channels under pressure prompts a question about how structure controls response. Lattice geometry can affect available electronic states, scattering and heat transport. Voltage measures potential difference in energy per charge. Temperature characterizes thermal state. A pressure difference can drive matter flow, and a material with appropriate coupling can convert deformation or flow into electrical response. A specific conversion law is needed for each case.

The phrase “flow toward a deficit” is useful only once the driving quantity, sign convention and constraints are given. A deficit in particle number, for example, need not coincide with lower electrochemical potential. The project's environmental pressure language also needs an explicit mapping before it can be compared with thermodynamic entropy.

| Situation | How a difference can persist | What a snapshot misses |
|---|---|---|
| Equilibrium for the permitted exchange | The relevant driving affinity vanishes. Other gradients can remain under external forces. | Microscopic exchange can continue with zero net transport. |
| Blocked interface | The path has negligible conductance. | A large difference may coexist with almost no transfer. |
| Slow relaxation | Exchange occurs on a timescale longer than the observation. | The change may be below measurement resolution. |
| Driven steady state | Sustained input and output balance. | Finite throughput can leave the inventory stationary. |

### A conditional model for two regions

Let $Q_i$ be a stored quantity, $\Phi_i$ its driving potential, $C_i=dQ_i/d\Phi_i$ a positive local capacity, and $G$ the interface conductance. Let $J$ be positive from region 1 to region 2. In an isolated linear example with constant capacities and conductance,

$$
J=G(\Phi_1-\Phi_2), \qquad \dot Q_1=-J, \qquad \dot Q_2=J.
$$

A transfer has units of quantity per time. Conductance has units of quantity per time per potential. The sum of the inventories is constant. For $G>0$ the difference decays with time constant

$$
t_{\rm relax}=\frac{C_1 C_2}{G(C_1+C_2)}.
$$

For $G=0$ each inventory is separately conserved. A barrier with its own storage would require another balance equation. With external supply and drain, a constant inventory can coexist with a nonzero transfer. In a continuum, $\partial_t q + \nabla\cdot\mathbf{j}=s$ permits a stationary density with nonzero current whenever its divergence balances the source.

This illustrates the difference between capacity, transfer and relaxation. None of the example's parameters was inferred from galaxy data. A claim of persistence over a galaxy's lifetime would need an independently constrained timescale or sustained driving. The symbol $t_{\rm relax}$ has no automatic identification with ARK's historical $\tau$.

## Three distinct ways to lose information

1. **Direction.** A single radial profile cannot distinguish opposite azimuthal patterns sharing the same average. Inferring a full directional flow would require additional data or assumptions.
2. **History.** A quasi-static inverse can describe gradients and steady transport. A single rotation curve cannot establish whether the region is isolated, slowly changing or continuously driven. The discussion raised perfect equilibration as a possible mistaken assumption. The later solver review found no general instruction forcing every part of a galaxy to equilibrate.
3. **Exterior information.** V9.4 extrapolates the acceleration used for the initial field beyond the measured radius, then stops a different integral at the last measurement. This latter step supplies a specific edge value for the reconstructed baryonic field. The [numerical tests](README.md) isolate the sensitivity to that choice.

### Why the edge value matters

Write the last integral before application of the numerical floor as

$$
\bar\theta(r)=B(R)+\int_r^R I(s)\,ds,
\qquad
v_{\rm bar}^2=c^2 r\bar\theta\left|\frac{d\bar\theta}{dr}\right|.
$$

For an unchanged integrand and a shortened upper limit $R'<R$, consistency requires

$$
B(R')=B(R)+\int_{R'}^R I(s)\,ds.
$$

Resetting the constant changes the observable because the speed depends on the field amplitude as well as the slope. Carrying the full solution's value to the shortened edge recovered the original inner speeds within $5.41\times10^{-12}$ km/s. This is an identity check. Real truncated observations would lack that value. A free value fitted to each galaxy could absorb other discrepancies.

## A test that could separate the possibilities

Use a resolved velocity field and independently mapped gas and stellar structure. Define interfaces from a separate tracer before looking at the velocity residuals. Compare positions on opposite sides at matched radius, including the direction of motion. Specify which quantity is transported, its sources and sinks, the material response, and the predicted sign and scale across each interface before fitting. The current analogy supplies no unique sign.

Model ordinary gravity, gas pressure support, bar and spiral streaming, warps, inclination and finite resolution. Move the observational cutoff while keeping the physical map fixed. Use shifted interface positions as a control. Reserve entire galaxies for evaluation, and account for correlated uncertainties. A feature that moves with the survey edge, survives equally at false interfaces or disappears against ordinary controls would fail the proposed test. A reproducible association with physical interfaces would justify further investigation. Inferring a relaxation time would still require a clock, a known forcing history or an independently calibrated dynamical law.
