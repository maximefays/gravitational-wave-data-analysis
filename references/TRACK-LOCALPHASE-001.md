---
id: TRACK-LOCALPHASE-001
title: Global phase coherence versus a union of local chirplet subspaces
domain: burst-searches
status: source-reviewed
summary: Derive the effect of segment-by-segment complex amplitude fitting on a path
  projection, its null rank and its failure to reject phase resets.
aliases:
- chirplet path pursuit
- local amplitude profiling
- piecewise coherent energy
prerequisites:
- TRACK-PHASEMISMATCH-001
related_concepts:
- STAT-SUBSPACE-001
- TRACK-EVIDENCE-001
sources:
- PAPER-CANDES-CHIRPLET
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Global phase coherence versus a union of local chirplet subspaces

A fixed allowed path comprises normalized atoms (g₁, …, gₘ) with disjoint time support, each representing an oscillatory linear-frequency segment. Treat the positive-frequency observation (x) as proper-complex white Gaussian noise of unit covariance. Write (z_j=g_j^H x); orthonormality makes these independent (CN(0,1)) variables under the fixed null. Free complex amplitudes on the segments lead to profile log likelihood gain (∑ⱼ |z_j|^2), with Gamma(m,1) null. Candès, Charlton and Helgason derive a best path from regularly connected chirplets and a sum of local projection energies. Their fixed-path real normalized Gaussian statement in §3.1 counts real coordinates; quadrature pairs in this transfer double real degrees of freedom. [§§2–3, Eqs. (3.1)–(3.4)](https://arxiv.org/abs/gr-qc/0604017v1)

If instead one physical complex amplitude multiplies a specified phase and envelope law across segments, set (u=∑ⱼ c_jg_j) with (∑ⱼ |c_j|^2=1). The gain becomes (|c^H z|^2). Complete (c) to a unitary basis: the difference of the two gains is (|(I-cc^H)z|^2), an independent Gamma(m−1,1) null for (m>1). For (m=2, c=(1,1)/√2, z=(a,-a)) the global projection vanishes while the local statistic is (2|a|^2). A physical phase reversal relative to the stipulated template and an instrumental phase reset give the same projection geometry.

The extra freedom can recover a varying phase or envelope and raises the noise degrees of freedom. A path smooth in instantaneous frequency can still admit arbitrary local phases if the score profiles them independently. Overlapping atoms replace the simple sum by (z^H(G^HG)⁺ z) for a fixed free-amplitude linear subspace; an arbitrary coefficient sum then has a weighted null. Searching paths, lengths or a chirp-rate grid adds a further selection layer. Compare ranking at a common event-level operating point after that search.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0604017v1)
