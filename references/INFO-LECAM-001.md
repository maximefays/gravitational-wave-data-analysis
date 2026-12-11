---
id: "INFO-LECAM-001"
title: "Two-point and mixture lower bounds for reconstruction"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Turn estimation loss into binary testing risk and construct a separated parameter pair or pair of priors that is difficult to distinguish."
aliases: ["Le Cam two-point method", "method of two fuzzy hypotheses", "minimax estimation", "indistinguishable parameters"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["INFO-FANO-001", "INFO-ASSOUAD-001", "NET-RANK-001"]
sources: ["PAPER-YU-1997"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Two-point and mixture lower bounds for reconstruction

Consider a fixed experiment \(X\sim P_\theta\), a target \(g(\theta)\) in a metric space and risk \(E_\theta d(\widehat g,g(\theta))\). Pick two physically allowed targets \(g_0,g_1\) at distance \(D\), with data laws \(P_0,P_1\). Under a common dominating measure, integrate over their pointwise minimum density. The triangle inequality gives \(d(\widehat g,g_0)+d(\widehat g,g_1)\ge D\) for every estimate. Therefore
\[
 \inf_{\widehat g}\sup_{\theta} E_\theta d(\widehat g,g(\theta))
 \ge \tfrac{D}{2}(1-\operatorname{TV}(P_0,P_1)).
\]
The supremum covers at least these two parameter values and dominates their equal-weight mean risk. The separation carries target units; affinity \(1-\mathrm{TV}=\int\min(p_0,p_1)\) has no units. A parallel argument with squared norm uses \(\|u-g_0\|^2+\|u-g_1\|^2\ge D^2/2\), giving factor \(D^2/4\) in place of \(D/2\). These direct constants depend on the chosen loss. [Yu, §29.2, Lemma 1 and remarks, printed pp. 424–425](https://doi.org/10.1007/978-1-4612-1880-7_29)

For two *sets* of alternatives, put a prior on each set and average their data laws. The worst-case risk exceeds the resulting average. With both targets fixed on their respective sets, the same affinity proof applies to the two mixtures. For varying targets separated across sets, compare distances to the two target sets and use a valid triangle or testing reduction. Mixtures can be harder to separate than paired elements due to unknown phase, sign or morphology. The mixing distribution must represent actual admissible parameters. Mixing each detector independently can invent a signal population forbidden by network coherence.

In real whitened \(N(Ah,I)\) data, the total variation for two means separated by whitened norm \(s\) is \(2\Phi(s/2)-1\), from the probability difference at the midpoint hyperplane. For a right singular direction with singular value \(\sigma\) and parameter separation \(D\), \(s=\sigma D\) in matching units. Risk is at least \(D\Phi(-\sigma D/2)\) in Euclidean parameter distance. At \(\sigma=0\) the laws coincide and no estimator resolves the two targets; if the allowed amplitude interval is unbounded, the minimax absolute risk along this null axis is unbounded. A sharp bound over a bounded interval can coexist with excellent detection of an orthogonal well-measured component. This is a finite-observation limit and needs neither an unbiased estimator nor a differentiable parameter model.
