---
id: ML-REVERSE-SDE-001
title: Reverse diffusion and deterministic probability flow
domain: machine-learning
status: source-reviewed
summary: Distinguish two dynamics with matching one-time densities and specify the
  marginal score and time convention they require.
aliases:
- score-based SDE
- reverse diffusion
- probability flow ODE
- Fokker–Planck
prerequisites:
- ML-LATENT-001
related_concepts:
- ML-GUIDANCE-001
- ML-FLOW-DENSITY-001
sources:
- PAPER-SONG-SDE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Reverse diffusion and deterministic probability flow

Consider artificial corruption in standardized real coordinates \(dX=f(X,t)dt+g(t)dW_t\) for increasing \(t\), with scalar state-independent diffusion. Write \(s_t=\nabla_x\log p_t(x)\), the **data-coordinate** gradient of a marginal density, not a simulator parameter score. With smooth positive marginals and regular diffusion, the reverse-time SDE run in decreasing \(t\) has drift \(f-g^2s_t\) and reverse Brownian increments with variance \(|dt|I\). A deterministic ODE with velocity \(v=f-\tfrac12g^2s_t\) has the same one-time marginal laws when initialized at the corresponding marginal. The distinction between factors one and one half follows from comparing the forward Fokker–Planck equation \(\partial_t p=-\nabla\cdot(fp)+\tfrac12g^2\Delta p\) with the continuity equation \(-\nabla\cdot(vp)\), using \(ps_t=\nabla p\). [Song et al., Eqs. (5)–(7), (13), Appendix D](https://arxiv.org/abs/2011.13456v2)

For the stationary one-dimensional Ornstein–Uhlenbeck example \(f=-x,\ g=\sqrt2,\ p_t=N(0,1)\), the flow velocity vanishes while the reverse SDE remains stochastic. They still have the same unit normal marginal at every time. Thus the two dynamics have no claim to the same temporal correlations or actual physical waveform trajectories. The reverse clock is an artificial scale parameter. A state-dependent or matrix-valued diffusion needs the more general divergence term and covariance tensor; blindly substituting a measured PSD for \(g^2\) in the scalar formula changes the equation.

Practical learned scores, finite solver steps, approximate terminal prior and a positive early stopping time introduce different errors. Even exact draws from a signal prior produce signal-like shapes in the absence of an observation. To use a generated waveform in an astrophysical inference specify its relationship to measured detector data, source prior and conditional likelihood. Matching a marginal generation metric or visually restoring mean morphology cannot calibrate a GW detection ranking.

[Inspected source edition](https://arxiv.org/abs/2011.13456v2)
