---
id: SIGNIFICANCE-THRESHOLDS
title: Choosing between a fixed FAR, a loudest event and a background percentile
sources: [PAPER-LVK-LONG-O3, PAPER-LVK-LONG-O4A, PAPER-LVK-SHORT-O4A, PAPER-LVC-GW150914-CBC, PAPER-SUTTON-2010]
supporting_sources: [THESIS-BOUDART-2023]
concepts: [BURST-DESIGN-001, BURST-SLIDES-001, STAT-TRIALS-001]
---

# Choosing between a fixed FAR, a loudest event and a background percentile

| Quantity | What is measured | What else is needed for use |
|---|---|---|
| Background exposure \(T_{\rm bg}\) | Sum of valid search time in the noise realizations, in days or years. | Event counts and their dependence at the threshold. Exposure alone supplies neither an event rank nor its FAR. |
| Fixed FAR / iFAR | A rate of clustered accidental events per analyzed time, or its reciprocal. Map the specified rate to an event-score threshold using calibration noise. | Counting convention, ranking, valid exposure, ties, categories and trials. A finite score grid may only bracket the requested rate. Quote the achieved operating point or bound. |
| Loudest **background** event | The largest observed noise score under the chosen event and exposure definitions. | Specify strict inequality or treatment of ties. Zero background events may exceed the maximum for *any* exposure. A slide experiment with 50 years of exposure can resolve rates of order one per 50 years under a one-count convention. Exceeding its maximum is not a universal definition of 50-year iFAR. |
| Loudest **foreground** event | The largest score in the unshifted observing interval after specified cuts. | On-source time, selection and noise distribution of the maximum. A triggered search can ask what source amplitude would outperform the observed foreground maximum in 90% of injections. |
| Event-score percentile | Quantile of individual noise-event scores. | If \(q\) is the fraction of noise events below a fixed score and their pre-cut rate is \(r\), the exceedance rate is \(r(1-q)\) for continuous scores and a stable event population. Need \(r\) to give a FAR. |
| Window-maximum percentile | Quantile of the loudest event **per window** in a specified off-source trial. | For equal representative windows of length \(W\) this gives a per-window exceedance probability \(1-q\). Only under a homogeneous Poisson event model can one infer \(-\log(q)/W\) as an event rate. Define the maximum for empty windows. |

**Closed-box triggered example.** Sutton et al. used equal-duration GRB off-source segments to construct a distribution of loudest surviving clusters. For blind veto tuning they chose the segment closest to the 95th percentile of those maxima as a dummy on-source trial. A separate set and the *median* maximum estimated typical sensitivity. Once unblinded, the actual loudest surviving on-source event set the threshold for the reported amplitude upper limit. Thus “95th percentile” here identifies a tuning procedure, “90%” an injection recovery level, and the on-source maximum an observed threshold. The operational definition travels with each number. [X-Pipeline, Sec. III.E.1–3, Fig. 8](https://arxiv.org/pdf/0908.3665v2) · [Triggered search design](../BURST-DESIGN-001.md)

**All-sky examples.** O3 and O4a long used one event per 50 years for the individual searches. At that rate the expected number of accidents in analyzed foreground time \(T_0\) is \(T_0/(50\,{\rm yr})\). Under a stationary Poisson model the chance of at least one is \(1-\exp[-T_0/(50\,{\rm yr})]\). This is an average rate under the noise hypothesis, without a requirement to observe continuously for 50 years or a guarantee about the next trigger. O4a PySTAMPAS accumulated 108 years of background. O4a short instead published efficiencies at iFAR ≥100 years. The search duration and trials scope are indispensable to a corresponding significance. [O3 long, Secs. III–IV](https://arxiv.org/pdf/2107.13796v1) · [O4a long, Secs. III.B, V](https://arxiv.org/pdf/2507.12282v2) · [O4a short, Sec. V](https://arxiv.org/pdf/2507.12374v2)

**Before comparing pipelines.** State the purpose of the operating point (catalog selection, follow-up, rejection of the noise-only hypothesis, sensitivity comparison or upper limit). Select it using a physical or operational false-alarm budget, or match a published operating point for comparison. Document tuning data, noise calibration, event matching, foreground duration and uncertainties before examining the candidate being tested. Repeat estimation for each final event generator. For multiple pipelines working on the same data, compare efficiencies at equal individual FAR or calibrate one union; explicitly identify which is being reported. Boudart's chapter 6 gives an example of a ten-year iFAR mock-data comparison and a separate 50-year comparison to O3. Different injection crowding and matching rules limit attribution of the differences. [Boudart, Secs. 6.2.4–6.2.5](https://orbi.uliege.be/handle/2268/308320) · [Finite-slide counting](../BURST-SLIDES-001.md) · [Trials](../STAT-TRIALS-001.md)

**Scope.** Report the conditioning population, units, trials and event selection for every threshold. Fixed-rate comparisons recur in LVK all-sky publications. A desired rate, a particular percentile, an on-source duration or an interpolation rule is a search-design choice. Above the last measured noise event, state the empirical significance bound or an explicitly model-dependent estimate. [O1 PyCBC, Sec. III, Eq. (8), Sec. V](https://arxiv.org/pdf/1602.03839v3) · [Significance procedure](SIGNIFICANCE-SLIDES.md)

## Related references

- [BURST-DESIGN-001](../BURST-DESIGN-001.md)
- [BURST-SLIDES-001](../BURST-SLIDES-001.md)
- [STAT-TRIALS-001](../STAT-TRIALS-001.md)
- [Detection of minute-long Gravitational Wave transients using Deep Learning methods](https://orbi.uliege.be/handle/2268/308320) · ORBi deposited thesis, 26 September 2023
