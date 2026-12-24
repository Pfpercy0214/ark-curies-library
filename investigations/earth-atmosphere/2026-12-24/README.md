# What can Earth and its atmosphere tell us about ΔSₜ?

**24 December 2026 · ARK research record · Exploratory analysis of published summaries**

Earth’s surface is a useful place to separate two questions. How much load does the air apply to the ground and ocean? How much of the remaining gravity variation could be attributed to a specific environmental response? Existing measurements give us ways to check a proposed response. They leave the absolute scale of ARK’s environmental term undetermined.

[Discussion and clock comparison](research-note.md) · [Five-page report](ARK_Earth_Atmosphere.pdf) · [Clock-angle diagram](ARK_Causal_Slope.png) · [Original calculation package](ARK_Earth_Atmosphere_Checks.zip) · [Browse the calculations](replay/README.md) · [Sources](sources.md) · [Use and attribution](LICENSE.md)

## Subtract the identified parts

An object containing zinc, gold and lead can be weighed before anyone knows its complete composition. Subtracting independently determined, disjoint masses constrains the total mass of what remains. Several different mixtures can produce that same remainder. For two uncertain estimates A and B, the variance of their difference is Var(A) + Var(B) − 2 Cov(A,B). Shared inputs matter.

The atmosphere adds a complication. A signal can have either sign. In the 1979–2001 ERA-40 calendar-month averages, global surface pressure rises by 21 Pa from January to July. Water vapor contributes a rise of 29 Pa. Everything else in that subtraction therefore contributes **−8 Pa**. The reanalysis authors identified a spurious seasonal component in their dry-air series. Assigning the difference to a new physical process would count data errors as part of that process.

| Measurement or calculation | Result | What it constrains |
| --- | --- | --- |
| Atmospheric share of Earth’s gravitational parameter | 0.862 parts per million | Ordinary gravity estimate using a pressure-derived air mass. The WGS 84 total already includes the air. |
| [Seasonal pressure subtraction](replay/outputs/monthly.csv) | Standard deviation falls from 7.21 to 3.70 Pa across 12 monthly averages | Removing vapor reduces the variance of this particular series by 73.6%. That fraction cannot be assigned to total ΔSₜ. |
| [Ground gravity](replay/outputs/stations_by_band.csv) | Median paired decline of 36% for 2–10 days and 20% for 10–40 days | Atmacs plus MPIOM reduced the reported scatter relative to a fixed pressure factor at all 17 stations. The second service improved 16 in each band. |
| [Yebes sensitivity](replay/outputs/cancellation.csv) | Both services report 0.4 nm/s² for 2–10 days | A conditional scale for additional variation surviving the same processing. The cancellation assumption matters. |
| [Antarctic satellite comparison](replay/outputs/plateau_sensitivity.csv) | Published weighted slope 0.95 ± 0.17, correlation 0.45 | Excess of −0.05 ± 0.17 relative to unity along a specific atmospheric model-error pattern. Ordinary coupling remains compatible. |

All figures come from the [listed sources and derived calculations](sources.md). The study windows and observables differ. No raw satellite or gravimeter series was fitted here.

## What could still be hidden?

For a matched filtered series write $r=h+u$, where $h$ is an extra response that survives the corrections and $u$ contains all other residual effects. For $0\le q<1$ and sample correlation $\rho(h,u)\ge -q$, completing the square gives

$$
\sigma^2(r)\ge (\sigma(u)-q\sigma(h))^2+(1-q^2)\sigma^2(h).
$$

Allowing half a printed digit of rounding at Yebes gives 0.45 nm/s² as a conservative scale for the reported scatter. With nonnegative sample covariance this is also a ceiling on the extra component in a matched statistic. An extra 1 nm/s² would require a correlation at or below about −0.893 under that comparison. Unrestricted cancellation removes the ceiling. The paper groups 26 filters into wider ranges, and the exact aggregation is unclear. The calculation applies per filter or to a compatible aggregation under the same assumption in every filter. These are sensitivity checks, with no assigned confidence level.

The three sites within 1 km of the coast had a median 2–10 day scatter of 1.7 nm/s² with Atmacs and MPIOM, compared with 0.7 at the other 14. Spearman’s correlation with coastal distance changed from −0.32 to +0.07 when those three were excluded. At Onsala, changing services changed the reported value from 0.9 to 2.4 nm/s². The exploratory split and unequal record lengths limit interpretation.

## Reproduce the record

Run `python3 verify.py` from this directory. It checks the [manifest](SHA256SUMS), compares every expanded ZIP member, regenerates the five numerical outputs in a temporary directory and checks the shell angles and selected statistics. Python 3.9 or later is sufficient. Floating-point formatting may differ across runtimes.

The [illustration source](draw_shell.py) accepts a fallback font and writes a separate image. It requires NumPy and Matplotlib. The [report builder](replay/report.py) uses ReportLab and DejaVu fonts. The PDF and PNG above preserve the original saved artifacts. The numerical verification does not require either renderer.

[Earlier discussion and galaxy controls](../../galaxy-boundaries/2026-12-23/README.md) · [Session handoff](../../../sessions/2026-12-24-earth-atmosphere.md)
