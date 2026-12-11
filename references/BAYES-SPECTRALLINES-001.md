---
id: "BAYES-SPECTRALLINES-001"
title: "Spline continuum and resonant-line uncertainty in a short-segment PSD"
domain: "bayesian-inference"
status: "analytically reviewed"
summary: "Separating broad and narrow spectral variation constrains a diagonal covariance model without identifying the excitation of an individual Fourier coefficient."
aliases: ["BayesLine", "Lorentzian conditioning", "spline spectral continuum"]
prerequisites: ["DSP-PSD-001", "BAYES-DIMENSION-001"]
related_concepts: ["BAYES-ONSOURCE-001"]
sources: ["PAPER-LITTENBERG-BAYESLINE", "PAPER-CHATZIIOANNOU-PSD"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Spline continuum and resonant-line uncertainty in a short-segment PSD

In a segment of length T with positive-frequency spacing 1/T, model a one-sided strain PSD S(f) by a positive continuum plus a sum of narrow positive line profiles. The continuum can use movable cubic spline knots. The number of knots and the number of lines each receive a prior. A line with central frequency f₀, peak PSD A and dimensionless quality Q has near-resonance shape A/[1+(2Q(f−f₀)/f₀)²] for Q large and |f−f₀|≪f₀. This follows by expanding f₀²−f²≈−2f₀(f−f₀) in the source oscillator profile, in the untruncated core. Thus full width at half peak is ≈f₀/Q. A and S have units strain²/Hz, while integrated line power has units strain². Truncated tails and the interpolation rule remain part of the model. [Littenberg & Cornish, §IV.A–C, Eqs. (3)–(5)](https://arxiv.org/abs/1410.3852v1)

Even if noise is stationary, the expected windowed periodogram convolves the true spectrum with the squared spectral window normalized to unit area. For a line much narrower than 1/T, the observed peak shape is mostly the window response and identifies primarily the integrated line strength. For the untruncated approximate Lorentzian, integrating over offsets gives πAf₀/(2Q). Distinct (A,Q) pairs with the same A/Q are then difficult to distinguish. Truncation affects this approximation when the chosen cutoff enters the core; frequency drift during a segment broadens the observed line independently of resonant damping. A spline knot can absorb a locally broad line. A small uncertainty on their sum does not imply a small uncertainty on either component.

Use the inferred total PSD to specify Gaussian residual variances with the correct likelihood normalization. A narrow-band transient can instead be a phase-coherent mean, while line power describes a variance. A stationary PSD model discards the relative phase of independent bins and cannot by itself recover phase evolution. A candidate at a sharp spectral feature warrants comparing these competing descriptions under the same segment and window. [Chatziioannou et al., §II](https://arxiv.org/abs/1907.06540)
