---
id: STAT-MATCH-001
title: Signed matched filter for a prescribed real waveform
domain: statistical-detection
status: pilot-verified
summary: Derive the signed fixed-template SNR, its simple-hypothesis likelihood ratio and its physical discrete normalization.
aliases: [matched filter, optimal SNR, Gaussian shift test, known waveform, noise-weighted inner product]
prerequisites: [STAT-GAUSS-001, DSP-PSD-001]
related_concepts: [CW-FSTAT-001, PE-FISHER-001, STAT-TRIALS-001]
sources: [PAPER-JK-2012]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# A signed amplitude measurement

Let a real detector record \(d\) have a known Gaussian noise covariance under both hypotheses, with mean zero or the **specified** waveform \(h\). Whiten with a square root of the inverse covariance and retain the same analysis band in both hypotheses. Write \(y\) and \(u\) for the resulting real data and template vectors. Expanding the quadratic Gaussian exponents gives \(\ell=\log\Lambda=u^Ty-\|u\|^2/2\). The sufficient scalar is \(z=u^Ty/\|u\|\) when \(\|u\|>0\). Under \(H_0\), \(z\sim N(0,1)\); under the matching \(H_1\) its mean is \(\rho=\|u\|\) and its variance remains one. Thus \(\ell=\rho z-\rho^2/2\). At fixed threshold \(c\), the false-alarm probability is \(1-\Phi(c)\) and the detection probability is \(1-\Phi(c-\rho)\). A noise-only mean below zero for the log likelihood ratio is expected. The signed \(z\) can be negative even though the optimal SNR \(\rho\) is nonnegative.

For real strain sampled at \(f_s\), use \(X_k=\mathrm{rFFT}(x)_k/f_s\), \(T=N/f_s\) and \(\Delta f=1/T\). On strictly interior positive bins define \(u(x)\) by concatenating \(\mathrm{Re}\,X_k\) and \(\mathrm{Im}\,X_k\), both multiplied by \(\sqrt{4\Delta f/S_k}\). Then \(u(a)^T u(b)=4\Delta f\,\mathrm{Re}\sum A_k^*B_k/S_k\). With one-sided \(S_k\) in strain²/Hz, each coordinate is dimensionless. Unit covariance follows from \(E|X_k|^2=TS_k/2\) and zero pseudo-covariance under the independent proper-complex bin model. DC and even Nyquist contain one real quadrature and are explicitly excluded here. For odd \(N\) the last rFFT bin is an interior bin. Finite stationary data generally have Toeplitz covariance, so diagonal Fourier weighting is exact for a circulant model and approximate otherwise. Estimated PSDs, notches, taper correlations and whitening transients change the experiment.

For a prescribed linear weight \(v\), a unit-noise-vector measurement has standardized mean \(v^Tu/\|v\|\le\|u\|\) by Cauchy–Schwarz. This optimality among linear measurements with defined second moments survives non-Gaussian noise. The Neyman–Pearson simple-hypothesis test further needs the likelihood model. With a true mean \(s\) and trial shape \(u\), the signed mean becomes \(u^Ts/\|u\|\), exhibiting waveform mismatch directly. Free signed amplitude produces \(2\ell_{\max}=z^2\); a nonnegative amplitude produces \(\max(0,z)^2\) with half the null probability at zero. A time, phase or template scan changes the null law again.

IMPL-MATCH-001 computes z for one fixed alignment, with optional batches of records. VAL-MATCH-001 tests both marginal Gaussian laws against independent white time records. Multiplying inputs by two or using raw FFTs without the \(1/f_s\) conversion changes a reported SNR. Single-epoch SNR has no observing-time dimension and yields no false-alarm rate without a specified trigger process. Real-strain and searched-template calibration are open.

**Correlated detectors.** For detector columns and one-sided \(S_{IJ}\propto E[n_I n_J^*]\), the interior-bin metric is \(4\Delta f\,\mathrm{Re}(x^H S^{-1}y)\). Writing the conjugate on \(y\) requires \(4\Delta f\,\mathrm{Re}(x^T(S^{-1})^*y^*)\). In the 2012 journal §5, p. 33, Eq. (132) uses second-index conjugation while Eq. (131) places the conjugate on \(y\) with an unconjugated inverse. For a real symmetric spectrum both contractions agree. For a complex spectrum even the sign of a data–template cross term can change. VAL-COV-001 checks this with an independent-channel model. [Jaranowski & Królak, 2012 journal PDF](https://link.springer.com/content/pdf/10.12942/lrr-2012-4.pdf#page=33)

Source conventions and continuous single-detector result appear in §3.2, Eqs. (39)–(48), pp. 12–13. The sampled-band representation and boundary-amplitude examples are independent derivations. [Jaranowski & Królak v2](https://arxiv.org/abs/0711.1115v2)
