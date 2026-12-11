---
id: NOISE-KERNELRIDGE-001
title: When a kernel ridge penalty is a witness noise variance
domain: noise-subtraction
status: analytically reviewed
summary: Match averaging convention and kernel scale before giving a regularization
  parameter a physical interpretation.
aliases:
- kernel ridge regression
- heteroscedastic sensors
- nugget
- regularization units
prerequisites:
- NOISE-KRIGFUNCTION-001
related_concepts:
- INV-REG-001
sources:
- PAPER-KANAGAWA-KERNEL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# When a kernel ridge penalty is a witness noise variance

Consider observations y_i=f(r_i)+ε_i of a scalar centered field, with fixed sites and a positive definite Gram matrix K. Minimize n⁻¹Σ|f(r_i)−y_i|²+λ||f||²_H. Write f=Σα_i k(r_i,·)+f_⊥ with f_⊥ orthogonal to the span at sampled locations. The latter contributes to the penalty but leaves all observations unchanged, so an optimum with λ>0 has f_⊥=0. Differentiating with respect to the finite coefficient vector gives (K+nλI)α=y. The GP posterior mean using prior covariance K and independent common observation variance σ² uses exactly this coefficient when nλ=σ². Using an unaveraged sum of squares changes that relation. The covariance kernel must have the signal covariance units for the correspondence to identify a physical sensor variance.

Rescaling k to b k rescales the numerical ridge needed for the identical predictor. Choosing λ by tuning on residuals can be effective while leaving sensor self-noise unidentified. Different instruments with known noise R need a weighted data loss (y−Hf)ᵀR⁻¹(y−Hf) plus ||f||²_H, which produces K+R. Replicate independent sensors at the same site to see the distinction: their mean has noise variance σ²/m, while treating an arbitrary regularization constant as the sensor variance can miss the replication gain. Shared environmental or electronic noise additionally produces off-diagonal R terms.

The equivalence concerns the conditional mean of a GP relative to a specific prior. Squared shrinkage across noise repetitions at fixed field is different from GP posterior uncertainty. Optimizing prediction loss over virtual witness targets establishes neither signal preservation in strain nor a false-alarm rate. Kanagawa et al. v3 §6, Theorems 6.1 and 6.4, give GP regression and KRR. The dimensional and replicate checks above are independent. [Inspected manuscript](https://arxiv.org/abs/2506.17366v3)
