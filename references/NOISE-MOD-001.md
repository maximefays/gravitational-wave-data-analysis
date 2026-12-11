---
id: NOISE-MOD-001
title: Regressing a witnessed modulation and testing signal transfer
domain: noise-subtraction
status: verified
summary: Form products of a fast carrier and slow witnesses, freeze their filters, and measure residual noise and injected signal transfer separately.
aliases: [NonSENS, sideband subtraction, bilinear coupling, witness safety]
prerequisites: [NOISE-WIENER-001]
related_concepts: [DET-READOUT-001]
sources: [PAPER-VAJENTE-2020, PAPER-CUOCO-2025]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Regressing a witnessed modulation and testing signal transfer

A carrier \(w\) can be well measured while its strain coupling changes. For a sufficiently slow measured modulation \(m_i\), fit stationary filters to the products \(z_i=w m_i\); include \(z_0=w\). Predict strain contamination as \(\sum_i a_i*z_i\). The transfer of \(a_i\) has units of strain per product unit. Multiplication in time generates sidebands in frequency, so filtering \(w\) alone can miss the modulated component. The product approximation needs a kernel that changes little across the slow input frequencies. An unmeasured modulator limits the achievable subtraction. [Vajente et al., Eqs. (2)–(9)](https://arxiv.org/abs/1911.09083v3)

On a noise-only fitting epoch, solve least squares on the product channels or fit causal stable filters against the weighted residual spectrum. Inspect conditioning when several witnesses share the same modulation. Freeze parameters and feature construction, then test on disjoint epochs and compare with a stationary carrier-only fit. Compare a target-band residual PSD and its uncertainty under the same windows and quality cuts. For a balanced \(m=\pm1\), independent unit-variance carrier and target \(y=(a+b m)w+\epsilon\), the best scalar linear coefficient is \(a\); its residual variance is \(b^2+\mathrm{Var}(\epsilon)\). The product model can reach \(\mathrm{Var}(\epsilon)\) when its parameters are known.

A lower residual PSD does not establish signal preservation. If an injection \(s\) changes the carrier channel to \(w+\gamma s\), the frozen subtraction passes \([1-\gamma(\hat a+\hat b m)]s\) in the instantaneous model. If the modulator also senses the injection, recompute its products including that response. Adding software signals only to the target tests the zero-witness-leakage branch. Detector actuator injections can test a different part of the transfer chain. Compare recovered amplitude and phase with their uncertainties across epochs, frequencies and amplitudes. [Vajente et al., Sec. IV.3](https://arxiv.org/abs/1911.09083v3) · [Cuoco et al., detector cleaning](https://arxiv.org/abs/2412.15046v1)

## Analysis workflows

- [Select witnesses and validate subtraction from calibrated strain](methodology/NOISE-SUBTRACTION.md)
