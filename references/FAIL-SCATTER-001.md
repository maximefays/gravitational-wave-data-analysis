---
id: FAIL-SCATTER-001
title: Repeated glitches in one direction defeat a radial shape estimator
summary: Downweighting large radii leaves angular contamination in every sample that points along the same network vector.
sources: [PAPER-OLLILA-TYLER-2014]
related_concepts: [PROB-SCATTER-001, STAT-KELLY-001]
---

Consider independent snapshots in two network channels, with the center specified as zero and each nonzero sample normalized to unit norm. Suppose more than half of all snapshots lie on a particular complex line. Even at identical radii, these samples violate the necessary angular-balance condition for a positive-definite unregularized Tyler solution.

To see the obstruction, suppose a solution exists and whiten all snapshots with that shape. Its estimating equation gives \(I=(2/K)\sum_j u_j u_j^H\), with unit directions \(u_j\). Evaluate it in the unit direction of the transformed contaminated line. The left side is one, while each of the \(m>K/2\) collinear vectors contributes \(2/K\) to the right before counting any other vector. This contradiction survives any nonzero rescaling of individual samples. A permanently active, phase-coherent instrumental line could create a less extreme version of the same angular concentration.

Inspect directional occupancy across independent epochs and the condition number during iteration. Removing the contaminated interval or adding a prespecified positive-definite target can restore a stable fit, at the cost of less training support or metric-dependent bias. Calibrate a downstream decision with the replacement procedure. Greater radial clipping alone cannot disperse a point mass in direction. The inequality is an independent counterexample under the paper's complex scatter model. [Ollila & Tyler, §§III–V, Eqs. (7), (10) and subspace conditions](https://arxiv.org/abs/1405.2528v3)
