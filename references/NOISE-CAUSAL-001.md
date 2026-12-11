---
id: NOISE-CAUSAL-001
title: The irreducible latency penalty in causal Wiener subtraction
domain: noise-subtraction
status: analytically reviewed
summary: Compute the residual increment caused by withholding future witness samples,
  even for an indefinitely long filter.
aliases:
- causal Wiener filter
- spectral factorization
- innovations
- lookahead
prerequisites:
- NOISE-WIENER-001
related_concepts:
- NOISE-WITNESS-001
sources:
- PAPER-COREY-CAUSAL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# The irreducible latency penalty in causal Wiener subtraction

Let x_t be a stationary vector of environmental witnesses, d_t a scalar disturbance we want to subtract, both centered with known second moments. Work in discrete time with two-sided spectral densities normalized by covariance = integral of spectrum over angular frequency divided by 2π. Assume S_xx=GGᴴ with a causal, causal-invertible outer spectral factor G and full spectral rank. Whiten x into unit innovations u=G⁻¹x. Causal invertibility is essential: it preserves the information available to a linear filter up to any time. A zero-phase matrix square root whitened using future observations need not preserve this filtration.

Let r[k]=E[d_t u_(t−k)ᴴ]. Innovations at different samples are orthonormal. The noncausal mean-square projection onto all witness lags has coefficients r[k]; equivalently, their spectrum is S_dx G⁻ᴴ. A causal output with a delay of ℓ nonnegative samples estimates d_t after receiving through x_(t+ℓ). Its coefficients keep all k≥−ℓ. Pythagoras and Parseval then give

    E_causal(ℓ) = E_noncausal + Σ_{k<−ℓ} ||r[k]||².

Thus increasing latency by one sample gains exactly ||r[−ℓ−1]||² in mean-square performance. The variance uses the target units squared; a reported PSD at just one frequency cannot supply this integrated delay penalty. The causal filter in the original coordinates is obtained by mapping the retained innovations coefficients through the causal whitening operator. Simply chopping the unrestricted unwhitened filter at a causal boundary generally gives a different result because original lags are correlated.

If x_t=d_(t−1) and d_t is white noise of unit variance, the target can be reconstructed perfectly with one sample of latency but has variance one conditional on all available past witnesses at zero latency. At all frequencies ordinary magnitude-squared coherence equals one. This exact limit separates observable disturbance power from the time at which it becomes observable. Corey et al. v1 §2 Eqs. (7)–(11) derive the continuous-time microphone version. The discrete, strain-target and one-sample checks here are independent. [Inspected manuscript](https://arxiv.org/abs/1808.00082v1)
