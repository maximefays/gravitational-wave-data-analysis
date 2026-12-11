---
id: ML-STATE-FILTER-001
title: Linear state-space sequence layers as causal convolutions
domain: machine-learning
status: source-reviewed
summary: Read a learned sequence model as a causal filter to identify memory, initial-condition
  and boundary assumptions.
aliases:
- structured state space
- S4
- linear recurrence
- impulse response
prerequisites:
- DSP-WHITEN-001
related_concepts:
- ML-STATE-POLE-001
- ML-ATTENTION-001
sources:
- PAPER-GU-S4
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Linear state-space sequence layers as causal convolutions

For a discrete time-invariant layer with \(n\) latent coordinates,
\[
x_k=\bar A x_{k-1}+\bar B u_k,\qquad y_k=Cx_k+Du_k .
\]
Unrolling at zero initial state gives a causal convolution \(y_k=Du_k+\sum_{j=0}^k C\bar A^j\bar B\,u_{k-j}\). For nonzero \(x_{-1}\), add \(C\bar A^{k+1}x_{-1}\). The sequence of impulse matrices is completely determined by the state dynamics. A scalar mode \(a\) contributes a tail proportional to \(a^j\); a sum of modes can approximate oscillatory or multi-time-scale kernels. The source obtains a tractable long convolution by exploiting structure in a state-space parameterization. [Gu, Goel and Ré, §§2–3, Eqs. (3)–(5)](https://arxiv.org/abs/2111.00396v3)

This equivalence holds for a single linear time-invariant block with a specified initial state. Nonlinear gates and time-dependent state transitions can make the effective kernel input-dependent. FFT evaluation must implement linear convolution with padding; circular wrap lets information near the record's end affect the beginning and can spuriously improve apparent onset detection. Running states continuously over observing gaps has a different impulse response from zeroing them at each window, even with frozen weights. Gaps need an explicit state propagation or reset rule.

In stationary Gaussian noise a known fixed linear filter has an output spectrum determined by the filter transfer matrix and input spectral matrix. A learned filter gains matched-filter optimality only if the physical waveform, inverse-noise weighting and objective imply the matched response. A long memory can collect coherent weak energy, or retain an old disturbance into subsequent candidate windows. Noise scores from adjacent predictions then share input history. The effective exposure and holdout split must follow this history, especially when reporting an event false-alarm rate. Sequence reconstruction, next-step prediction and stream-level event detection each imply different training and evaluation targets.

[Inspected source edition](https://arxiv.org/abs/2111.00396v3)
