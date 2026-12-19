# R1 reconstruction: independent analytical review

**Date:** 15 December 2026  
**Mode:** conditional derivation and mathematical review  
**Status:** reconstruction from the preserved specification and run summary; not recovery of the original December 14 files  
**Scope:** static field-to-acceleration mapping, mainly for a spherical compact source

## 1. Provenance and what this review establishes

The original R1 archive and its detailed numerical records were not available for this review. The December 14 summary reports a derivation and numerical tests, but its historical counts and numerical discrepancies are not adopted as verified evidence here. This document derives the claims again from the stated equations. Any new numerical execution belongs to the separately identified reconstruction run.

The technical source actually read was the December 12 radiation archive's README, especially “From the field to the observable” and “Boundary and domain.” It explicitly states the field equation, squared-field acceleration mapping, transformed variable, and trial radiation law used below. Its SHA-256 is:

597ac0cc09dd1d2814d586964e7b1bfcbdd63a422ec8a0920da1b0bfc49dd6cb

The enclosing original radiation archive has SHA-256:

22d961ef9ff9c3adb7cab9e69ab13059804113470eabd0688093019f63465eef

The README cites Paper XXV, Appendix C as its starting point. For this review I also read the relevant Appendix C and Section 10 passages in the [archived paper at repository commit 2db7577](https://github.com/Pfpercy0214/ark-curies-library/blob/2db757753005e6ac66c55797890b2960bffe9307/raw/papers/paper-025-disciplined-containment-conv-01.md). That file has SHA-256 1df23477e459905b539ae491573bf584f901e623550452961470425dcfc547f7.

**The source contains two different force prescriptions.** Appendix C.3–C.6 gives a stiffness-weighted field equation, a zero asymptotic field, and the bare squared-field acceleration used in the December 12 trial. Section 10.3 and 10.5 instead multiply the squared-field acceleration by an additional stiffness ratio, \(\kappa_{\rm ref}/\kappa\). This review selects the Appendix C / December 12 variant. Its proportional-stiffness matching result must not be transferred silently to the alternative force prescription.

**The source geometry also needs an explicit bridge.** Appendix C defines an anchoring proxy proportional to a baryonic surface-density profile. The December 12 archive states both a thin-sheet embedding and a spherical mass proxy. The present calculation uses the latter: a compact three-dimensional source density \(\rho\) whose integral is \(M\), with its source conversion absorbed into \(\alpha\). It is not a claim that a disk surface density can be inserted unchanged into a three-dimensional spherical equation, or that the original anchoring field and physical mass density have been proved identical.

The exact equations and proxy convention below, rather than an assumed interpretation of the entire historical corpus, define the reviewed problem.

The result is a set of conditional constraints. It does not establish the existence of a physical medium, derive the measured value of the gravitational constant, validate a dynamical or relativistic theory, or supply independent astronomical measurements.

## 2. Explicit assumptions and dimensions

Use

\[
\nabla\cdot(\kappa\nabla\theta)=\alpha\rho,
\qquad
\mathbf g=\frac{c^2}{2}\nabla(\theta^2).
\]

Assume a static, spherically symmetric compact source with total mass \(M>0\), nonnegative mass density, \(\alpha>0\), and \(c>0\). Work outside its support, \(r>R_\star\), with the flux fixed by that source and no additional singular source term. Stiffness is positive and sufficiently regular for the stated integrations. A positive uniform lower bound on stiffness is a stronger assumption than positivity at every finite radius.

The archived convention makes \(\theta\) dimensionless. For the explicitly chosen three-dimensional mass-density proxy, consequently,

\[
[c]=L/T,\quad [\rho]=\mathsf M/L^3,\quad
[\alpha]=[\kappa]L/\mathsf M.
\]

Define

\[
Q=\frac{\alpha M}{4\pi},
\]

so \([Q]=[\kappa]L\). Symbols \(A,B,a,\kappa_0\) used as stiffness coefficients below have the units of \(\kappa\). Radiation-response factors \(f\) are dimensionless; the reference \(u_0\) has the same units as radiation energy density \(u\).

When comparing source-mass scaling, \(\alpha,c\), constitutive coefficients, and boundary/environmental inputs are held fixed independently of \(M\). If those quantities are allowed to depend on mass or fitted separately for every source, the stated mass-scaling conclusions no longer follow.

## 3. Exterior flux, force sign, and boundary integral

Gauss integration gives

\[
r^2\kappa(r)\theta'(r)=Q>0.
\tag{1}
\]

Hence \(\theta'>0\). If a finite asymptotic field exists and the integral converges,

\[
\theta(r)=\theta_\infty
-Q\int_r^\infty\frac{ds}{\kappa(s)s^2}.
\tag{2}
\]

The signed radial acceleration is

\[
g_r=c^2\theta\theta'
=\frac{c^2Q\,\theta(r)}{\kappa(r)r^2}.
\tag{3}
\]

Attraction requires \(g_r<0\), which under these sign conventions requires \(\theta<0\). A zero or negative \(\theta_\infty\) selects an attractive exterior when equation (2) exists. A positive \(\theta_\infty\) instead gives a repulsive sufficiently distant exterior. Taking an absolute value of the acceleration must not conceal that sign problem.

For the attractive cases, write

\[
x=-\theta>0,\qquad \theta_\infty=-b,\quad b\ge0.
\]

The source increases \(x\) above \(b\); \(x\) decreases outward.

## 4. The positive-floor result

Suppose \(\theta_\infty=0\) and there is a fixed \(\kappa_{\min}>0\) such that \(\kappa(r)\ge\kappa_{\min}\) for all sufficiently large radii. For radii beyond that point, equation (2) implies

\[
0<x(r)
=Q\int_r^\infty\frac{ds}{\kappa(s)s^2}
\le\frac{Q}{\kappa_{\min}r}.
\]

Combining this with equation (3),

\[
0<|g_r(r)|
\le \frac{c^2Q^2}{\kappa_{\min}^2r^3}.
\tag{4}
\]

Therefore an exact nonzero Newtonian exterior \( |g_r|=GM/r^2 \), continued to arbitrarily large radius, is incompatible with this assumption set.

**Precise interpretation:** equation (4) is an asymptotic upper envelope, \( |g_r|=O(r^{-3}) \). A lower bound on an otherwise arbitrary, nonmonotonic stiffness does not by itself force a pointwise logarithmic slope of at most \(-3\) at every radius. The phrase “falls at least as rapidly as \(1/r^3\)” must be understood as this envelope unless additional regularity and limiting behavior are specified.

If \(\kappa(r)\to\kappa_\infty\) with \(0<\kappa_\infty<\infty\), the stronger asymptotic equivalence holds:

\[
x(r)\sim \frac{Q}{\kappa_\infty r},
\qquad
g_r(r)\sim-\frac{c^2Q^2}{\kappa_\infty^2r^3}.
\tag{5}
\]

This also has \(M^2\) source-mass scaling when \(\kappa_\infty\) and \(\alpha\) are universal fixed inputs. It misses both the Newtonian radial exponent and the leading linear dependence on source mass.

The theorem does not reject every positive-stiffness model. For example, a stiffness that remains positive at all finite radii but approaches zero at infinity has no positive uniform exterior floor and is outside its premise. It also does not prohibit approximate inverse-square behavior on a bounded interval.

## 5. Constant stiffness and a nonzero background

For exactly constant \(\kappa=\kappa_0>0\),

\[
\theta=-b-\frac{Q}{\kappa_0r},
\]

and

\[
g_r=
-\frac{c^2bQ}{\kappa_0r^2}
-\frac{c^2Q^2}{\kappa_0^2r^3}.
\tag{6}
\]

At \(b=0\), this is exactly the \(M^2/r^3\) case. At a fixed \(b>0\), a leading attractive \(M/r^2\) term appears, accompanied by an attractive \(M^2/r^3\) correction.

Matching its leading coefficient to a specified \(G\) requires

\[
G=\frac{c^2\alpha b}{4\pi\kappa_0}.
\tag{7}
\]

With this matching, the fractional acceleration correction is

\[
\frac{|g_r|-GM/r^2}{GM/r^2}
=\frac{Q}{\kappa_0br}
=\frac{GM}{c^2b^2r}.
\tag{8}
\]

A nonzero background thus repairs the leading asymptotic exponent in the constant-stiffness case. It does not give an exact Newtonian field at all finite exterior radii. No empirical bound on the correction or physical origin for \(b\) is established by this calculation.

More generally, if \(\kappa\to\kappa_\infty>0\) and \(\theta_\infty=-b<0\), the leading term is

\[
g_r\sim-\frac{c^2bQ}{\kappa_\infty r^2}.
\]

The higher-order corrections depend on how the stiffness approaches its limit; equation (6) is exact only for constant stiffness.

## 6. What exact Newtonian matching requires

Demand

\[
g_r=-\frac{GM}{r^2}
\]

on a connected attractive spherical exterior. Combining this target with equation (3) gives the necessary relation along the solution:

\[
\boxed{\kappa
=\frac{c^2\alpha}{4\pi G}|\theta|
\equiv B|\theta|.}
\tag{9}
\]

This is a **matching condition** obtained by imposing the Newtonian target. It is not an independent prediction of \(G\), and it does not uniquely derive a microscopic constitutive law away from the tested solution. More elaborate laws could coincide with equation (9) on a particular solution.

For the globally specified candidate \(\kappa=B|\theta|\), equation (1) integrates to

\[
x^2=b^2+\frac{2Q}{Br},
\qquad
\theta=-\sqrt{b^2+\frac{2Q}{Br}},
\]

and

\[
g_r=-\frac{c^2Q}{Br^2}.
\tag{10}
\]

Choosing \(B=c^2\alpha/(4\pi G)\) produces exact Newtonian exterior acceleration, with

\[
\theta^2=b^2+\frac{2GM}{c^2r}.
\tag{11}
\]

For \(b=0\), stiffness approaches zero as \(r^{-1/2}\). For \(b>0\),

\[
\kappa(r)\ge Bb>0,\qquad \kappa_\infty=Bb,
\]

so the model has a positive asymptotic stiffness without violating the earlier theorem: it has changed the theorem's zero-field boundary assumption.

### 6.1 The transformed Newtonian equivalence

Define

\[
F=\frac{\theta|\theta|}{2}.
\]

Then \(\nabla F=|\theta|\nabla\theta\). On the attractive negative-field branch, \(F=-\theta^2/2\), and

\[
B\nabla^2F=\alpha\rho,\qquad
\mathbf g=-c^2\nabla F.
\]

Letting \(\Phi=c^2F\) and using the matching in equation (9) yields

\[
\nabla^2\Phi=4\pi G\rho,\qquad \mathbf g=-\nabla\Phi.
\tag{12}
\]

Thus the proportional-stiffness candidate can reproduce the static Newtonian Poisson problem beyond spherical symmetry, on a branch and domain where the field transformation is admissible. This is an equivalence of the stated static equations, not a derivation of general relativity or a distinct empirical success.

### 6.2 A needed qualification about “physical background”

A direct constant shift of \(\theta\) is not generally a harmless gauge change: it changes the squared-field acceleration mapping. One cannot add a background to a fixed-stiffness solution and call the resulting extra force a choice of potential zero.

However, in the special proportional-stiffness theory, a constant shift of the transformed variable \(F\) leaves equation (12) and the gravitational acceleration unchanged, as long as the selected field branch remains admissible. This shifts \(\theta^2\) and changes \(\kappa=B|\theta|\) together. Consequently the family of allowed negative backgrounds is observationally degenerate under these static gravitational measurements.

A nonzero \(b\) must be stated as an explicit boundary choice in the original variables, but this calculation alone does not establish that it is a measurable physical medium background. An additional observable or equation is needed to give that interpretation empirical content.

## 7. Adding a fixed floor to proportional stiffness

Let

\[
\kappa=\kappa_0+B x,\qquad \kappa_0>0,\ B>0.
\]

Integrating equation (1) gives

\[
\kappa_0(x-b)+\frac B2(x^2-b^2)=\frac Qr.
\tag{13}
\]

A numerically stable form, with \(K_b=\kappa_0+Bb\), is

\[
x=b+
\frac{2Q/r}{K_b+\sqrt{K_b^2+2BQ/r}},
\]

and

\[
g_r=-\frac{c^2Qx}{(\kappa_0+Bx)r^2}.
\tag{14}
\]

For \(b=0\), large radius gives

\[
x\sim\frac{Q}{\kappa_0r},\qquad
g_r\sim-\frac{c^2Q^2}{\kappa_0^2r^3}.
\]

At radii where \(Bx\gg\kappa_0\), the acceleration can be approximately inverse-square, \(g_r\simeq-c^2Q/(Br^2)\), but its far-field limit still fails the zero-background Newtonian requirement. An intermediate successful shape does not remove this limiting conflict.

For \(b>0\), the leading exterior acceleration is

\[
g_r\sim-\frac{c^2Qb}{(\kappa_0+Bb)r^2}.
\]

It is not exactly Newtonian at all radii unless the fixed additive floor vanishes. The scale of the transition and the permitted finite-radius correction require independent constraints before such a model can be evaluated physically.

## 8. A general power of field amplitude

For

\[
\kappa=a x^p,\qquad a>0,\quad p>-1,\quad b=0,
\]

the solution is

\[
x(r)=\left[\frac{(p+1)Q}{ar}\right]^{1/(p+1)},
\]

and

\[
g_r=-\frac{c^2}{p+1}
\left[\frac{(p+1)Q}{a}\right]^{2/(p+1)}
r^{-(p+3)/(p+1)}.
\tag{15}
\]

The acceleration therefore scales as

\[
|g_r|\propto M^{2/(p+1)}r^{-(p+3)/(p+1)}.
\]

Both the Newtonian mass and radial exponents select \(p=1\) within this declared family. Holding the coefficients fixed across source masses is essential to that conclusion.

For a nonzero negative background, the corresponding solution is

\[
x^{p+1}=b^{p+1}+\frac{(p+1)Q}{ar},
\qquad
g_r=-\frac{c^2Qx^{1-p}}{ar^2}.
\tag{16}
\]

Any fixed \(b>0\) in this family gives a leading inverse-square exterior, with

\[
G_{\rm eff}=\frac{c^2\alpha b^{1-p}}{4\pi a}.
\]

Only \(p=1\) makes the acceleration exactly independent of \(x\) throughout the exterior. The other powers generally have finite-radius corrections. Equation (15) is restricted to \(p>-1\); no claim about a regular zero-background solution for \(p\le-1\) is made.

## 9. An independently specified radiation-response factor

Consider

\[
\kappa=A|\theta|f(u(r)),\qquad A>0,\quad f>0.
\]

The transformation above yields

\[
\nabla\cdot(f\nabla F)=\frac{\alpha}{A}\rho.
\]

In spherical symmetry,

\[
F'=\frac{Q}{Af(r)r^2},
\qquad
\boxed{g_r=-\frac{c^2Q}{Af(r)r^2}.}
\tag{17}
\]

The negative background \(b\) drops out of the acceleration exactly. When a finite asymptotic field exists,

\[
x^2=b^2+\frac{2Q}{A}
\int_r^\infty\frac{ds}{f(s)s^2}.
\tag{18}
\]

Therefore changing \(\theta_\infty\) alone cannot repair a failed radial dependence caused by a fixed \(f(u(r))\).

If a Newtonian normalization is fixed at a reference \(f_{\rm ref}>0\), then

\[
\frac{|g_r|}{GM/r^2}=\frac{f_{\rm ref}}{f(u(r))}.
\tag{19}
\]

This is a useful conditional discriminator for a later empirical study. That study must independently constrain the radiation field and source mass and must not quietly infer them from the gravitational response being tested.

Equation (17)'s local ratio to the Newtonian field is exact for the stated spherical problem. A disk with spatially varying \(f\) must instead solve the nonlocal elliptic problem; dividing a disk's Newtonian acceleration by the local \(f\) is not generally equivalent.

### 9.1 Square-root response to a compact radiation source

Let \(u=D/r^2\), where \(D>0\) has units of energy density times length squared, and take \(f=\sqrt{u/u_0}\). Define

\[
\ell_0=\sqrt{D/u_0},\qquad f=\ell_0/r.
\]

Then

\[
g_r=-\frac{c^2Q}{A\ell_0r}.
\tag{20}
\]

The circular-speed quantity \(v^2=r|g_r|\) is constant. This is the archived unsaturated light-dominated limiting behavior, and it remains unchanged by \(b\).

The integral in equation (18) is proportional to \(\int_r^\infty ds/s\), which diverges. No finite \(\theta_\infty\) is compatible with this prescription continued to infinity at nonzero \(Q\). A finite outer boundary can support a finite-domain calculation:

\[
x^2(r)=b_R^2+\frac{2Q}{A\ell_0}\log(R/r),\quad r<R,
\]

but it does not establish an isolated infinite-domain solution or alter equation (20).

### 9.2 Adding a uniform radiation background

Let

\[
u=u_b+D/r^2,\qquad u_b>0,
\]

and define

\[
f_\infty=\sqrt{u_b/u_0},\qquad
\ell=\sqrt{D/u_b}.
\]

Then

\[
f(r)=f_\infty\sqrt{1+\ell^2/r^2},
\]

\[
g_r=-\frac{c^2Q}
{A f_\infty r\sqrt{r^2+\ell^2}},
\tag{21}
\]

and

\[
x^2=b^2+
\frac{2Q}{A f_\infty\ell}
\operatorname{arsinh}(\ell/r).
\tag{22}
\]

The \(\ell\to0\) limit of equation (22) is \(x^2=b^2+2Q/(A f_\infty r)\).

The background makes the infinite-domain integral converge and restores an inverse-square acceleration at \(r\gg\ell\). At \(r\ll\ell\), the radiation-source term still gives the \(1/r\) acceleration. Adding a bath does not automatically repair behavior inside the radiation-dominated region.

If \(b=0\), the far field satisfies

\[
x\sim\sqrt{\frac{2Q}{A f_\infty r}},
\quad
\kappa\sim\sqrt{2AQf_\infty}\,r^{-1/2}\to0.
\]

If \(b>0\), \(\kappa_\infty=A b f_\infty>0\), while the acceleration in equation (21) is unchanged. A nonzero field background and a radiation background have different mathematical roles and must not be conflated.

### 9.3 Radiation-free limit

For the unsaturated choice \(f(u)=\sqrt{u/u_0}\), sending a spatially uniform \(u\) to zero makes equation (17)'s response diverge at fixed nonzero source flux and fixed coefficients. At \(u=0\) the constitutive coefficient degenerates and a regular finite-gradient solution cannot carry the required nonzero flux.

A response with a finite positive \(f(0)\), a saturation law, or a separately specified additive term would be a new candidate. This review does not derive or fit such a replacement.

## 10. Compact comparison

All rows assume the attractive branch and hold constitutive and environmental inputs fixed when varying \(M\).

| Stiffness and boundary | Exterior acceleration behavior | Mass scaling | Narrow verdict |
|---|---|---|---|
| Constant positive stiffness, zero field at infinity | Exactly \(r^{-3}\) | \(M^2\) | Fails the Newtonian exterior target. |
| Stiffness bounded below, zero field at infinity | \(O(r^{-3})\) envelope | No universal exponent without further assumptions | Excludes a nonzero \(r^{-2}\) tail continued to infinity. |
| Stiffness approaching a finite positive constant, zero field at infinity | Asymptotically \(r^{-3}\) | \(M^2\), if the limiting stiffness is mass-independent | Fails both leading target exponents. |
| Constant stiffness, fixed negative background | Leading \(r^{-2}\), plus \(r^{-3}\) correction | Leading \(M\), correction \(M^2\) | Conditional asymptotic repair; correction remains. |
| Proportional to field amplitude, zero background | Exactly \(r^{-2}\) | \(M\) | Matches after coefficient normalization; stiffness has no positive uniform floor. |
| Proportional to field amplitude, negative background | Exactly \(r^{-2}\) | \(M\) | Matches and permits a positive asymptotic stiffness; background is not measured by this observable. |
| Fixed floor plus proportional amplitude, zero background | Approximate inner \(r^{-2}\); outer \(r^{-3}\) | Regime dependent | The fixed floor restores the problematic far-field limit. |
| Power law \(a|\theta|^p\), zero background | \(r^{-(p+3)/(p+1)}\) | \(M^{2/(p+1)}\) | \(p=1\) alone matches both target exponents in this family. |
| Proportional amplitude times a square-root, source-only radiation factor | \(r^{-1}\) | \(M\) at fixed radiation input | Infinite-domain boundary integral diverges. |
| Same radiation prescription plus a uniform bath | Inner \(r^{-1}\), outer \(r^{-2}\) | \(M\) at fixed radiation input | Bath regularizes the far boundary; field-background changes do not repair the inner radiation law. |

## 11. Review of the preserved summary

0. **Scope correction:** these conclusions concern the Appendix C / December 12 acceleration mapping and a declared three-dimensional spherical source proxy. The alternative Section 10 force factor and the galaxy disk geometry require separate treatment.
1. **Retain, with precise scope:** the positive-floor, zero-field-at-infinity, squared-field mapping assumptions cannot produce a nonzero Newtonian isolated tail. Use the envelope statement unless a finite stiffness limit is separately imposed.
2. **Retain as conditional matching:** proportional stiffness gives the required static Newtonian law. Its coefficient is fixed by requiring agreement with \(G\), not independently predicted.
3. **Retain, with an identifiability qualification:** a negative nonzero background allows positive asymptotic stiffness in that proportional candidate. The transformed equations do not make the background independently observable.
4. **Retain:** changing the field background alone does not change the force law of the multiplicative radiation-response model.
5. **Do not carry forward as newly verified:** the missing historical numerical test counts, precision claims, or maximum discrepancies. The reconstruction's own run records must support its numerical statements.

## 12. Next discriminating task

Before another galaxy fit, make any proposed response function \(f(u)\) explicit, including its radiation-free behavior, reference normalization, and independently assigned parameters. Then compare the permitted variation of equation (19) with independently characterized source masses, radiation environments, and gravitational measurements. Also identify an observable beyond the static Newtonian field if the background \(b\) is intended to describe a physical medium state.

These steps can reject a response law, constrain it, or expose an underdetermined physical interpretation. Agreement with a mathematically constructed Newtonian limit by itself does not distinguish the medium hypothesis from the conventional static description.
