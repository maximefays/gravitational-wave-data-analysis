---
id: ML-DENOISE-001
title: What a denoiser trained on noisy targets reconstructs
domain: machine-learning
status: analytically-checked
summary: Derive the conditional mean target and check amplitude, phase and morphology transfer when exposures or detector channels differ.
aliases:
- denoising autoencoder
- Noise2Noise
- Noise2Astro
- astronomical photometry
- self-supervised denoising
- weak-signal reconstruction
- conditional mean
prerequisites: []
related_concepts:
- ML-LATENT-001
- ML-TRANSFER-001
sources:
- PAPER-LEHTINEN-2018
- PAPER-ZHANG-2022
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# What a denoiser trained on noisy targets reconstructs

Let \(S\) be a latent signal, \(X\) the available noisy input and \(Y\) the noisy target in the same coordinates and units as \(S\). Under finite second moments, squared-loss regression decomposes as
\[
E\|Y-f(X)\|^2=E\|Y-E[Y\mid X]\|^2+E\|E[Y\mid X]-f(X)\|^2.
\]
Orthogonality follows by conditioning the cross term on \(X\). If \(E[Y-S\mid X]=0\), clean and noisy targets yield the same population minimizer. Two independent zero-mean noise draws given \(S\), each with zero conditional mean, suffice. Merely requiring zero marginal noise mean does not. Copying an input to its target makes the identity map optimal if the network permits it. Selecting both views above a threshold can bias even initially independent noises. Absolute-deviation loss targets a conditional median instead. [Lehtinen et al., Sec. 2, Eqs. (3)–(6)](https://arxiv.org/abs/1803.04189v3)

A denoising autoencoder implements a corruption-to-target map through an encoder and decoder. A bottleneck can regularize, but a U-Net skip can pass noise and a narrow bottleneck can discard rare morphologies. Even a perfect conditional mean shrinks weak signals. For \(S\sim N(0,\sigma_S^2)\), \(X=S+N\), \(N\sim N(0,\sigma_N^2)\) independent, completing the Gaussian square gives \(E[S\mid X]=\sigma_S^2 X/(\sigma_S^2+\sigma_N^2)\). The estimator minimizes squared error over the prior, while for a fixed \(S=s\) its noise-averaged amplitude is attenuated by that factor. Units and phase convention must match on both sides. A lower pixel MSE alone cannot establish unbiased recovered strain, energy or detection efficiency.

**What transfers from astronomy.** Independent exposures of one source require alignment, comparable point-spread functions, and an exposure calibration that preserves expected flux. Zhang et al. use simulated galaxy Sérsic profiles under Poisson or Gaussian perturbations and check photometry and morphology. A GW transient cannot be observed twice by one detector in fresh noise. Independent noise realizations can be made for injections. For a network, channel \(b\) measures \(F_bh\), a different projection from \(F_ah\); using \(b\) as a target therefore estimates \(E[F_bh\mid d_a]\) under the training population and conditional noise model. Common environmental noise produces a predictable target term. Check phase, polarization and amplitude transfer, noise-only triggers, and overlay independent physics-based reconstructions at matched FAR. The astronomical study does not establish strain sensitivity. [Zhang et al., Sec. 2 and Fig. 1](https://arxiv.org/abs/2209.07071v1)
