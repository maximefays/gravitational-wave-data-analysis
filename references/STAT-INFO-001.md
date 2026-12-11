---
id: "STAT-INFO-001"
title: "How much detection information survives projection?"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Bound the attainable power and identify sufficient statistics and indistinguishable alternatives before choosing a ranking."
aliases: ["sufficiency", "identifiability", "total variation", "binary testing bound", "Kullback–Leibler divergence", "data-processing inequality", "detection limits"]
prerequisites: ["STAT-GAUSS-001"]
related_concepts: ["STAT-DECISION-001", "LISA-OVERLAP-001", "NET-RANK-001"]
sources: ["PAPER-FAUSS-2021"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# How much detection information survives projection?

For two dominated simple models the Neyman–Pearson likelihood ratio is sufficient for the binary model label. More generally, if \(p_\theta(x)=h(x)g_\theta(T(x))\) for all \(\theta\) with common dominating measure, the conditional data law at fixed \(T\) is parameter-independent. One can average any decision over that conditional law and preserve its entire power function. This factorization also shows why the statistic sufficient for two specified waveforms can discard information about a third. Identifiability asks a different question: do distinct \(\theta\) induce distinct laws even before compression?

**An error bound with units and conditioning fixed.** For one full observation and equal prior odds with unit misclassification cost, minimizing the sum of errors pointwise gives minimum average error \(\tfrac12\int\min(p_0,p_1)=\tfrac12(1-\mathrm{TV})\), where \(\mathrm{TV}=\tfrac12\int |p_1-p_0|\). For *every* randomized test its false-alarm probability \(a\) and power \(b\) satisfy \(b-a\le\mathrm{TV}\). Partitioning at its binary decision and applying the log-sum inequality gives another bound in dimensionless nats,
\[
 b\log(b/a)+(1-b)\log[(1-b)/(1-a)]\le D_{\rm KL}(P_1\|P_0).
\]
For random decisions, adjoin the independent uniform randomizer before partitioning. Conditional Jensen applied to \(u\log u\), with \(u=p_1/p_0\), proves contraction of KL under any summary because its induced ratio is \(E_0[u|T]\). Equality holds if \(u\) is measurable from that summary, subject to finite KL. In the equal-law limit, \(b=a\) for every test. These are finite-experiment limits. For independent observations KL adds. Correlated time-frequency pixels do not generally provide this additive information. [Fauß et al., §§IV–V, binary risk and least-favorable distributions](https://arxiv.org/abs/2105.09836v1)

**A network calculation.** In fixed real whitened Gaussian data of mean zero versus \(s\) and covariance \(I\), mean log LR under signal gives KL \(=\|s\|^2/2\). For a rank-\(r\) orthogonal projection \(P\), restrict to an orthonormal basis of its image. The divergence becomes \(\|Ps\|^2/2\). The lost amount \(\|(I-P)s\|^2/2\) vanishes exactly for signals in the retained space. A proper complex observation with complex covariance \(I\) instead gives \(\|s\|^2\) nats. Strain and PSD must first be converted to the same whitened coefficient convention. In a Gaussian mean family \(Fh\) with fixed covariance, two amplitudes separated by a null vector of \(F\) have identical laws. Their difference has zero KL even with a noiseless rank computation. A prior may select among such amplitudes while the likelihood remains identical along the equivalence class.

The risk identity, binary KL bound and projection loss are independent derivations. A data-dependent projector or covariance estimate is part of the observed experiment. Replacing it by a fixed matrix in the calculation needs an independent conditioning argument.
