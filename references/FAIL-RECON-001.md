---
id: FAIL-RECON-001
title: An almost invisible polarization destabilizes reconstruction
summary: Weak singular responses amplify polarization uncertainty even when the network-space fitted signal remains bounded.
sources: [PAPER-CHATTERJI-2006]
related_concepts: [NET-RECON-001, NET-RANK-001]
---

For \(A=\mathrm{diag}(1,\epsilon)\), unit noise in the second coordinate becomes polarization amplitude \(1/\epsilon\) and variance \(1/\epsilon^2\). The fitted noise power remains ordinary. Gram-matrix inversion adds another hazard because its condition number is \(1/\epsilon^2\) rather than \(1/\epsilon\). Inspect singular values and the polarization covariance, then test in-span injection recovery at varying amplitude. IMPL-NET-001 verifies the \(\epsilon=10^{-6}\) limit and attenuation by one half for a ridge parameter equal to \(\epsilon\). Truncation or shrinkage reduces noise at the cost of discarding or suppressing genuine weak-axis signals. Report the retained directions and distortion. [Chatterji et al., Apps. A and B](https://arxiv.org/abs/gr-qc/0605002v2)
