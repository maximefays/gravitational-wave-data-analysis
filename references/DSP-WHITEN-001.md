---
id: DSP-WHITEN-001
title: Unit-variance whitening on a real discrete Fourier grid
domain: signal-processing
status: pilot
summary: Derive the multiplier that maps a known one-sided folded PSD to identity time-domain covariance and distinguish it from unit-complex-variance spectral whitening.
aliases: [whitening, one-sided ASD, unit variance, inverse spectral factor, coloured noise]
prerequisites: [DSP-PSD-001]
related_concepts: [DSP-WINDOW-001, STAT-GAUSS-001, NET-PROJ-001]
sources: [PAPER-LVC-2020]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Unit-variance whitening on a real discrete Fourier grid

The LVC guide §4 Eq. (4), p. 17, divides Fourier amplitudes by a noise ASD, transforms back and describes a further time-domain scaling. To make that scaling explicit, adopt raw forward rFFT and inverse normalization \(1/N\). Use the folded density \(S_k\) and multiplicities \(g_k\) of DSP-PSD-001. For an untapered periodic Gaussian noise segment with a known positive spectral covariance,
\[
Y_k=A_k\sqrt{\frac{g_k}{f_s S_k}},\qquad y=\mathrm{irFFT}(Y,N).
\]
Indeed, \(E|A_k|^2=N f_s S_k/g_k\), so \(E|Y_k|^2=N\) for all bins. Conjugate completion and inverse DFT yield \(E[y_jy_l]=\delta_{jl}\). Gaussianity upgrades uncorrelated samples to independent ones; the whitening operation itself is a second-order transformation. The result is dimensionless. For iid input variance \(\sigma^2\), \(S_k=g_k\sigma^2/f_s\) and the operation reduces to \(x/\sigma\) at all lengths. For an **individual interior Fourier bin** the coefficient \(z_k=Y_k/\sqrt N\) instead has \(E|z_k|^2=1\). To get unit-variance real and imaginary parts use \(\sqrt2 z_k\). Real endpoints have only one component. Feeding \(Y_k\) directly to a network statistic that expects unit complex covariance multiplies the expected energy by \(N\).

If only a fixed subset \(B\) of folded bins is retained, setting the other whitened coefficients to zero gives per-sample variance \(\sum_{k\in B}g_k/N\) and time-lag correlations fixed by the retained frequencies. Rescaling the marginal variance cannot undo these correlations. More generally a real-output frequency response \(H_k\) multiplies the variance contribution by \(|H_k|^2\). Circular filtering imposes periodic boundaries. For a finite strain segment with transients near its edges, use guard intervals, taper/overlap processing, and keep track of which central samples support the claimed statistic.

An estimated PSD makes the multiplier random. Even an independent finite training set produces extra denominator uncertainty. For example, with \(M\) independent interior complex Gaussian training powers, the ratio of an independent test power to the estimated mean power has an \(F_{2,2M}\) distribution. If the sole training power is the test periodogram itself, that ratio is identically one wherever the bin has nonzero amplitude. Neither an independence model nor the known-spectrum exponential law is then appropriate.

**Implementation and evidence.** `whiten(samples, psd, fs)` in IMPL-DSP-001 handles real series on the last axis and rejects singular PSD bins. It assumes PSD and data grids match, with explicit odd/even length from the data. The tests verify a finite time-domain covariance against its exact circulant form. VAL-DSP-001 measures post-whitening mean square and adjacent-sample covariance. The project has not inferred that the known-PSD model holds for a particular observing run. [LVC guide v3](https://arxiv.org/abs/1908.11170v3)

## Analysis workflows

- [Condition calibrated strain and preserve the search response](methodology/DETECTOR-CONDITIONING.md)
