---
id: DSP-PSD-001
title: Folded discrete periodogram and Fourier noise covariance
domain: signal-processing
status: pilot
summary: Convert a real finite record into a one-sided density per hertz, integrate it consistently, and synthesize coloured Gaussian strain with that target density.
aliases: [periodogram, one-sided PSD, rFFT bin folding, spectral density, noise synthesis, Parseval, Welch averaging]
prerequisites: []
related_concepts: [DSP-WHITEN-001, DSP-WINDOW-001, STAT-GAUSS-001]
sources: [PAPER-LVC-2020]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: true}
---

# Folded discrete periodogram and Fourier noise covariance

For a real length-\(N\) strain record sampled at \(f_s\) Hz, let \(A_k=\sum_j x_j e^{-2\pi i jk/N}\) be the raw DFT. Its physical counterpart is \(X_k=A_k/f_s\) in strain seconds. Retain the rFFT grid \(f_k=k f_s/N\). Define \(g_k=2\) if the coefficient has a distinct conjugate partner, otherwise \(g_k=1\). DC always has weight one. Nyquist occurs only for **even** \(N\). For a real taper \(w\), put \(U=\sum_j w_j^2>0\). In the absence of detrending the folded density estimate is

\[
\widehat S_k=\frac{g_k |\mathrm{DFT}(w x)_k|^2}{f_s U},
\qquad \Delta f\sum_k\widehat S_k=\frac{\sum_j w_j^2 x_j^2}{U}.
\]

The identity follows by summing both sides of DFT Parseval and pairing conjugate bins. It includes a possible nonzero DC level. Demeaning changes the input and attenuates low-frequency power. PSD has units strain²/Hz, ASD is its square root, and the sum on the left has units strain². Discrete folded densities include **full** grid weights \(\Delta f\), including endpoints. An alternative convention doubles the smooth two-sided density all the way to the endpoints and integrates with half-endpoint weights for even length. Convert those endpoint ordinates before using this implementation. The squared spectral amplitude of a coherent tone requires calibration by the window's coherent gain, which differs from \(U\).

**Generative interpretation.** Define a zero-mean real *circulant* Gaussian process by independent complex interior coefficients with \(E|A_k|^2=N f_s S_k/g_k\) and independent real endpoint coefficients with the same second-moment rule. Then \(E|X_k|^2=T S_k/g_k\) with \(T=N/f_s\). On a rectangle the expected periodogram equals the prescribed folded \(S_k\). Its single-bin ratio to a positive \(S_k\) is \(\chi^2_2/2\) for interior bins and \(\chi^2_1\) for endpoints. To simulate a block, rFFT independent unit real normals, multiply each coefficient by \(\sqrt{f_s S_k/g_k}\), then irFFT specifying \(N\). The coefficient variance of the white input is \(N\) at every bin. The inverse transform therefore yields the target covariance and preserves real endpoints. A flat two-sided density has half-height folded endpoints relative to the interior. This generator enforces periodic covariance; an arbitrary time slice of a stationary coloured process generally has Toeplitz covariance. Independent blocks from this sampler do not make a continuous long realization across their boundaries.

**Averaging and inference.** For \(M\) independent rectangular blocks of the same process, the mean interior-bin periodogram has relative standard deviation \(1/\sqrt M\). Overlap, spectral leakage, short records and changing instrumental noise modify that statement. A taper convolves the underlying two-sided spectrum with its power window. Keeping the same normalization ensures the white-noise level is correct, while sharp features can be smeared. A broad spectral estimate smooths narrow lines and can leave an apparent excess after whitening. Estimate on genuinely representative intervals and distinguish variability of the estimator from changes in the detector.

**Implementation and evidence.** IMPL-DSP-001 provides `periodogram(samples, fs, window)` and `coloured_noise(psd, n, fs, rng, count=M)`. Each transform takes \(O(N\log N)\) operations and \(O(N)\) storage per segment. The finite formulas above are independent derivations. The LVC guide §3 p. 15 defines spectral density and §4.1 p. 19 gives the overlapping Welch construction. VAL-DSP-001 tests odd/even endpoint and interior means. A SciPy agreement test uses identical detrending and window settings. In VAL-DSP-H1 the integrated tapered PSD agreed with the weighted time-domain mean square on one H1 record to floating-point precision. That data check concerns normalization only. [LVC guide v3](https://arxiv.org/abs/1908.11170v3)

## Analysis workflows

- [Condition calibrated strain and preserve the search response](methodology/DETECTOR-CONDITIONING.md)
- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
