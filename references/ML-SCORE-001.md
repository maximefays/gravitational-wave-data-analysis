---
id: ML-SCORE-001
title: Local score compression and information hidden in a simulator
domain: machine-learning
status: analytically-checked
summary: Project a complete-data score into the detector observables and determine
  which first-order parameter changes it can distinguish.
aliases:
- SALLY
- SALLINO
- score compression
- missing information
- neural sufficient statistics
prerequisites:
- INFO-METRIC-001
related_concepts:
- INFO-METRIC-001
- PE-FISHER-001
sources:
- PAPER-BREHMER-GOLD
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Local score compression and information hidden in a simulator

For a differentiable family qθ(x,z) with common support and sufficient domination to exchange differentiation and integration, let u=∂θ log qθ(x,z) at θ₀. Then t(x)=E[u|x]=∂θ log qθ(x). A score component carries inverse units of its parameter. Total covariance yields I_complete−I_observed=E[Cov(u|x)], positive semidefinite when the score is centered and square integrable. This difference measures information in the latent coordinates invisible to the measured x. Regressing simulator scores against observed inputs under θ₀ targets t. A projection δᵀt is dimensionless and supplies the first-order log likelihood ratio along the specified δ. Changing direction can require the entire vector.

For normally distributed whitened data with mean θs and unit covariance the score at zero is sᵀx. The second-order term in log likelihood is −θ²||s||²/2 and independent of x. Local compression is globally sufficient for this one-amplitude family. Now mix equally the means +θs and −θs. The ratio to θ=0 becomes exp(−θ²||s||²/2) cosh(θsᵀx). The first derivative at zero vanishes for every x while the quadratic term varies with the squared matched-filter output. Local score compression in signed amplitude at the symmetry point can discard a genuinely detectable alternative. A power parameter θ² changes the local experiment and has a boundary at zero.

When sky, morphology and glitch rates vary, state which coordinates of θ index the simulator and which have been marginalized. Nuisance-adjusted scores require a projection in Fisher geometry. Finite displacement, multimodality and support changes need their own comparison against the full ratio. Small MSE on joint scores validates neither global sufficiency nor a rare-event threshold for a learned statistic.

**Evidence.** Manuscript §§4.1 and 4.3, Eqs. (5), (8), (13). The missing-information identity and symmetric-signal example are independent derivations. [Inspected manuscript](https://arxiv.org/abs/1805.12244v4)
