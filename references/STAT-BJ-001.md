---
id: "STAT-BJ-001"
title: "Berk–Jones tail-count likelihood scans"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Profile a binomial excess probability at each cut and compare the resulting divergence with a quadratic count score."
aliases: ["Berk–Jones statistic", "one-sided binomial deviance", "empirical likelihood scan"]
prerequisites: ["STAT-HC-001"]
related_concepts: ["STAT-SPARSEBOUND-001", "STAT-INFO-001"]
sources: ["PAPER-DONOHO-JIN-2004"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Berk–Jones tail-count likelihood scans

Under independent continuous uniform null p-values, the count \(C_t\) below a prespecified cut \(t\) is binomial. Consider the simple alternative family that changes this membership probability to \(v>t\). On this reduced experiment, replacing \(v\) by the observed fraction \(b=C_t/n\) maximizes the likelihood when \(b>t\). Thus the positive log GLR is \(n\,d(b\Vert t)\), where
\[
 d(b\Vert t)=b\log(b/t)+(1-b)\log[(1-b)/(1-t)] .
\]
Use zero when \(b\le t\) and define boundary terms by continuity. Between successive order statistics \(b\) is constant and, for \(t<b\), \(\partial_t d=(t-b)/[t(1-t)]<0\). Therefore relevant maxima of an upper-tail-count scan occur at observed p-values, with any imposed range endpoints also checked. Sorting yields a scan in \(O(n\log n)\). The alternative parameter is re-estimated at each cut. The resulting maximum is not itself a likelihood ratio against a single normalized predictive density. [Donoho & Jin, v1, §1.6 and Appendix A.4, Theorem 1.6](https://arxiv.org/abs/math/0410072v1)

For \(b=t+\Delta\) close to an interior \(t\), Taylor expansion gives \(d=\Delta^2/[2t(1-t)]+O_t(\Delta^3)\). Twice the local log GLR then equals the squared higher-criticism contribution to leading order. Expansion is not uniform as \(t\downarrow0\). For fixed \(n\), \(b=1/n\) and \(t\to0\), the likelihood score grows logarithmically in \(1/t\); the squared standardized discrepancy grows as \(1/(nt)\). Ranks ordered identically by the two methods near the center can yield different maximizing cuts near the minimum p-value. Use stable log-ratio evaluation with exact boundary conventions and record any trimming before calibration.

The paper's restricted Berk–Jones statistic attains the same asymptotic detection boundary as higher criticism for its iid rare–weak mixture. Equal asymptotic boundaries imply neither identical finite-sample rankings nor recovery of the latent support. A coherent GW net can generate extremely small single-pixel p-values from one common calibration excursion. Duplicating that pixel multiplies the binomial log GLR if observations are treated as independent, although there is still only one draw. Overlap, detector sharing and learned preprocessing must be reflected in the null calibration for the actual score.
