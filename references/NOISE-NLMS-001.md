---
id: NOISE-NLMS-001
title: Normalized online adaptation and candidate self-fitting
domain: noise-subtraction
status: analytically reviewed
summary: Determine exactly how much an instantaneous normalized update reduces the
  residual on the sample that drove it.
aliases:
- normalized LMS
- innovation
- instantaneous leverage
- adaptation leakage
prerequisites:
- NOISE-RLS-001
related_concepts:
- PROB-ADAPT-001
sources:
- PAPER-KOLEY-ADAPTIVE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Normalized online adaptation and candidate self-fitting

For real stacked witness regressors x_n, define the a-priori prediction error e⁻=y_n−h_(n−1)ᵀx_n. A normalized LMS step updates h_n=h_(n−1)+μ e⁻ x_n/(δ+||x_n||²), where μ is dimensionless and δ>0 carries squared regressor units after channel scaling. Its instantaneous squared-error gradient points in direction e⁻x_n. In the limit δ→0 and μ=1 the step is the minimum Euclidean coefficient displacement achieving zero residual on this one nonzero regressor. Indeed a displacement with inner product e⁻ against x_n has shortest length when parallel to x_n.

Scoring the *same* observation with the updated h gives e⁺=[1−μ||x_n||²/(δ+||x_n||²)]e⁻. At μ=1, δ=0, even an entirely uncorrelated target transient vanishes for this score. That fact uses neither a predictive witness nor a physical coupling. For the a-priori error the current target response was unavailable when predicting; its null law and signal response are different. Comparing e⁺ from one algorithm against e⁻ from another can manufacture an apparent cancellation advantage. State update timing explicitly when reporting time-domain MSE and when building event clusters from cleaned strain.

With δ=0 a common scale change in all witnesses is offset by inverse scaling of h and the normalized step. A separate gain change in one witness alters the Euclidean metric on the stacked vector. Real networks need channel scales, adaptation rate, excluded transient periods and independent signal-preservation evidence. Koley et al. v1 §V.A presents adaptive normalized LMS in the context of real measured Virgo tiltmeter filtering. The one-step fit identity and false event-suppression example are analytical checks; they do not imply that the authors scored their own in-sample error. [Inspected manuscript](https://arxiv.org/abs/2404.13170v1)

## Analysis workflows

- [Design and evaluate a seismic witness array for Newtonian noise](methodology/NOISE-NEWTONIAN.md)
