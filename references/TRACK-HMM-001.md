---
id: TRACK-HMM-001
title: Tracking a wandering frequency under a physical transition model
domain: burst-searches
status: source-reviewed
summary: Choose a state resolution and drift law, then test whether the transition
  probabilities describe the proposed signal population.
aliases:
- hidden Markov model
- frequency random walk
- drift time
- partial coherence
prerequisites:
- CW-FSTAT-001
- BURST-GRAPH-001
related_concepts:
- TRACK-EVIDENCE-001
- TRACK-PATH-NULL-001
sources:
- PAPER-SUVOROVA-HMM
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Tracking a wandering frequency under a physical transition model

Represent the unknown source frequency in successive nonoverlapping coherent intervals of length \(T\) seconds by states \(q_t\). Define \(A_{ji}=\Pr(q_t=j\mid q_{t-1}=i)\), with **columns** normalized. The source takes \(\Delta f=1/(2T)\) Hz, a roughly uniform starting distribution across the search band, and an interior walk that moves down one bin, stays put, or moves up one bin with probability \(1/3\) each. A within-segment frequency change small compared with the analysis resolution helps keep a narrowband coherent filter matched. Equation (6) motivates the choice of drift interval; Eq. (7) specifies the discrete model. [Suvorova et al., §II.B–D](https://arxiv.org/abs/1606.02412v1)

For bounded deterministic \(|\dot f|\le a\), the sufficient design inequality \(aT\lesssim\Delta f\) yields \(T\lesssim(2a)^{-1/2}\). For a Brownian frequency increment of variance \(2D_fT\), with diffusion coefficient in Hz²/s, the RMS condition \(\sqrt{2D_fT}\lesssim1/(2T)\) gives \(T^3\lesssim1/(8D_f)\). The latter is a design estimate; a Gaussian increment has unbounded support, and staying in a bin throughout the interval is a first-passage question beyond an endpoint RMS bound. Conversely a discrete walk with the stated equal transition probabilities has variance \(2\Delta f^2/3\) per step and effective diffusion coefficient \(\Delta f^2/(3T)\). Changing \(T\) while retaining the same three probabilities changes the physical prior.

Boundary treatment matters. At a band edge, losing a transition carries probability mass outside the tracked band. Renormalizing two surviving steps instead conditions the population on confinement at that edge. An explicit outside state can represent escape. Record the chosen transitions and starting prior together with assumed spindown, drift and observation gaps. Likelihoods for gapped segments with no information can be set state-independent while propagating multiple physical steps. Repeating an observed segment after a gap spuriously increases evidence. A Markov continuity model can connect weak compatible features while suppressing rapid glitches; it suppresses equally rapid astrophysical signals as well.

[Inspected source edition](https://arxiv.org/abs/1606.02412v1)
