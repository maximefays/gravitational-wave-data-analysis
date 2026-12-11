---
id: INV-BLOCK-PURSUIT-001
title: Greedy selection of an entire waveform subspace
domain: cross-disciplinary
status: source-reviewed
summary: Derive block correlation selection and distinguish exact noiseless recovery
  from sequential false alarms in noise.
aliases:
- block orthogonal matching pursuit
- BOMP
- mixed l2,1 minimization
- group selection
prerequisites:
- INV-BLOCK-COHERENCE-001
related_concepts:
- NET-PROJ-001
- STAT-TRIALS-001
sources:
- PAPER-ELDAR-BLOCK
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Greedy selection of an entire waveform subspace

Let \(y=\sum_jD_jc_j\) with at most \(k\) nonzero blocks. Starting from residual \(r=y\), block orthogonal matching pursuit selects a block maximizing \(\|D_j^Hr\|\), adds it to the active set, refits all active coefficients by least squares and projects their entire span out of the next residual. The convex alternative minimizes \(\sum_j\|c_j\|_2\) subject to \(Dc=y\). The source's Theorems 2–3 give sufficient noiseless exact-recovery conditions. With unit columns and equal block size \(d\), one sufficient bound is \((2k-1)d\mu_B+(d-1)\nu<1\); it reduces to the usual coherence condition at \(d=1\). [Eldar et al., §IV, Eqs. (37), (41)–(42)](https://arxiv.org/abs/0906.3173v2)

When the blocks are individually orthonormal, \(\|D_j^Hr\|^2=r^H D_jD_j^Hr\) is projected energy. For a known first block and proper complex white Gaussian noise, twice that energy has \(2d\) real chi-square degrees of freedom. If \(M\) blocks are pairwise orthogonal too, the first chosen energy has CDF \(F_{2d}(2u)^M\). Overlap breaks this factorization. After selection the residual depends on the same initial data, and its correlation with unselected blocks depends both on selected coefficients and on the fact they won. Repeating the first-step null on each later step is generally invalid. On a noiseless exactly represented signal, by contrast, an independent recovery theorem justifies the whole sequence under its own geometric assumptions.

For nonorthogonal blocks, comparing \(\|D_j^Hr\|\) favors large singular values. A direct projected-energy comparison uses \(D_j(D_j^HD_j)^\dagger D_j^H\). A residualized forward regression improvement may also require projecting the new block off the current active space. These criteria can select different groups. Report the actual rule and stopping conditions. Fixed-sky, fixed-duration reconstruction of a known support and a public burst search that scans sky, duration, and greedy model size correspond to distinct statistical experiments even when their final fitted waveform is identical.

[Inspected source edition](https://arxiv.org/abs/0906.3173v2)
