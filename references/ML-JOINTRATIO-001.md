---
id: ML-JOINTRATIO-001
title: Observable likelihood ratios from latent simulation traces
domain: machine-learning
status: analytically-checked
summary: Identify the reference distribution under which regressing a latent likelihood
  ratio yields the marginal detector likelihood ratio.
aliases:
- joint likelihood ratio
- neural ratio estimation
- ROLR
- simulator traces
prerequisites:
- STAT-INFO-001
related_concepts:
- STAT-INFO-001
- ML-MIXTURES-001
sources:
- PAPER-BREHMER-GOLD
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Observable likelihood ratios from latent simulation traces

Let q₀(x,z), q₁(x,z) be two dominated simulator laws on measured detector summaries x and latent trace z. Define r=q₀/q₁ with q₀ absolutely continuous relative to q₁. Under q₁, conditional averaging gives

    E₁[r|x] = ∫ q₁(z|x) q₀(x,z)/q₁(x,z) dz = q₀(x)/q₁(x).

When r has finite second moment, the least-squares regressor restricted to x is this conditional expectation. Subtracting it leaves a residual orthogonal to every square-integrable function of x. The irreducible variance quantifies variation of the trace-level evidence among simulations consistent with x. Sampling under the numerator instead of the denominator weights traces differently. Regressing log r then exponentiating targets a conditional geometric mean that can reverse order relative to the desired arithmetic mean.

**Trace diagnostic.** If the latent label alone changes prevalence while x is independent of it with the same law in both models, r varies over traces but E₁[r|x]=1. Training with z available as a deployment feature would overstate what the detector measures. Conversely if r is a function of x, its conditional variance vanishes. The ratio is dimensionless in any common coordinates. A deterministic reparameterization of z shared by both models cancels its Jacobian in r.

GW simulations can record sky, polarization and noise seeds. Changing a morphology prior can change a trace weight without specifying an evaluable joint density for arbitrary real glitches. Reporting ratio-estimation MSE needs a specified reference sampling measure and an assessment of rare high-weight tails. A ratio for two simulated populations supplies a population-specific ranking. Estimating the probability or rate of loud background triggers after maximizing over search settings is a separate calibration problem.

**Evidence.** Manuscript §§3–4.2, Eqs. (3), (6)–(8). The latent-only alternative is an analytical check. [Inspected manuscript](https://arxiv.org/abs/1805.12244v4)
