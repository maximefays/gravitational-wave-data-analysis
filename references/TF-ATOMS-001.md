---
id: TF-ATOMS-001
title: Choosing time-frequency atoms for transient strain
domain: signal-processing
status: source-grounded
summary: Choose the window or wavelet scale from the burst duration and bandwidth, and propagate the atom overlap into the noise covariance.
aliases: [short-time Fourier transform, STFT, continuous wavelet transform, Q-transform, multiresolution analysis, Heisenberg uncertainty, dyadic wavelets, spectral leakage]
prerequisites: [DSP-WINDOW-001, DSP-WHITEN-001]
related_concepts: [BURST-POWER-001, BURST-TRACK-001, TF-RIDGE-001]
sources: [PAPER-CHATTERJI-2004]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Choosing time-frequency atoms for transient strain

For a complex analytic signal use \(V_g x(t,f)=\int x(u)g^*(u-t)e^{-2\pi i f(u-t)}du\), with \(t\) in seconds and \(f\) in Hz. A unit-\(L^2\) window has units s\(^{-1/2}\), so strain input gives a coefficient in strain \(\sqrt{\mathrm s}\). A fixed window probes every frequency at the same time and frequency resolutions. A tone at \(f_0\) produces magnitude \(|\widehat g(f_0-f)|\) times its amplitude. Window sidelobes can therefore produce peaks away from the tone. Zero-padding samples that response more finely. For finite second moments, the standard deviations of the normalized densities \(|g|^2,|\widehat g|^2\) satisfy \(\sigma_t\sigma_f\ge1/(4\pi)\), with equality for an unchirped Gaussian envelope. This uses a two-sided complex atom and cycles per second. Center a narrowband real burst on its positive-frequency lobe before comparing bandwidth conventions. [Chatterji et al., §§2–4](https://arxiv.org/abs/gr-qc/0412119v1)

**Match the morphology.** A constant-\(Q\) bank with the paper's RMS convention \(Q=f_c/\sigma_f\) has \(\sigma_f=f_c/Q\). At the Gaussian limit \(\sigma_t=Q/(4\pi f_c)\). Narrow fractional bandwidths require long windows at low frequencies. A scale family \(a^{-1/2}\psi((u-b)/a)\) preserves the wavelet norm and scales the center frequency and bandwidth as \(1/a\). With a zero-mean admissible mother wavelet, \(\int|\hat\psi(f)|^2/|f|\,df<\infty\), continuous reconstruction is possible with the corresponding measure and normalization. A sampled Q bank can tune center frequency and \(Q\) independently. Reconstruction from its selected loudest tiles needs a synthesis prescription. In an orthonormal dyadic transform the low-pass approximation is recursively split into coarse approximation and detail, with downsampling by two. A wavelet packet can split the details too. Filter choice and decimation set shift sensitivity, overlap, and boundary behavior.

**Fixed pixels and selected clusters.** After sampling, absorb quadrature weights into columns \(g_j\) and compute \(z_j=g_j^H x\). With known noise covariance \(R\), \(E[(z_j-Ez_j)(z_k-Ez_k)^*]=g_j^H Rg_k\). Even in white noise a redundant bank has correlated neighbors. Under a zero-mean jointly proper complex Gaussian null with this coefficient covariance \(K\), Gaussian fourth moments give \(\mathrm{Cov}(|z_j|^2,|z_k|^2)=|K_{jk}|^2\). For improper complex coefficients add \(|E[(z_j-Ez_j)(z_k-Ez_k)]|^2\) under the zero-signal null. A single proper zero-mean coefficient has exponential power relative to its own mean. Two duplicate atoms give identical powers. Real Haar coefficients instead have one real squared-normal contribution each. Orthogonalize on the supported covariance range for a prescribed tile, or carry the actual bank, whitening estimate and cluster selection through background calibration. Choosing \(Q\), time or duration after looking at the data changes the reported statistic. [Chatterji et al., §§6–7](https://arxiv.org/abs/gr-qc/0412119v1)

The algebra above checks normalization, overlap and the duplicate-atom limit. The source compares Haar and Q burst efficiencies with shaped simulated noise. Relative reach in detector data depends on morphology, PSD estimation, nonstationarity and the common false-alarm operating point.

## Analysis workflows

- [Select observing time, characterize glitches and validate data-quality cuts](methodology/DETECTOR-SEGMENTS.md)
