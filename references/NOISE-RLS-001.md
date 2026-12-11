---
id: NOISE-RLS-001
title: Recursive least squares in a drifting witness model
domain: noise-subtraction
status: analytically reviewed
summary: Derive the memory and information matrix of an online transfer fit, and diagnose
  the effect of repeatedly using the current regressor in place of its history.
aliases:
- RLS
- forgetting factor
- adaptive filtering
- nonstationary coupling
prerequisites:
- NOISE-CAUSAL-001
related_concepts:
- NOISE-MOD-001
sources:
- PAPER-KOLEY-ADAPTIVE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Recursive least squares in a drifting witness model

Stack the available real witness taps into x_t and use a coefficient vector h to predict a target y_t. At time n the exponentially weighted objective is Σ_{t≤n} λ^(n−t)(y_t−hᵀx_t)², 0<λ≤1. Add an initial positive definite prior information term decaying with the same factor if needed for inversion. All residuals in this objective use the *same trial coefficient* h. Normal equations accumulate R_n=λR_(n−1)+x_n x_nᵀ and b_n=λb_(n−1)+x_n y_n. Applying the rank-one inverse identity yields the update h_n=h_(n−1)+k_n[y_n−h_(n−1)ᵀx_n] with k_n=R_(n−1)⁻¹x_n/[λ+x_nᵀR_(n−1)⁻¹x_n]. Center and scale mixed-unit regressors consistently with the prior; a fixed identity ridge in raw units generally privileges one sensor scale.

For λ<1 the infinite-history weights have effective sample size (Σλ^j)²/Σλ^(2j)=(1+λ)/(1−λ) for independent equal-variance scalar contributions. A vector regression with overlapping taps does not thereby acquire this many independent observations per coefficient. In a scalar noiseless unit-regressor model with a step from zero to one and a long stationary initial history, the fitted coefficient after m new samples is 1−λ^m, which quantifies the lag paid for suppressing fit variance. A candidate-time update can fit out part of an astrophysical transient. Distinguish retrospective reconstruction, prediction using a frozen past, and updating in the presence of the candidate.

Koley et al. v1 p.13 Eqs. (27), (33) display e_n e_n† and X_n X_n† inside sums over t. Taken literally the second matrix always has rank at most one. For x₁=e₁ and x₂=e₂ the correct information at n=2 is diag(λ,1), and the printed sum from those samples gives diag(0,1+λ). Eqs. (28)–(32) and the discussion of forgetting agree with the historical update above. The original v1 PDF and TeX were checked; the discrepancy concerns the displayed objective and covariance rather than the reported Virgo performance. [Inspected manuscript, §VI](https://arxiv.org/pdf/2404.13170v1)

## Analysis workflows

- [Design and evaluate a seismic witness array for Newtonian noise](methodology/NOISE-NEWTONIAN.md)
