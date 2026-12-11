---
id: TF-DUAL-001
title: Stable inversion of a redundant analysis frame
domain: signal-processing
status: source-reviewed
summary: Use the lower frame bound to bound waveform error and recover a consistent
  coefficient vector after editing a spectrogram.
aliases:
- canonical dual
- frame bounds
- coefficient consistency
- Moore–Penrose synthesis
prerequisites:
- TF-ATOMS-001
related_concepts:
- INV-REG-001
- TF-ERASURE-001
sources:
- PAPER-MORGENSHTERN-FRAMES
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Stable inversion of a redundant analysis frame

Represent a finite, whitened record by \(x\in\mathbb C^n\) and its **complex** time-frequency samples by \(c=Tx\), with atom \(g_j^H\) in row \(j\) of the \(m\times n\) matrix \(T\). The representation is a frame when \(a I\preceq S=T^HT\preceq b I\) for \(0<a\le b<\infty\). The optimal bounds are the extreme eigenvalues of \(S\). Absorb discrete quadrature weights into \(T\) before comparing units. For dimensionless whitened samples and atoms, all three quantities are dimensionless. [Morgenshtern and Bölcskei, Theorems 3.9–3.13](https://arxiv.org/abs/1104.4300v1)

The synthesis map \(T^\dagger=S^{-1}T^H\) satisfies \(T^\dagger T=I_n\). The resulting inverse uses atoms \(S^{-1}g_j\), which can have longer support than the original windows. For a tight frame \(S=aI\), a scaled adjoint suffices. For arbitrary edited coefficients \(u\), minimizing \(\|Tv-u\|^2\) gives \(v=T^\dagger u\) by the normal equations. On reanalysis the coefficients are \(TT^\dagger u=P_{\mathrm{ran}T}u\). This is an orthogonal projector of rank \(n\), generally smaller than \(m\). Thus a time-frequency mask can request an impossible coefficient pattern. For \(T=(1,1)^T/\sqrt2\) masking the second copy of a unit sample gives a synthesized amplitude \(1/2\) and reanalysis restores two equal coefficients.

For additive coefficient error \(e\), \(\|T^\dagger e\|\le\|e\|/\sqrt a\), with equality in a weakest left singular direction. This is a deterministic worst case. When variability instead comes entirely from time-domain noise, \(c=T(x+n)\) and exact inversion returns \(x+n\) with all its original variability. Redundancy alone yields no improvement in detection power for that experiment. When \(u\) has independent measurement errors of unequal variance, weight the residual by their precision to obtain a different inverse. In practice solve the linear least squares problem or exploit a verified tight-frame identity. Record whether padding, gaps, endpoint treatment and masking have changed \(T\) or only the observed coefficients. A magnitude-only image is nonlinear and lies outside this inverse.

[Inspected source edition](https://arxiv.org/abs/1104.4300v1)
