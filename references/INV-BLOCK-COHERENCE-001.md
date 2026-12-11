---
id: INV-BLOCK-COHERENCE-001
title: Block coherence of a projected signal dictionary
domain: cross-disciplinary
status: source-reviewed
summary: Check whether competing waveform subspaces can be separated after applying
  the network response and whitening.
aliases:
- block coherence
- subcoherence
- group sparse dictionary
- joint polarization blocks
prerequisites:
- RMT-ANGLES-001
- INV-SPARSE-001
related_concepts:
- INV-BLOCK-PURSUIT-001
sources:
- PAPER-ELDAR-BLOCK
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Block coherence of a projected signal dictionary

Group a dictionary into \(L\times d\) blocks \(D_j\) with normalized columns, representing for instance all amplitude or polarization components of a localized atom. The source defines block coherence \(\mu_B=\max_{i\ne j}\|D_i^HD_j\|_{\rm op}/d\) and within-block subcoherence \(\nu=\max_{j,a\ne b}|d_{ja}^Hd_{jb}|\). Equal block size enters the \(1/d\) convention. If each \(D_j\) is an isometry, \(d\mu_B\) is the largest principal cosine across competing spaces. Orthonormalizing blocks preserves their spans but changes coefficient units and regularization unless their new coordinates are explicitly adopted. [Eldar, Kuppinger and Bölcskei, §II and Theorem 3](https://arxiv.org/abs/0906.3173v2)

For \(k\) selected orthonormal blocks and concatenated coefficient vector \(c\), cross-block terms are bounded in magnitude by \(d\mu_B\sum_{i\ne j}\|c_i\|\|c_j\|\). Cauchy–Schwarz bounds the sum by \((k-1)\sum_i\|c_i\|^2\), giving lower and upper squared-norm factors \(1\mp(k-1)d\mu_B\). Extending this to all unions of \(2k\) blocks yields a sufficient uniqueness condition \((2k-1)d\mu_B<1\) for a noiseless \(k\)-block-sparse representation. The same threshold suffices for exact greedy and convex recovery under the source's orthonormal-block assumptions. The condition is conservative since the worst cross-pair need not occur throughout one support.

The dictionary to inspect is the **measured** one \(D=C^{-1/2}F D_{\rm source}\). Two physically different source blocks may become identical on two detectors. Then their block coherence in isometric coordinates reaches \(1/d\), so a claim to distinguish even one active block lacks a uniform guarantee. If the response lowers the dimension inside some blocks, it is invalid to pretend each retained block is still an isometry of the original \(d\)-space. Retain the observable subspace and explicitly account for different ranks. None of these geometric comparisons gives the tail distribution of a search over groups under realistic noise.

[Inspected source edition](https://arxiv.org/abs/0906.3173v2)
