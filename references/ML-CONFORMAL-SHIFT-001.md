---
id: ML-CONFORMAL-SHIFT-001
title: Prediction sets under covariate and group shifts
domain: machine-learning
status: analytically-checked
summary: Determine when reweighting can transport a prediction set and when the only
  guaranteed set includes every label.
aliases:
- importance-weighted conformal
- Mondrian calibration
- stratified coverage
- support overlap
prerequisites:
- ML-CONFORMAL-001
related_concepts:
- ML-CONFORMAL-001
- ML-TRANSFER-001
sources:
- PAPER-ANGELOPOULOS-BATES
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Prediction sets under covariate and group shifts

Suppose calibration pairs are independent under P and the future observation follows Q. Covariate shift fixes Q(Y|X)=P(Y|X), with Q_X absolutely continuous relative to P_X. Let w=dQ_X/dP_X be known up to scale. For a test covariate x, assign mass w(X_i)/W to each calibration score and w(x)/W to +∞, with W=w(x)+Σw(X_i). Take the left (1−α) quantile of this distribution. Averaged over the target case and calibration set, the resulting set has coverage at least 1−α. Conditional on the unordered n+1 cases, the probability of being the target is proportional to the case weight: multiplying the joint density of n source draws by one target density gives exactly this factor. Ignoring the future case's weight defeats the rank argument.

Constant weights recover ordinary split conformal. If the future case has more than α of the total mass, the finite scores cannot reach 1−α and every candidate is accepted. Extrapolation to a detector configuration with zero training support has no density ratio at all. Plug-in estimates of w need additional uncertainty or assumptions to inherit an exact guarantee.

For a prespecified observable group g (for example active detector set), calibrate an order statistic inside g. Conditional exchangeability inside that group gives coverage for a future member; a tiny group has coarse attainable ranks. This controls average error over its members. Splitting the same group after inspecting errors or asking for coverage at each continuous covariate needs another argument. In a waveform inference problem an astrophysical population change can alter the posterior of distance conditional on the same recorded amplitudes. Reweighting the measured amplitudes alone then fails the common-conditional assumption. Distinguish such a prior change from a change only in the sampling frequency of well-defined covariate groups.

**Evidence.** Manuscript §4.1 Proposition 1 and §4.5 Theorem 3. The infinite-threshold case follows from mass conservation. [Inspected manuscript](https://arxiv.org/abs/2107.07511v6)
