---
id: ML-MESH-001
title: Mesh transfer and aliasing in a learned spectral operator
domain: machine-learning
status: source-reviewed
summary: Determine which Fourier modes correspond to the same physical frequency when
  a field surrogate changes sampling resolution.
aliases:
- discretization transfer
- zero-shot super-resolution
- Fourier neural operator aliasing
prerequisites:
- ML-FOURIER-OP-001
related_concepts:
- DSP-WINDOW-001
- TF-ATOMS-001
sources:
- PAPER-LI-FNO
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Mesh transfer and aliasing in a learned spectral operator

On a fixed periodic interval of physical length \(L\), the \(k\)-th Fourier series mode has frequency \(k/L\) cycles per unit length. An operator multiplier \(R(k)\) can be reused on a new uniform grid if its coordinates, domain, normalization and resolved modes have the same physical meaning. A finite set of retained modes must lie below the usable Nyquist limit on both grids. Changing \(L\) at fixed index changes the physical mode. Comparing equal integer bin labels from different segment durations in a strain analysis therefore applies a different transfer function.

There is an exact information obstruction to interpreting mesh reuse as measured super-resolution. At grid points \(x_j=jL/N\), \(e^{2\pi i kx_j/L}\) and \(e^{2\pi i(k+N)x_j/L}\) are identical. Their downsampled records cannot identify the original continuous frequency. A deterministic surrogate gives the same prediction to identical inputs. It can infer a probable high-frequency continuation under a learned population or use newly resolved input measurements, but neither establishes that a specific fine-scale realization was observed at coarse resolution. Nonlinearities may generate unresolved frequencies that alias differently on different grids, so using the same parameters at each resolution does not by itself prove convergence of the discrete maps. [Li et al., §4 and resolution-transfer experiments in §5](https://arxiv.org/abs/2010.08895v3)

For an operator trained on simulations, specify whether the test changes only discretization of the same continuum problem, the spatial measurement process, or the physical domain and boundary conditions. Compare against proper quadrature-weighted continuum error where possible, and distinguish representation error from forward-model error. For a proposed GW upsampling method, high-frequency phase compatibility with independently measured detector channels is an observable check. A high-resolution reconstruction loss or plausible-looking fine texture cannot supply evidence of extra signal power without a generative model linking the measurements to those modes.

[Inspected source edition](https://arxiv.org/abs/2010.08895v3)
