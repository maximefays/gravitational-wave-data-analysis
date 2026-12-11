---
id: "STAT-SCHEFFE-001"
title: "A bounded-indicator test for robust two-point separation"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Convert density separation into a robust binomial contrast and identify the gap between a sufficient power condition and an exact impossibility threshold."
aliases: ["Scheffé test", "Yatracos set", "contaminated two-point testing", "bounded indicator"]
prerequisites: ["STAT-CONTAMMOD-001"]
related_concepts: ["STAT-MINIMAX-001", "STAT-HC-001"]
sources: ["PAPER-CHEN-GAO-2016"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# A bounded-indicator test for robust two-point separation

For simple clean densities \(p_0,p_1\) choose \(A=\{p_1>p_0\}\), so \(P_1(A)-P_0(A)=d=\mathrm{TV}(P_1,P_0)\). Observe n independent contaminated units. Compare \(C/n=n^{-1}\sum_i1[X_i\in A]\) to the midpoint of the two clean probabilities. Each unit contributes only zero or one, limiting leverage from an extreme location in the measurement space. For \(P=(1-\epsilon)P_j+\epsilon H\), the population event probability differs from \(P_j(A)\) by at most ε. Hence a mistake at either hypothesis entails a deviation of at least \(d/2-\epsilon\) from the respective contaminated mean if \(d>2\epsilon\). A one-sided Hoeffding bound gives error at most \(\exp[-2n(d/2-\epsilon)^2]\) per side. The source gives its two-sided-sum bound with a looser prefactor. [Chen, Gao & Ren, v2, §2 Eqs. (5)–(6), Theorem 2.1](https://arxiv.org/abs/1511.04144v2)

The clean midpoint rule does not need ε as input. If ε is known and identical under both hypotheses, the sharp ranges of the contaminated event probability are \([(1-\epsilon)p_j,(1-\epsilon)p_j+\epsilon]\), where \(p_j=P_j(A)\). They separate when \((1-\epsilon)d>\epsilon\). A midpoint of the *interval gap*, rather than the two clean probabilities, can use this extra knowledge. The exact geometric threshold for neighborhood intersection is therefore different from the sufficient \(d>2\epsilon\) reported for the clean midpoint rule. This distinction prevents interpreting a convenient power guarantee as a fundamental impossibility boundary.

In real fixed-template strain coordinates, equal-covariance Gaussian means give A as a half-space perpendicular to the whitened separation. Binary voting protects against a huge single residual at the cost of discarding how far each sample lies into the signal region. Coherent time samples with a predictable sign flip might first be aligned under a known waveform; data-selected alignment changes the distribution of C. Direction estimated from contaminated training data is also random. Calibrate or condition on such training, and supply actual independent analysis units. A distribution-free concentration bound from n independent units does not apply to a single prolonged instrumental disturbance occupying n overlapping windows.
