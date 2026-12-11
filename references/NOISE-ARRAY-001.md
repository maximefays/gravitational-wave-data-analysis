---
id: "NOISE-ARRAY-001"
title: "Coherent environmental sensing with correlated witness errors"
domain: "noise-subtraction"
status: "analytically reviewed"
summary: "Compute how much an additional sensor improves field measurement given its gain, self-noise and common environmental contamination."
aliases: ["sensor fusion", "magnetometers", "generalized least squares"]
prerequisites: ["NOISE-WITNESS-001"]
related_concepts: ["NOISE-WIENER-001", "ET-SEISMIC-001"]
sources: ["PAPER-THRANE-2014-MAGNETIC"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Coherent environmental sensing with correlated witness errors

At one frequency an array measures the same field amplitude \(m\) through a known complex steering vector \(a\): \(w=a m+\eta\), with \(E[\eta\eta^H]=N\) positive definite in consistent spectral units. Seek an unbiased scalar witness \(u^Hw\) with \(u^Ha=1\). Minimizing \(u^HNu\) gives \(u=N^{-1}a/(a^HN^{-1}a)\), noise level \((a^HN^{-1}a)^{-1}\), and witness power SNR \(M a^HN^{-1}a\). This follows by Cauchy–Schwarz on \(N^{1/2}u\) and \(N^{-1/2}a\). In contrast to direct strain regression, this objective preserves the physical common field at unit gain. It supplies a new witness for a subsequent coupling estimate.

For \(m_s\) sensors measuring unit gain with independent equal self-noise \(N_s\), simple averaging gives \(N_s/m_s\). Add a common contaminant with power \(N_c\) along the same gain vector: \(N=N_s I+N_c\mathbf1\mathbf1^H\). Every unbiased weight leaves the common term unchanged, so the optimal residual is \(N_s/m_s+N_c\). No increase in sensor count can separate two latent fields with parallel response vectors. A sensor with distinct directional sensitivity, independent coupling information or a structured field prior changes the experiment. Coherent averaging of channels with opposite calibration signs can cancel the desired field completely.

The equal-noise, independent-sensor scaling is the source's Sec. IV.G case. The constrained solve and common-mode counterexample are independent extensions. To evaluate placement use the *measured* complex spatial coherence and local sensor noise in the frequency band of interest, then check whether the resulting witness constrains the field component that actually couples to strain. Separately estimating many gains and covariance entries from a short training interval can negate the oracle benefit of extra channels. [Thrane et al., v2, Sec. IV.G, Eqs. (34)–(39)](https://arxiv.org/pdf/1406.2367v2)
