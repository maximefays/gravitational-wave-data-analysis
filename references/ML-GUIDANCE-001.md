---
id: ML-GUIDANCE-001
title: Conditioning a diffusion reconstruction on detector data
domain: machine-learning
status: source-reviewed
summary: Distinguish the annealed observation likelihood from the clean-data likelihood
  and derive an exact Gaussian check for guided sampling.
aliases:
- conditional diffusion
- likelihood guidance
- inverse problem
- posterior score
prerequisites:
- ML-REVERSE-SDE-001
related_concepts:
- INV-REG-001
- NET-RANK-001
sources:
- PAPER-SONG-SDE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Conditioning a diffusion reconstruction on detector data

At artificial noise level \(t\), Bayes' rule gives \(\nabla_x\log p_t(x\mid y)=\nabla_x\log p_t(x)+\nabla_x\log p_t(y\mid x)\). The second factor is the observation law **given the perturbed latent** \(X_t=x\), while detector physics usually specifies \(p(y\mid X_0)\). For a conditional Markov chain \(Y\leftarrow X_0\rightarrow X_t\), the required likelihood is the integral \(\int p(y\mid x_0)p(x_0\mid X_t=x)dx_0\). Substituting \(x\) directly into a detector forward model is therefore an approximation except in special cases. [Song et al., §5, Eq. (14) and Appendix I](https://arxiv.org/abs/2011.13456v2)

An explicit real Gaussian check takes \(X_0\sim N(0,\tau^2)\), \(X_t=X_0+\eta,\ \eta\sim N(0,s_t^2)\), and \(Y=aX_0+\epsilon,\ \epsilon\sim N(0,\sigma^2)\), all added noise independent. The conditional mean and variance of \(X_0\mid X_t=x\) are \(kx\) and \(v=\tau^2(1-k)\), with \(k=\tau^2/(\tau^2+s_t^2)\). Integrating the detector likelihood gives \(Y\mid x\sim N(akx,\sigma^2+a^2v)\). Its guidance is \(ak(y-akx)/(\sigma^2+a^2v)\), which reduces to the clean-data gradient only when \(s_t=0\) (apart from degeneracies). As the artificial variance becomes large, the noisy coordinate carries little information about \(Y\), while clean-likelihood substitution can apply a substantial spurious force.

In a network replace \(a\) by the calibrated response in common whitened coordinates and propagate covariance through the conditional waveform distribution. For any direction exactly invisible to the detectors, observations can only update it through a specified prior dependence on measured directions. Adding a sharp conditional gradient in a truly independent null direction injects information absent from the model. A solver producing smooth plausible draws can still underestimate uncertainty along weak polarizations. This analytical check concerns posterior reconstruction under a chosen prior. Computing detection evidence also requires model normalizations and a competing null or glitch likelihood.

[Inspected source edition](https://arxiv.org/abs/2011.13456v2)
