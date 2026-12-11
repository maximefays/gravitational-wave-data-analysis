---
id: INV-BLOCK-UNCERTAINTY-001
title: Block uncertainty between two waveform representations
domain: cross-disciplinary
status: source-reviewed
summary: Bound simultaneous group sparsity in two orthonormal bases to test whether
  shared morphology is physically discriminating.
aliases:
- block uncertainty relation
- morphological component analysis
- dual sparsity
prerequisites:
- INV-BLOCK-COHERENCE-001
related_concepts:
- TF-ATOMS-001
- INV-COSUPPORT-001
sources:
- PAPER-ELDAR-BLOCK
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Block uncertainty between two waveform representations

Let two unitary bases \(\Phi,\Psi\) represent the same nonzero \(x\), with equal-length groups of \(d\) columns. Let \(A,B\) count the nonzero groups in \(a=\Phi^Hx,\ b=\Psi^Hx\). Write \(c=\max_{i,j}\|\Phi_i^H\Psi_j\|_{\rm op}=d\mu_B(\Phi,\Psi)\). Then
\[
\sqrt{AB}\ge c^{-1}.
\]
To see this, expand \(\|x\|^2=\sum_{ij}a_i^H\Phi_i^H\Psi_j b_j\) and bound each term by \(c\|a_i\|\|b_j\|\). Each sum of block norms is at most \(\sqrt{A}\|x\|\) or \(\sqrt B\|x\|\) by unitarity, so the result follows. At \(d=1\) it gives the usual product uncertainty for support sizes in two orthonormal bases. [Eldar et al., Theorem 1, §III](https://arxiv.org/abs/0906.3173v2)

If the bases share a block direction then \(c=1\) and even a signal concentrated in one block in both descriptions can be consistent with the bound. Equal group mixing across \(R\) blocks can give \(c=1/\sqrt R\) (use a unitary Fourier transform across groups tensored with identity within a group); then \(AB\ge R\). These are geometric comparisons at fixed bases. They do not measure random noise coherence, stationarity or propagation causality.

To assess a signal dictionary and a glitch dictionary, apply the detector response and whitening first. The resulting two systems can lose orthonormality; recompute subspace intersections rather than quoting the unitary inequality verbatim. Moreover the theorem controls exact zero counts. Under weak signals and continuous noise every observed group can be nonzero. Near-sparsity claims require explicit energy-tail budgets and an uncertainty bound allowing approximation. A learned transform that makes both classes sparse can be convenient for reconstruction while providing little discrimination: test whether the small feasible supports in the two models can represent the same network strain. High visual concentration in either representation alone answers a different question.

[Inspected source edition](https://arxiv.org/abs/0906.3173v2)
