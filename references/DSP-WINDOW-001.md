---
id: DSP-WINDOW-001
title: Taper-induced covariance between Fourier bins
domain: signal-processing
status: pilot
summary: Calculate the covariance and pseudo-covariance induced by a real taper and diagnose overcounted time-frequency degrees of freedom.
aliases: [spectral leakage, Hann window, frequency-bin correlation, pseudo-covariance, effective degrees of freedom]
prerequisites: [DSP-PSD-001]
related_concepts: [DSP-WHITEN-001, STAT-GAUSS-001, STAT-TRIALS-001]
sources: [PAPER-LVC-2020]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Taper-induced covariance between Fourier bins

A taper reduces leakage from boundaries, at the price of broadening the spectral response and coupling neighboring Fourier amplitudes. Both effects matter when assigning a probability to power summed over bins. For zero-mean white real samples with variance \(\sigma^2\), define \(a_k=\sum_j w_jx_j e^{-2\pi i jk/N}\). Set \(D_q=\sum_j w_j^2 e^{-2\pi i jq/N}\). Expanding the double sum and using \(E[x_j x_l]=\sigma^2\delta_{jl}\) gives
\[
E[a_ka_l^*]=\sigma^2 D_{k-l},\qquad E[a_k a_l]=\sigma^2 D_{k+l}.
\]
All indices wrap modulo \(N\). A rectangle gives a diagonal covariance and leaves only conjugate partners in the pseudo-covariance. A nonconstant taper generally produces off-diagonal terms even if the input is iid Gaussian. Scaling by \((\sigma^2D_0)^{-1/2}\) fixes marginal power but leaves correlations. Multiplication by sampling interval for a physical transform scales both covariances by \((\Delta t)^2\).

For the periodic Hann window \(w_j=(1-\cos(2\pi j/N))/2\), expand \(w^2=3/8-\cos(2\pi j/N)/2+\cos(4\pi j/N)/8\). For ordinary segment lengths \(N>4\) the normalized adjacent coefficient covariance is \(-2/3\), and the separation-two covariance is \(1/6\). Take an interior pair far enough from DC and Nyquist that its pseudo-covariance entries vanish. Complex Gaussian moment factorization gives \(\mathrm{Cov}(|z_k|^2,|z_l|^2)=|E[z_k z_l^*]|^2+|E[z_k z_l]|^2\) for normalized \(z\). Thus the sum of two adjacent unit-mean powers has variance \(2+8/9\); an independent-bin model would give 2. Its exact distribution is the sum of independent exponentials weighted by the two covariance eigenvalues \(1\pm2/3\). Counting each bin as an independent trial can also distort a search-max calibration. For colored input, propagate its full covariance through the windowed Fourier operator. Overlapping segments require the cross-window products at their relative offsets.

**Evidence and use.** The guide §§4–4.1, pp. 17–20, Figs. 4–5 show leakage and phase structure in a finite strain record. Their qualitative diagnostic motivates this independent finite-vector calculation. A phase scatter diagram or Gaussian marginals cannot establish joint independence. VAL-DSP-001 estimates the adjacent-bin real cross product in independent realizations for both odd and even lengths. Test the actual taper and frame hop, or calibrate the complete statistic against representative null data. [LVC guide v3](https://arxiv.org/abs/1908.11170v3)

## Analysis workflows

- [Condition calibrated strain and preserve the search response](methodology/DETECTOR-CONDITIONING.md)
