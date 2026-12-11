---
id: ML-PRED-VARIANCE-001
title: Predictive variance under measurement noise and uncertain network weights
domain: machine-learning
status: source-reviewed
summary: Decompose a posterior predictive distribution and identify what disagreement
  can establish about uncertainty.
aliases:
- epistemic uncertainty
- aleatoric uncertainty
- posterior predictive variance
- dropout uncertainty
prerequisites:
- ML-HETEROSKEDASTIC-001
related_concepts:
- ML-BALD-001
- BAYES-EVID-001
sources:
- PAPER-KENDALL-UNCERTAINTY
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Predictive variance under measurement noise and uncertain network weights

For model parameters \(W\) with posterior \(p(W\mid D)\), let \(m_W(x)=E[Y\mid x,W,D]\) and \(S_W(x)=\mathrm{Cov}(Y\mid x,W,D)\). Total covariance gives the predictive uncertainty at fixed \(x,D\):
\[
\mathrm{Cov}(Y\mid x,D)=E_W S_W(x)+\mathrm{Cov}_W(m_W(x)).
\]
The first term includes variability in the observation or latent target conditional on the specified model; the second measures variation of the model prediction across the chosen posterior. The source approximates weight uncertainty with dropout samples and predicts input-dependent variances, then combines the two in regression. Units are squared target amplitude for scalar strain quantities and pairwise target-unit products for vector outputs. [Kendall and Gal, §§3.1–3.3](https://arxiv.org/abs/1703.04977v2)

Neither term alone bounds bias. A posterior concentrated on one systematically wrong waveform map gives zero disagreement despite a large error. Conversely two models predicting \(+a\) and \(-a\) with equal weights and zero within-model variance have predictive variance \(a^2\); the posterior predictive distribution is bimodal and its mean zero is not a typical waveform. Reporting a single Gaussian interval with the total variance can obscure the sign ambiguity. Shared uncertainty in one amplitude or calibration factor can induce highly correlated errors across time even if each conditional \(S_W\) is diagonal.

The decomposition depends on what is assigned to \(W\), what information is included in \(x\), and which label process produced \(Y\). It is exact for that model distribution, but replacing the posterior by arbitrary ensembles, sparse dropout draws or an incorrect training population changes both components. Check predictive coverage by physically relevant strata and predeclare whether the target is future measurement, intrinsic waveform or a parameter. Low ensemble disagreement at a candidate is not a posterior probability of astrophysical origin. For detection at fixed significance a ranking based on disagreement is a new statistic requiring independent calibration across observing conditions.

[Inspected source edition](https://arxiv.org/abs/1703.04977v2)
