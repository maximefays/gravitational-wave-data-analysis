---
id: INV-COMPLETE-001
title: What missing rows or disconnected observations imply for low-rank completion
domain: cross-disciplinary
status: source-reviewed
summary: Check whether the acquisition mask permits identifying unobserved matrix
  entries before interpreting a completed detector record.
aliases:
- matrix completion
- mask graph
- incoherence
- missing detector rows
prerequisites:
- INV-FACTORS-001
related_concepts:
- INV-NUCLEAR-CERT-001
- TF-ERASURE-001
sources:
- PAPER-CANDES-RECHT-COMPLETE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# What missing rows or disconnected observations imply for low-rank completion

For an \(n_1\times n_2\) matrix \(M\), the observed entries are \(P_\Omega M\). In the rank-one real model \(M=uv^T\), a nonzero entry gives a product \(u_i v_j\). Make a bipartite graph with one vertex per row and column and one edge per observation. If all row and column factors are nonzero and the graph is connected, fixing one factor's arbitrary overall scale determines factors along paths and therefore every matrix entry, assuming exact consistent data. When the graph has components, independently rescaling \(u\) in one component by \(a\ne0\) and \(v\) there by \(1/a\) preserves the observations while changing cross-component entries. An entirely unobserved detector row has exactly such a free amplitude. This graph argument is an independent rank-one specialization of the sampling identifiability problem in the paper. [Candès and Recht, §§1.1–1.4](https://arxiv.org/abs/0805.4471v1)

Zero factors and noisy products complicate propagation. A narrow bridge edge with very small magnitude carries little relative precision even when the ideal graph is connected. For higher rank, mere graph connectivity is insufficient. The source controls coherence of an \(r\)-dimensional singular space \(U\) via \(\mu(U)=(n_1/r)\max_i\|P_Ue_i\|^2\); a coordinate-localized singular vector can make an unobserved entry essential. Incoherence and random entry sampling are concrete assumptions in the source recovery theorem. A mask created by scheduled detector downtime, data-quality vetoes or low-SNR pixel selection instead has spatial or signal-dependent structure.

Rank by itself cannot justify constructing an extra independent network channel. A completed entry is a function of existing data and priors. For example, diagonal entries \(M_{11}=M_{22}=1\) with all off-diagonals unobserved allow rank-one completions with \(M_{12}=a,M_{21}=1/a\) for every nonzero \(a\). A convex objective might prefer some of these, but the measured likelihood alone leaves them indistinguishable. To use completion in a coherent search, state whether the score uses original measured coordinates, uncertainty on missing entries, or a latent likelihood with the sampling mask. Recounting imputed coordinates as fresh Gaussian detector observations would increase nominal exposure without adding independent data.

[Inspected source edition](https://arxiv.org/abs/0805.4471v1)
