---
id: BURST-PERCOLATION-001
title: Noise component counts from site occupation and lattice perimeter
domain: burst-searches
status: source-reviewed
summary: Use site percolation to calculate the mean density of finite clusters under
  independent thresholded pixels.
aliases:
- lattice animal
- site occupation
- component count
- site perimeter
prerequisites:
- BURST-POWER-001
related_concepts:
- BURST-HYSTERESIS-001
- TF-GRAM-LAW-001
sources:
- PAPER-SYLVESTRE-TFCLUSTERS
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Noise component counts from site occupation and lattice perimeter

Take an infinite square grid of independent black/white sites with black probability p and four-neighbour connectivity. One occurrence of a particular connected shape with S black sites and R *distinct exterior neighbour sites* has probability pˢ(1−p)ᴿ. It takes only one white value to isolate a common exterior site even if it shares two edges with the shape. Choose a deterministic anchor, for example the lexicographically first cell, and count distinct embedded shapes of size S and site perimeter R per anchor as g(S,R). Then the expected number of size-S clusters per site is n(S)=pˢ∑ᵣg(S,R)(1−p)ᴿ. The chance a given site belongs to such a cluster is S n(S), by translation invariance. [Sylvestre, Eqs. (32)–(34)](https://arxiv.org/abs/gr-qc/0210043v1)

For S=1 the mean density is p(1−p)⁴. For S=2 there are two oriented dimers per anchor and each has six exterior neighbours, giving 2p²(1−p)⁶. A finite rectangular map needs separate interior and boundary terms, or an explicit wrapping convention. A rate of candidate clusters requires map area and duration, while a probability of at least one requires the joint occurrence law. Overlapping exclusion neighbourhoods already induce dependent occurrences for iid site marks.

Whitened coefficients on overlapping windows may have a common marginal exceedance p and strongly correlated marks. Under perfect duplication marks rise together and no pˢ factor is justified; the failure persists even when each one-point power is exactly exponential. Changing to eight connectivity or merging clusters over a gap changes both eligible shapes and their exterior. A conditional line-veto mask also changes the lattice. Preserve the actual tile, adjacency and mask rules before using an analytic combinatorial rate.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0210043v1)
