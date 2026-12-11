---
id: ML-CFAR-001
title: Nuisance-conditional calibration of neural detection statistics
domain: machine-learning
status: analytically-checked
summary: Distinguish equality of conditional score distributions from pooled FAR calibration and finite rare-tail evidence.
aliases:
- CFARnet
- CFAR
- maximum mean discrepancy
- rare-event calibration
- neural detection statistic
- weak signal detection
- conditional false-alarm rate
prerequisites:
- ML-TRANSFER-001
related_concepts:
- ML-MIXTURES-001
sources:
- PAPER-DISKIN-2024
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Nuisance-conditional calibration of neural detection statistics

For a dimensionless learned score \(T(d)\), let \(\eta\) denote a background nuisance such as scale, correlation or detector epoch. At a prespecified threshold \(t\), a level-\(\alpha\) test requires \(\sup_\eta P_0(T>t\mid\eta)\le\alpha\). For example, nuisance-specific crossing probabilities of \(\alpha/2\) and \(\alpha\) satisfy this bound. A constant false-alarm probability at that threshold additionally requires equality of the crossing probabilities across nuisance values. Invariance of the entire conditional null CDF requires this equality for every common threshold, with the common crossing probability allowed to vary with \(t\). A pooled empirical CDF estimates a weighted mixture of these laws. A detector can have zero crossings in one state and \(2\alpha\) in another and pass a pooled \(\alpha\) test exactly when the states receive equal exposure. Changing the exposure weights alone then changes pooled false alarms.

**A distributional penalty.** CFARnet uses a class loss plus a penalty comparing score distributions for groups of replicated noise draws at each nuisance setting. For independent \(U,U'\sim P\), \(V,V'\sim Q\), the squared maximum mean discrepancy is \(E k(U,U')+E k(V,V')-2E k(U,V)\). A bounded characteristic kernel makes population equality equivalent to zero discrepancy. Finite, noisy penalties do not certify a uniform bound at an extreme quantile. The trivial constant score equalizes every null law while removing power. Thus loss design trades nuisance stability against discrimination. Diskin et al.'s asymptotic relationship between the CFAR-constrained Bayes test and GLRT assumes a regular iid local-alternative model, including nonsingular information, orthogonal parameter blocks and regular priors. A sky or waveform coordinate unidentified at zero amplitude violates typical regularity assumptions. [Diskin et al., Secs. 3–4, Eqs. (16)–(18), (25), Appendix .1 (A1–A7) and Appendix .5](https://arxiv.org/abs/2208.02474v3)

**Rare-event calibration of a frozen ranker.** Construct a background with the deployed whitening, overlap, window/sky search, vetoes and event clustering. \(N_\eta(>t)/T_\eta\) is an event rate, with exposure \(T_\eta\) in seconds or years. If independent event arrivals form a homogeneous Poisson process within a stratum, zero events has probability \(\exp(-\lambda_\eta T_\eta)\), giving the one-sided \(1-\delta\) upper limit \(-\log\delta/T_\eta\). Correlated slides, clustered disturbances and threshold selection invalidate that uncertainty model without additional assumptions. Keep threshold tuning separate, group shared strain, compare matched-rate injections, and distinguish observing-time fractions from training-class weights. At fixed FAR evaluate efficiency across weak signals and glitches with a stated target population. A reliability curve for class probabilities, label-wise accuracy or per-pixel F1 does not perform this time calibration. [Diskin et al., Sec. 5](https://arxiv.org/abs/2208.02474v3) · [Measured GW ranking protocol](https://doi.org/10.1103/PhysRevD.104.023014)

## Analysis workflows

- [Evaluating a learned gravitational-wave event search at a calibrated false-alarm rate](methodology/ML-SEARCH.md)
