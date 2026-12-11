---
id: TRACK-PHASEMISMATCH-001
title: Chirplet-chain frequency regularity and accumulated phase error
domain: burst-searches
status: source-reviewed
summary: Convert bounded frequency derivatives and grid quantization to a phase-mismatch
  bound for a coherent unknown chirp.
aliases:
- best chirplet chain
- phase mismatch
- chirp-rate bank
- frequency quantization
prerequisites:
- STAT-MATCH-001
related_concepts:
- TF-ATOMS-001
- TRACK-MOYAL-001
- CBC-METRIC-001
sources:
- PAPER-CHASSANDE-BCC
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Chirplet-chain frequency regularity and accumulated phase error

A constant-envelope analytic chirp on an interval of duration (T) has unit-norm template (u(t)=T^{-1/2}exp(iφ(t))) with (f=φ′/(2π)) in Hz. Approximate (f) by linear interpolation of frequency nodes quantized on a grid of step (Δ f) at time spacing (Δ t). Adjacent integer indices (j_k) have a first-difference bound (|j_{k+1}-j_k|≤ ‖f′‖∞ Δ t/Δ f+1); a second difference obeys (|j_{k+1}-2j_k+j_{k-1}|≤ ‖f″‖∞ Δ t^2/Δ f+2). The second allowance includes all three rounding errors. These inequalities give conservative admissibility rules for a specified smoothness class and frequencies inside the bank. Chassande-Mottin and Pai distinguish chain admissibility from the loss of coherent signal for the chosen discretization. [§IV, Eqs. (13)–(23)](https://arxiv.org/abs/gr-qc/0512137v2)

For a twice differentiable frequency, linear interpolation error within a cell is at most (‖f″‖∞ Δ t^2/8); interpolating rounded endpoints adds at most (Δ f/2). Denote this bound by (b) Hz. The unwrapped phase difference (δ(t)) between true and integrated approximate frequencies spans at most (2π bT) radians. A constant phase shift is absorbed by the quadrature fit. For uniform squared amplitude the exact complex overlap is (|E_t exp(iδ)|^2); averaging (1-cos(δ(t)-δ(t′))) over independent times and using (1-cos x ≤ x^2/2) gives (1-|E_t exp(iδ)|^2 ≤ Varₜ(δ) ≤ π² b^2T^2). This conservative independent check may be vacuous for long records. A constant frequency offset gives an exact squared sinc and illustrates accumulated error. For uneven whitened envelope replace the uniform time weight with the appropriate normalized squared amplitude. Searching a bank admitting every such chain addresses template approximation; it does not determine the false-alarm cost of their maximum.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0512137v2)
