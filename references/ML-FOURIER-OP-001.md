---
id: ML-FOURIER-OP-001
title: Function-to-function regression with a Fourier neural operator
domain: machine-learning
status: source-reviewed
summary: Identify the signal directions in a Fourier operator layer, its translation
  symmetry and the distribution defining its error.
aliases:
- neural operator
- FNO
- spectral convolution
- operator learning
prerequisites:
- DSP-WINDOW-001
related_concepts:
- ML-MESH-001
- NOISE-WIENER-001
sources:
- PAPER-LI-FNO
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Function-to-function regression with a Fourier neural operator

An operator surrogate maps an input field \(a\) to another field \(u=\mathcal G(a)\), e.g. a spatial witness field to a predicted environmental response. Training pairs sample a law over input **functions**. For squared field error and sufficient model capacity, the target with noisy labels is \(E[u\mid a]\) in the chosen coordinate norm. Its error distribution is weighted by the training population and quadrature measure. A low average field error can leave poorly sampled sensor geometries or weak morphological classes unconstrained.

In the translation-invariant periodic version, lift the input to multiple channels \(v\), then update
\[
v'(x)=\sigma\{Wv(x)+\mathcal F^{-1}\!\left(R(k)\widehat v(k)\right)(x)\}.
\]
Each retained integer mode has its own complex channel-mixing matrix; the multiplier is zero off the selected set in this branch. For real fields impose conjugate symmetry or use consistent half-spectrum transforms. The local \(Wv\) branch and pointwise nonlinearity can pass or create high frequencies, so a mode cutoff inside the integral kernel is not an output bandwidth guarantee. For example, squaring a retained sinusoid produces DC and a component at twice its frequency. [Li et al., §§3–4, Definitions 1–3](https://arxiv.org/abs/2010.08895v3)

A translation by \(b\) multiplies the input coefficient by a scalar phase, which commutes with \(R(k)\). Local channel maps shared over position and pointwise nonlinearities also commute with translation. Explicit coordinates, padding and spatially varying side inputs can change this property. A linear frequency-dependent Wiener filter has this same multiplier structure under stationarity, with a specific second-order optimum. A nonlinear learned operator is optimized for the supplied output loss instead. For witness subtraction check the residual response to the astrophysical subspace as well as mean prediction error. A model trained directly on strain targets may absorb signal correlated with its inputs.

[Inspected source edition](https://arxiv.org/abs/2010.08895v3)
