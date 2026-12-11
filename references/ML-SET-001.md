---
id: ML-SET-001
title: Permutation symmetry and latent dimension for a varying detector set
domain: machine-learning
status: analytically-checked
summary: Distinguish a valid symmetry of instrument records from a pooling operation
  that discards network geometry.
aliases:
- Deep Sets
- sum pooling
- cardinality
- permutation-invariant networks
prerequisites:
- ML-ATTENTION-001
related_concepts:
- ML-ATTENTION-001
- NET-PROJ-001
sources:
- PAPER-WAGSTAFF-SETS
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Permutation symmetry and latent dimension for a varying detector set

Represent an unordered multiset of M instrument records by z=Σ φ(x_i) and report ρ(z). Simultaneously permuting complete records leaves z unchanged. Each record must therefore carry its site geometry, time, sensitivity and any features needed to distinguish the measurement laws. Permuting strain values while leaving detector tensors attached to fixed positions is a different transformation. A coherent likelihood usually changes under that operation.

For fixed-cardinality scalar inputs, the first M power sums determine the elementary symmetric polynomials by Newton's identities, and hence the multiset as the roots of a monic polynomial. On a compact domain this provides a continuous invariant encoding through M real coordinates with a continuous inverse on the sorted quotient. Theorem 13 of the paper shows that when the pooled latent dimension N<M there exist continuous permutation-invariant functions without a continuous sum-decomposition via N coordinates. This is a worst-case representation result. A specific scientific statistic, such as a sum of independent single-detector log likelihood ratios, may need only one coordinate. With variable cardinality add an explicit count channel or state a padding convention, particularly when zero is a possible physical value.

A two-sensor example exposes a failure that extra pooling capacity alone cannot repair. Sensor responses are 1 and 2, the noise variances equal, and the known common positive signal amplitude is a. The log ratio for observations (x₁,x₂) equals a(x₁+2x₂)−5a²/2. Swapping the two measurements while retaining instrument identities changes this ratio unless x₁=x₂. An encoder seeing just the multiset of two strain values assigns both observations the same summary. Encoding pairs (response, strain) before pooling allows the needed weighted sum. A missing detector changes exposure and rank as well as cardinality; report the active subnetwork when calibrating a pooled score.

**Evidence.** Manuscript §§3.2–3.3, Theorems 12–13 and §4 on approximation. The unequal-response example and power-sum construction are analytic. [Inspected manuscript](https://arxiv.org/abs/2107.01959v1)
