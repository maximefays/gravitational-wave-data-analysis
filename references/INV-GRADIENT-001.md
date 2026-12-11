---
id: INV-GRADIENT-001
title: Gradient cosparsity, connected regions and invisible offsets
domain: cross-disciplinary
status: source-reviewed
summary: Derive the dimension of a piecewise-constant image model from a graph of
  zero differences and check which offsets the network measures.
aliases:
- graph total variation
- fused lasso
- gradient cosparsity
- piecewise-constant fields
prerequisites:
- INV-COSUPPORT-001
related_concepts:
- TF-ATOMS-001
- INV-SPARSE-001
sources:
- PAPER-NAM-COSPARSE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Gradient cosparsity, connected regions and invisible offsets

Give a time-frequency lattice one real value \(x_v\) per vertex, orient its edges arbitrarily and let \(D\) be the edge-vertex incidence matrix: \((Dx)_{vw}=x_w-x_v\). Select a set of edges \(\Lambda\) across which differences vanish. Within each connected component of the graph of \(\Lambda\), summing differences along a path gives equality of all values. Conversely arbitrary component offsets obey every selected equality. Hence \(\dim\ker D_\Lambda\) equals the number of connected components, including isolated vertices. Cycles create row dependencies: a square whose four boundaries are constrained has one free value, exactly as with any three edges spanning the vertices. Counting four independent zero differences would give dimension zero. [Nam et al., §§2.3 and 3.3, Proposition 6 and Appendix C](https://arxiv.org/abs/1106.4987v1)

If \(Z\) contains the component-indicator columns and \(M\) is the measurement operator, feasible noiseless data have the form \(MZb\). With the partition fixed, region intensities are identifiable iff \(MZ\) has full column rank. Unknown partitions also require separation of distinct images as in INV-COSUPPORT-001. A graph total-variation fit may minimize \(\tfrac12\|y-Mx\|^2+\lambda\sum_e w_e |(Dx)_e|\). Here \(w_e\) define the relative physical importance of time and frequency changes. Lattice spacings in seconds and hertz must be absorbed consistently. A single uniform \(w_e\) on an arbitrarily stretched display imposes a grid-dependent prior.

The penalty vanishes identically on constants. If the instrument also rejects a constant offset, neither fit nor penalty identifies it. A phase-varying complex waveform can have smooth magnitude and rapidly varying complex gradient; specify which field is constrained. A spectrogram of random powers has a non-Gaussian, potentially dependent residual field, so the quadratic objective is a modelling choice. An isolated weak pixel pays a boundary cost on every adjacent edge and may vanish from the reconstruction, whereas a broad region pays primarily at its perimeter. Region recovery or improved image error yields no rare-event calibration. A track search through such an estimated map must propagate any tuning of weights and threshold into its background.

[Inspected source edition](https://arxiv.org/abs/1106.4987v1)
