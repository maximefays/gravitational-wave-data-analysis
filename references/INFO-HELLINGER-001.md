---
id: "INFO-HELLINGER-001"
title: "Hellinger affinity for accumulating weak independent evidence"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Use multiplicative overlap to bound testing error without requiring an integrable likelihood ratio squared."
aliases: ["Hellinger distance", "Bhattacharyya coefficient", "affinity", "product measures"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["INFO-RENYI-001", "INFO-LECAM-001"]
sources: ["PAPER-VANERVEN-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Hellinger affinity for accumulating weak independent evidence

For two probability densities with respect to any common dominating measure define \(A=\int\sqrt{pq}\) and choose \(H^2=1-A=\tfrac12\int(\sqrt p-\sqrt q)^2\). The source uses a squared Hellinger distance equal to \(2H^2\) and an L1 variation convention equal to twice the project's TV. The conversion matters in local-information expansions. \(0\le A\le1\); \(A=0\) for mutually singular laws and \(A=1\) only for equal laws. \(D_{1/2}=-2\log A\), and the Bhattacharyya distance is \(-\log A\). These definitions remain meaningful when \(D(P\Vert Q)=\infty\). [van Erven & Harremoës, v2, §I, Eqs. (3)–(7), §III and Theorem 28](https://arxiv.org/abs/1206.2459v2)

Independent products multiply their affinities. For identical observations \(H_n^2=1-(1-H^2)^n\); in the triangular-array case with one-point \(H^2=o(1/n)\), full-data affinity tends to one. To translate this to detection, \(\min(p,q)\le\sqrt{pq}\) gives \(1-A\le\mathrm{TV}\). Cauchy–Schwarz on \(|\sqrt p-\sqrt q|(\sqrt p+\sqrt q)\) gives \(\mathrm{TV}\le\sqrt{1-A^2}\). Thus the minimum equal-prior misclassification probability is between \((1-\sqrt{1-A^2})/2\) and \(A/2\). The lower bound forces chance performance as full-data overlap tends to one. Factorizing affinities over detector baselines requires actual joint independence under *both* hypotheses.

Completing the square between two real Gaussian densities with common covariance and whitened mean separation \(a\) gives \(A=e^{-a^2/8}\). The exponent is \(\rho_{\rm diff}^2/8\) for physical squared matched-filter SNR of the difference waveform. Restricting observations to a fixed linear subspace replaces \(a\) by the projected separation. Squaring a signed matched-filter output can instead make equal and opposite waveforms produce *identical* distributions, moving affinity to one. Computing overlap after denoising with the original Gaussian density would miss that loss. A detectability bound concerns the entire output law and the specified pair of hypotheses.
