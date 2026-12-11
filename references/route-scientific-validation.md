# Scientific validation

What does the calibration establish, conditional on which data, trials, tuning and exposure?

[How conditioning changes from one bin to a catalog](syntheses-network-conditioning-from-bin-to-catalog.md)

[Study records and bundled artifacts](experiments.md)

## [Interpreting waveform-dependent burst sensitivity and rate limits](BURST-EXPOSURE-001.md)

Relate a per-pipeline injection threshold to an efficiency curve, a joint-search rule and the sensitive spacetime volume.

BURST-EXPOSURE-001 · O4a long-duration transients, cWB, PySTAMPAS, root-sum-square strain, waveform sensitivity, Poisson rate upper limit

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md), [BAYES-SELECT-001](BAYES-SELECT-001.md)

Evidence · source_checked, derivation_checked

## [Time-slide background variance from reused single-site triggers](BURST-SLIDES-001.md)

Distinguish additional shifted coincidences from independent noise exposure, and derive the variance floor in a fixed-bin model.

BURST-SLIDES-001 · time slides, coincidence background, variance saturation

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md)

Evidence · source_checked, derivation_checked

## [Frequency-band residual test for a matched-filter trigger](CBC-BANDCHI-001.md)

Derive Allen's consistency statistic and its real or complex degrees of freedom for a predetermined waveform and independent Gaussian frequency bands.

CBC-BANDCHI-001 · Allen chi-squared, frequency-bin veto, signal consistency

Prerequisites · [STAT-MATCH-001](STAT-MATCH-001.md)

Evidence · source_checked, derivation_checked

## [Noncentral consistency statistics for mismatched signals](CBC-VETOPOWER-001.md)

Bound the expected frequency-residual power when a real signal misses a matched-filter template, including loud-signal veto failures.

CBC-VETOPOWER-001 · mismatch noncentrality, signal consistency bias, glitch rejection

Prerequisites · [CBC-BANDCHI-001](CBC-BANDCHI-001.md), [CBC-METRIC-001](CBC-METRIC-001.md)

Evidence · source_checked, derivation_checked

## [Nuisance-conditional calibration of neural detection statistics](ML-CFAR-001.md)

Distinguish equality of conditional score distributions from pooled FAR calibration and finite rare-tail evidence.

ML-CFAR-001 · CFARnet, CFAR, maximum mean discrepancy, rare-event calibration, neural detection statistic, weak signal detection, conditional false-alarm rate

Prerequisites · [ML-TRANSFER-001](ML-TRANSFER-001.md)

Evidence · source_checked, derivation_checked

## [Finite calibration and the resolution of conformal ranks](ML-CONFORMAL-001.md)

Derive an operating-point guarantee from exchangeability and determine when finite calibration forces an uninformative decision.

ML-CONFORMAL-001 · split conformal, exchangeable ranks, marginal coverage, outlier testing

Prerequisites · [ML-CFAR-001](ML-CFAR-001.md)

Evidence · source_checked, derivation_checked

## [Prediction sets under covariate and group shifts](ML-CONFORMAL-SHIFT-001.md)

Determine when reweighting can transport a prediction set and when the only guaranteed set includes every label.

ML-CONFORMAL-SHIFT-001 · importance-weighted conformal, Mondrian calibration, stratified coverage, support overlap

Prerequisites · [ML-CONFORMAL-001](ML-CONFORMAL-001.md)

Evidence · source_checked, derivation_checked

## [Data-dependent simulation-based calibration ranks](ML-SBC-001.md)

Construct a diagnostic that can detect a posterior estimator which ignores the measured strain.

ML-SBC-001 · posterior ranks, simulation-based calibration, SBC, joint likelihood diagnostic

Failure cases · [FAIL-PRIOR-RANK-001](FAIL-PRIOR-RANK-001.md)

Evidence · source_checked, derivation_checked

## [Predictive likelihoods for anytime-valid evidence](STAT-ANYTIME-001.md)

Construct an optional-stopping guarantee from predictable densities and identify why a running composite-null e-process can lack the martingale property itself.

STAT-ANYTIME-001 · e-process, Ville inequality, test martingale, anytime p-value, confidence sequence

Prerequisites · [STAT-SPLITLR-001](STAT-SPLITLR-001.md)

Failure cases · [FAIL-ADAPTIVE-NUMERATOR-001](FAIL-ADAPTIVE-NUMERATOR-001.md)

Evidence · source_checked, derivation_checked

## [Clustered exceedances and the extremal index](STAT-EXTINDEX-001.md)

Count rare clusters from the no-exceedance probability and distinguish clustered extremes from a change in the one-point tail.

STAT-EXTINDEX-001 · extremal index, compound Poisson limit, effective trials, cluster arrival rate

Prerequisites · [STAT-EXTREME-001](STAT-EXTREME-001.md)

Evidence · source_checked, derivation_checked

## [Extreme values and level crossings in a searched statistic](STAT-EXTREME-001.md)

Estimate which assumptions connect a finite search maximum, fitted block maxima and an excursion of a smooth random field.

STAT-EXTREME-001 · extreme-value theory, Gumbel, Fréchet, Weibull, random field theory, look-elsewhere effect, rare-event calibration, Davies bound, upcrossings, distromax

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md)

Failure cases · [FAIL-EXTREME-001](FAIL-EXTREME-001.md)

Evidence · source_checked, derivation_checked

## [False discoveries across a prespecified family of searches](STAT-FDR-001.md)

Control the expected fraction of mistaken rejections or the chance of any mistake using valid p-values for the complete individual searches.

STAT-FDR-001 · false discovery rate, Benjamini–Hochberg, multiple-hypothesis testing, familywise error rate, Bonferroni, catalog selection

Prerequisites · [STAT-TRIALS-001](STAT-TRIALS-001.md)

Evidence · source_checked, derivation_checked

## [Estimating extremal clustering from interexceedance gaps](STAT-GAPS-001.md)

Infer within-cluster and between-cluster time scales from the scaled gap law, and diagnose the threshold and run parameter used to decluster.

STAT-GAPS-001 · intervals estimator, Ferro–Segers, K-gaps, threshold declustering

Prerequisites · [STAT-EXTINDEX-001](STAT-EXTINDEX-001.md)

Evidence · source_checked, derivation_checked

## [Tail extrapolation from scores above a threshold](STAT-POT-001.md)

Separate the rate of reaching a threshold, the conditional excess distribution and the transfer from sample tails to event false alarms.

STAT-POT-001 · peaks over threshold, generalized Pareto distribution, return level, threshold stability

Prerequisites · [STAT-EXTINDEX-001](STAT-EXTINDEX-001.md)

Evidence · source_checked, derivation_checked

## [Selective likelihood after a candidate or model is chosen](STAT-SELECTED-001.md)

Condition on the reporting event and retain information among its possible outcomes to estimate a selected signal parameter.

STAT-SELECTED-001 · post-selection inference, selective likelihood, data carving, truncated Gaussian pivot

Prerequisites · [STAT-DECISION-001](STAT-DECISION-001.md)

Evidence · source_checked, derivation_checked

## [Calibration after searching over response hypotheses](STAT-TRIALS-001.md)

Account for dependence and selection when a fixed-sky statistic is optimized over sky, time or morphology.

STAT-TRIALS-001 · look elsewhere effect, multiple trials, sky scan, false alarm probability

Prerequisites · [STAT-GAUSS-001](STAT-GAUSS-001.md), [NET-PROJ-001](NET-PROJ-001.md)

Failure cases · [FAIL-TRIALS-001](FAIL-TRIALS-001.md), [FAIL-EXTREME-001](FAIL-EXTREME-001.md)

Evidence · source_checked, derivation_checked, numerical_tested, real_data_tested

## [The distribution of a selected path and shared predecessor scores](TRACK-PATH-NULL-001.md)

Locate exactly where a fixed-path chi-square law ceases to describe the loudest terminal track.

TRACK-PATH-NULL-001 · Viterbi endpoint distribution, shared prefix, path covariance, winner selection

Prerequisites · [TRACK-HMM-001](TRACK-HMM-001.md), [STAT-TRIALS-001](STAT-TRIALS-001.md)

Failure cases · [FAIL-SHARED-PREFIX-001](FAIL-SHARED-PREFIX-001.md)

Evidence · source_checked, derivation_checked
