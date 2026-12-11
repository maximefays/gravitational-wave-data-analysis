---
id: BURST-EXPOSURE-001
title: Interpreting waveform-dependent burst sensitivity and rate limits
domain: burst-searches
status: source-reviewed
summary: Relate a per-pipeline injection threshold to an efficiency curve, a joint-search rule and the sensitive spacetime volume.
aliases: [O4a long-duration transients, cWB, PySTAMPAS, root-sum-square strain, waveform sensitivity, Poisson rate upper limit]
sources: [PAPER-LVK-LONG-O4A]
prerequisites: [STAT-TRIALS-001, BAYES-SELECT-001]
related_concepts: [BURST-TRACK-001, ML-TRANSFER-001, BURST-DELAY-001]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Interpreting waveform-dependent burst sensitivity and rate limits

For a fixed waveform family and amplitude, define recovery by a trigger inside the injection time and frequency support and above the chosen inverse false-alarm-rate threshold. The O4a long-duration search used iFAR above 50 years per pipeline. Its Fig. 3 reports the lower of the two strain amplitudes at 50% efficiency for each waveform. The strain coordinate is \(h_{\rm rss}^2=\int(h_+^2+h_\times^2)dt\), with \(h_{\rm rss}\) in strain √s. The antenna response still acts on each polarization, so orientation, sky distribution, noise epoch and morphology belong in the efficiency specification. [LVK, arXiv v2, §V, Eq. (1) and Fig. 3](https://arxiv.org/abs/2507.12282v2)

For paired injections, let \(A,B\) denote passing the two searches. The probability of recovery by either is \(P(A)+P(B)-P(A\cap B)\). At one amplitude, two pipelines with 50% efficiency can jointly recover anything from 50% to 100%, depending on coincidence of recoveries. Picking the better per-waveform curve does not measure that union. A combined candidate ranking also needs the union background at its stated operating point. The two pipelines share strain, glitches and deadtime. Treating their peaks or time-slide triggers as independent can miscalibrate both the central estimate and uncertainty.

For events uniform in Euclidean volume and time with rate density \(R\), independent Poisson arrivals and detection probability \(\epsilon(r)\) averaged over the specified source distribution, thinning gives mean count \(R\langle VT\rangle\), with \(\langle VT\rangle=4\pi T\int_0^{r_{\max}} r^2\epsilon(r)dr\). For zero qualifying events and negligible background the one-sided 90% upper rate is \(-\log(0.1)/\langle VT\rangle\). The single 50%-efficiency distance cannot determine that integral. A different morphology or redshift-dependent population requires new weights and a new exposure. The paper uses the cWB result for its eccentric-binary rate table. Section VI caps the integral at the most distant injection sampled. The authors report that extrapolation beyond that range in O3 underestimated the cWB rate upper limit by about a factor of five averaged over the eccentric-binary waveforms. The O3 Zebragard result was unaffected. Multiplication by the radial volume factor makes even a small spurious efficiency at large distance consequential. [LVK, §§V–VI, Eq. (2), Fig. 4 and Table I](https://arxiv.org/abs/2507.12282v2)

The reported O4a cWB and PySTAMPAS loudest remaining triggers had iFARs of 0.70 and 0.49 years after the paper's treatment of known compact binaries. Those observed results describe the published search. The probability identities and exposure argument here are analytic checks.

## Analysis workflows

- [Designing and reviewing an all-sky long-duration burst search](methodology/BURST-LONG.md)
- [From a recovered injection population to sensitive spacetime volume and rate](methodology/INJECTIONS-POPULATION.md)
- [Measuring transient-search recovery with injections](methodology/INJECTIONS-RECOVERY.md)
- [Follow a gravitational-wave alert with electromagnetic observations](methodology/MULTIMESSENGER-FOLLOWUP.md)
- [Report candidates, sensitivity and upper limits in a gravitational-wave analysis](methodology/REPORTING.md)
