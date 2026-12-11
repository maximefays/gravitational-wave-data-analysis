---
id: BURST-TRACK-001
title: Combining directed cross power along a long-transient track
domain: burst-searches
status: verified
summary: Choose the Fourier duration, weight cross power for a specified morphology and calibrate the maximum over track and intersite delay.
aliases: [radiometry, seedless clustering, STAMP, stochtrack, long transients, delay mismatch]
prerequisites: [DSP-PSD-001, SGWB-ORF-001]
related_concepts: [STAT-TRIALS-001, BURST-POWER-001]
sources: [PAPER-THRANE-2011, PAPER-THRANE-COUGHLIN-2014]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Combining directed cross power along a long-transient track

For two synchronized strain streams use time-scaled Fourier coefficients \(X_{I,k},X_{J,k}\) from equal segments of duration \(T\). In the source convention, the one-sided positive-frequency cross PSD is \(c_k=2X_{I,k}^*X_{J,k}/T\) in strain²/Hz for a rectangular window. A taper needs its power normalization. The project spectral matrix conjugates the second detector, so this product is its conjugate. For a fixed true delay defined through \(E[c_k]=a_k H_k e^{-2\pi i f_k\tau}\), multiply by \(e^{2\pi i f_k\tau}\). Here \(a_k\) is the known real signed pair response for the chosen polarization covariance and \(H_k\) is source power. Away from response zeros, \(Y_k=\Re(c_ke^{2\pi i f_k\tau})/a_k\) has mean \(H_k\). Near a response zero the variance of this power estimate grows. A wrong delay \(\tau+\delta\tau\) attenuates the mean by \(\cos(2\pi f_k\delta\tau)\). [Thrane et al., Eqs. (3.5)–(3.11)](https://arxiv.org/abs/1012.2150v3)

**Two different time scales.** Fourier-transform each segment coherently. Then add phase-corrected **products** along the selected track. A common absolute signal phase cancels in each product, so the sum does not require the carrier phase to connect successive segments. Lengthening a segment can spread a chirping signal over several bins. For a rectangular segment and linear frequency drift \(\dot f\), the fraction of total Fourier power in the bin at the midpoint frequency is
\[
\left|T^{-1}\int_{-T/2}^{T/2} e^{i\pi\dot f u^2}\,du\right|^2.
\]
The sweep in bin widths is \(|\dot f|T^2\). At 2 Hz/s the fractions for 0.5, 1 and 2 s are 0.9864, 0.8003 and 0.0891. This is a discretely sampled complex chirp with exact center-bin alignment. Windowing, off-bin tones, changing delays and a multi-bin extraction alter the retention.

**Define the reported quantity.** For independent pixels with a common expected source power and known variances \(v_k\), the minimum-variance linear estimator uses weights proportional to \(1/v_k\) and has variance \(1/\sum_k 1/v_k\). For a specific variable power profile this same estimator measures a weighted average. For a fixed linear sum with correlated pixels, propagate the full covariance. The 2014 all-sky statistic instead averages the real parts of phase-rotated, noise-normalized cross products along each proposed curve. Equal-length curves have a common scaling between their sum, mean, and variance-normalized sum at fixed noise level. Curves of different lengths require the chosen normalization in calibration. [Thrane et al., Eqs. (3.15)–(3.19)](https://arxiv.org/abs/1012.2150v3) · [Thrane & Coughlin, Eqs. (1)–(8)](https://arxiv.org/abs/1401.8060v1)

**Calibrate the search.** Each delay rotates the same complex map; curves can reuse the same pixels. For independent proper unit-variance complex detector noise let \(p_k=\sqrt2 z_{I,k}^*z_{J,k}\). The real part after a fixed rotation has unit variance. For two arithmetic-mean track scores with lengths \(L_a,L_b\), the noise covariance is
\[
(L_a L_b)^{-1}\sum_{k\in\Gamma_a\cap\Gamma_b}\cos[2\pi f_k(\tau_a-\tau_b)] .
\]
Independence between different pixels eliminates all remaining terms. VAL-BURST-SEARCH-001 found covariance 0.06264 ± 0.00053 for the predicted 0.06250 between two eight-pixel curves with four shared cells at equal delay. At a cutoff learned from a single curve and delay, 929 of 80,000 independent noise maps crossed for that fixed choice and 3,359 crossed when either curve and either of two delays could win. Calibrate the loudest candidate per map with the actual template count, coverage, mask, weights and clustering. Estimating an event rate also requires a time model and live exposure.
