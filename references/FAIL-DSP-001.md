---
id: FAIL-DSP-001
title: Treating taper-normalized neighboring powers as independent
summary: Unit mean per-bin power can coexist with substantial correlation between neighboring bins, invalidating independent-bin power tails.
sources: [PAPER-LVC-2020]
related_concepts: [DSP-WINDOW-001, DSP-PSD-001, DSP-WHITEN-001]
---

# Treating taper-normalized neighboring powers as independent

For white Gaussian input and a periodic Hann taper, two adjacent interior complex coefficients can each have unit mean squared magnitude and correlation −2/3. Their power sum has mean 2 and variance 26/9. An independent-bin gamma model has the same mean and variance 2. Increasing the number of records only makes the discrepancy easier to see. It also persists after dividing by an exact ASD.

Detect the problem by measuring off-diagonal covariance **and** pseudo-covariance across independent records. Compare quantiles of the actual summed statistic to predictions. DSP-WINDOW-001 derives the counterexample. VAL-DSP-001 reproduces the adjacent coefficient covariance for two segment lengths.

Calibrate in the actual basis using its covariance eigenvalues where a joint Gaussian model is credible, or reproduce the complete processing in null data. Decimating bins can remove this particular short-range covariance under white noise, with a corresponding loss of frequency information. Colored and nonstationary data need a separate check. The LVC guide documents why tapering itself is important in the presence of a steep low-frequency spectrum. [LVC guide v3, §§4–4.1](https://arxiv.org/abs/1908.11170v3)
