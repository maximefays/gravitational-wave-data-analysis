---
id: TRACK-MOYAL-001
title: When a bilinear time-frequency path approximates a coherent chirp likelihood
domain: burst-searches
status: source-reviewed
summary: Separate the exact Wigner overlap from the replacement of a template distribution
  by a one-pixel ridge.
aliases:
- Moyal identity
- chirplet likelihood
- Wigner–Ville path integral
prerequisites:
- TF-RIDGE-001
related_concepts:
- TRACK-PHASEMISMATCH-001
- BURST-TRACK-001
sources:
- PAPER-CHASSANDE-BCC
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# When a bilinear time-frequency path approximates a coherent chirp likelihood

For square-integrable complex (x,u) define (W_x(t,f)=∫ x(t+s/2)x^*(t-s/2)exp(−2πifs) ds). Integrating (W_x W_u) over frequency pairs opposite lag variables. The change to coordinates (t+s/2,t-s/2) has unit absolute Jacobian, giving (∬ W_x W_u dt df = |⟨x,u⟩|²). If (x) has strain units, (W_x) has strain² s; the template normalization and noise whitening set the units of the final score. This is a quadratic-form identity, valid also when either distribution is negative locally. Chassande-Mottin and Pai give a particular discrete double-band construction with its own normalization, followed by two approximations. [§V.B, Eqs. (54)–(59)](https://arxiv.org/abs/gr-qc/0512137v2)

First, for a real constant-envelope waveform with unknown carrier phase the exact profile fit uses the Gram matrix of (cos φ, sin φ). Replacing it by a scalar identity needs approximately equal norms and orthogonality. Close to DC a sine quadrature can vanish. Second, replacing (W_u) by mass on the instantaneous-frequency chain yields an additive path sum of *signed* data pixels. A chirp of exactly quadratic phase on the whole line has phase difference at symmetric times linear in lag, giving an ideal spectral line in the distributional limit. Finite support multiplies the lag kernel, broadening the ridge. Higher odd phase derivatives in the lag expansion or discrete aliases further change the shape. Discrete Moyal requires the paper's sampling and normalization; an arbitrary positive spectrogram generally cannot be inserted into the same equality.

In a two-component observation the interference term can sit along an otherwise plausible chain. Taking the absolute value of all Wigner cells converts alternating phase into systematic positive support. Conversely discarding off-ridge negative template weights breaks cancellations required by the exact likelihood. The graph maximization of the additive approximation can be exact *for that approximation* even when the waveform likelihood differs. Evaluate both approximation error for an admissible chirp and the final noise distribution under the chosen bank.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0512137v2)
