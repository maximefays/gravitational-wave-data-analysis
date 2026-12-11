---
id: RMT-ANGLES-001
title: Angles between response subspaces and worst-case signal loss
domain: cross-disciplinary
status: source-reviewed
summary: Singular values of a cross-basis Gram matrix determine best and worst retained
  coherent power across all polarizations.
aliases:
- principal angles
- canonical correlations
- chordal distance
- worst-case polarization mismatch
prerequisites:
- NET-PROJ-001
related_concepts:
- RMT-GAP-001
- NET-RANK-001
sources:
- PAPER-YU-DAVIS-KAHAN
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Angles between response subspaces and worst-case signal loss

Take orthonormal bases \(U,V\) for two signal spaces in the same **whitened detector coordinates**. The squared fraction of signal norm recovered by the second space, given \(s=Ua\), is \(a^HU^HVV^HUa/(a^Ha)\). By the Rayleigh principle its extrema are the smallest and largest eigenvalues of \(U^HVV^HU\). Their square roots are cosines of principal angles; include zeros when the first space has extra dimensions. They quantify the range of retained coherent noncentrality for a fixed-template-space Gaussian search. For equal rank \(r\), an isotropic distribution of directions in the first space has mean retained fraction \(\|V^HU\|_F^2/r\). The worst direction can be much poorer. An astrophysical polarization prior can weight these directions differently. [Yu, Wang and Samworth, §1](https://arxiv.org/abs/1405.0680v1)

Writing \(P=UU^H,Q=VV^H\) and expanding the trace gives \(\|P-Q\|_F^2=2r-2\|V^HU\|_F^2=2\sum_i\sin^2\theta_i\) for equal ranks. No association between individual columns of \(U\) and \(V\) is needed. The distances are dimensionless. Identical spaces expressed in exchanged polarization bases have all principal angles zero. Two distinct two-planes through the origin in a real three-dimensional detector space share a line; \(\theta_1=0\) then coexists with \(\theta_2>0\). Measuring only the best matched polarization hides that degeneracy. A real network with complex, frequency-dependent delay phases requires the Hermitian product per frequency or a jointly specified broadband model.

Choose the same coordinate system and covariance under both sky hypotheses, include actual phase delays in the basis, and state the retained ranks. If the strain preprocessing itself changes with sky position, map to common whitened coordinates before taking the cross-Gram matrix. A frequency-averaged angle bounds performance only for the specified spectral energy allocation. The fixed-subspace geometry gives neither a sky-grid trials factor nor evidence that a recovered signal is astrophysical.

[Inspected source edition](https://arxiv.org/abs/1405.0680v1)
