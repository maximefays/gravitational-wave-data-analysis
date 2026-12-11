---
id: PROB-WISHART-PRECISION-001
title: Wishart training degrees of freedom and mean precision correction
domain: probability
status: analytically-checked
summary: Decide whether an estimated precision exists, whether its mean exists, and
  which multiplicative bias depends on real or complex data.
aliases:
- Wishart scatter
- Hartlap factor
- inverse covariance bias
- sample centering
prerequisites:
- PROB-ADAPT-001
related_concepts:
- PROB-ADAPT-001
- STAT-GAUSS-001
- RMT-SPIKE-001
sources:
- PAPER-HARTLAP-PRECISION
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Wishart training degrees of freedom and mean precision correction

Let Z contain n independent p-component real Gaussian secondary records of common positive definite covariance Σ. With a known mean that has been subtracted, W=ZZᵀ has a real Wishart law with ν=n column degrees of freedom. If estimating and removing a common mean, write W=Z(I−11ᵀ/n)Zᵀ; right-orthogonal invariance leaves ν=n−1 independent contrast columns. S=W/ν is unbiased for Σ in either design. A matrix with ν<p is singular, and if ν≥p it is invertible almost surely under this model. Invertibility is weaker than integrability of its inverse.

Whiten, choose a unit direction and rotate it to e₁. The Schur complement of the remaining p−1 rows of the whitened scatter is the squared norm of the first row after it is projected orthogonally to the other rows in the ν-dimensional *sample* space. Given the other rows, its squared norm is chi-squared with m=ν−p+1 real degrees of freedom. The (1,1) entry of the inverse whitened scatter is its reciprocal. Integrating the chi-squared density against 1/u gives 1/(m−2) for m>2. Orthogonal invariance then yields E[S⁻¹]=νΣ⁻¹/(ν−p−1). The Hartlap multiplier (ν−p−1)/ν removes this mean bias whenever ν>p+1. For ν=p a computable inverse exists almost surely and its mean still diverges. Extending the multiplier to zero or negative values cannot produce a finite unbiased inverse in these cases.

**Proper-complex transfer.** With independent centered CN(0,Σ) records instead, use Hermitian transposes. Unitary rather than orthogonal rotation gives the residual sum of m squared complex normals, Gamma(m,1). Its reciprocal has mean 1/(m−1) when m>1. Hence E[S⁻¹]=νΣ⁻¹/(ν−p) when ν>p. For p=1 the real variance cost is two degrees, the complex cost one. These are counts of independent records of the stated type. Feeding both quadratures into the real formula at unchanged dimension or counting overlapped positive-frequency bins as independent changes the experiment. Off-diagonal sample phases must be retained for correlated detectors.

An unbiased precision gives the correct *mean* quadratic form for any deterministic direction. Most scientific questions depend on an entire law or decision region: a likelihood, a parameter confidence contour, a random projection or a maximized sky score. Substituting an unbiased inverse inside an exponential does not commute with averaging. Shrinkage, training contamination and inclusive fitting destroy the projected independent-row derivation. Report the scatter normalization and mean treatment alongside any finite-training correction.

**Evidence.** Hartlap et al. §§2–4, Eqs. (16)–(17), treat real Gaussian samples. Both Schur-complement derivations above were reconstructed analytically. The proper-complex correction is a local extension, not a result attributed to the paper. [Inspected manuscript](https://arxiv.org/abs/astro-ph/0608064v2)
