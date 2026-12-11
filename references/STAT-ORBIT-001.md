---
id: "STAT-ORBIT-001"
title: "Exact group-orbit tests and random transformations"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Use invariance under the entire null transformation group to justify a conditional rank and distinguish finite resampling resolution from detector livetime."
aliases: ["permutation tests", "group invariance", "orbit conditioning", "random sign flips", "randomization test"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["STAT-TRIALS-001", "STAT-SELECTED-001"]
sources: ["PAPER-HEMERIK-2017"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Exact group-orbit tests and random transformations

Let a finite group G act measurably on the full observation X. Under null invariance in law under every group element, conditional on its finite orbit X is uniform on distinct orbit points under ordinary regular conditional laws. Stabilizers can map several g to one point, but multiplicities are equal by the group action. The rank fraction \(p(X)=|G|^{-1}\sum_g1[T(gX)\ge T(X)]\) is conditionally superuniform. Ties introduce conservatism unless randomized. In a weaker version it suffices to assume the requisite joint invariance of the orbit statistics. This permits testing an arbitrary predetermined statistic: the reported sky/track search can be embedded inside T as long as it is recomputed consistently for each transformation. [Hemerik & Goeman, v3, §§2–3, Theorems 1–2](https://arxiv.org/abs/1411.7565v3)

When drawing m independent uniformly random transformations with replacement and including the identity as an additional reference, use \([1+\sum_{j=1}^m1(T(g_jX)\ge T(X))]/(m+1)\) under the stated group assumptions. Membership in the same full orbit and uniform draws enable the conditional rank argument. Zero exceedances gives p at least \(1/(m+1)\). The group theorem also handles specified sampling without replacement; arbitrary deterministic subsets or unequal non-group weighting can lose the level guarantee.

**Network translations.** Independent circular time shifts of each detector form a finite group on a periodic record. They preserve a null only if the joint noise law is invariant under those shifts and any mask, edge treatments and state labels transform consistently. A single correlated instrumental field can falsify invariance: if two channels equal the same iid series, zero lag has perfect sample correlation almost surely but sliding only one channel usually destroys it. Uniform single-channel marginals do not restore the symmetry. Similarly, changing signs of individual coefficients requires symmetry of the joint conditional law, not just symmetry of each marginal. An exact finite-orbit p-value is conditional evidence for this group-null experiment. It does not determine the exposure or the per-year astrophysical-event background, and an arbitrarily large count of reused slides cannot increase the number of independent observing epochs.
