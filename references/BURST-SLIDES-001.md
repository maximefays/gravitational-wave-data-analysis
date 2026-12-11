---
id: "BURST-SLIDES-001"
title: "Time-slide background variance from reused single-site triggers"
domain: "burst-searches"
status: "analytically reviewed"
summary: "Distinguish additional shifted coincidences from independent noise exposure, and derive the variance floor in a fixed-bin model."
aliases: ["time slides", "coincidence background", "variance saturation"]
prerequisites: ["STAT-TRIALS-001"]
related_concepts: ["BURST-EXPOSURE-001", "STAT-EXTREME-001"]
sources: ["PAPER-WAS-2010"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Time-slide background variance from reused single-site triggers

In \(N\) equal bins use independent Bernoulli occupancy indicators \(X_i,Y_j\) with probabilities \(p,q\), independent across sites and time. For a circular shift \(k\), coincidences count \(C_k=\sum_i X_iY_{i+k}\), indices modulo \(N\). Every shift has mean \(Npq\), variance \(Npq(1-pq)\). Distinct shifts share \(X\)'s and \(Y\)'s, though they never share a pair: terms sharing \(X\) have covariance \(p(1-p)q^2\), terms sharing \(Y\) have covariance \(p^2q(1-q)\). There are \(N\) terms of each kind per ordered shift pair. For the mean of \(R\le N\) distinct shifts,
\[
\operatorname{Var}(\bar C)=Npq\left[\frac{(1-p)(1-q)}{R}+p+q-2pq\right].
\]
This is the ensemble variance over new trigger streams, holding the set of offsets fixed. With all \(N\) shifts the measured estimator equals \((\sum_iX_i)(\sum_jY_j)/N\) exactly. It still fluctuates as the single-site trigger counts fluctuate between data sets. New shifts of fixed data eventually exhaust all pairs. Treating every shift as new exposure omits this source of uncertainty. For rare occupancies the crossover occurs near \(R(p+q)\sim1\). At \(R=1\) the expression recovers the single-slide binomial variance.

Divide counts by live time \(N\Delta t\) to obtain rates, and variances by its square. An operational coincidence window, clustering rule or trial factor for a ranking threshold changes the occupancy model. Correlated disturbances can be present at zero lag and absent at large lags; then even the expected shifted count need not describe the on-source background. Nonstationary rates are another source of bias: the zero-lag mean depends on \(\sum_i p_i q_i\) while the mean over all offsets depends on the product of the time averages. Splitting data into homogeneous states can address this at the cost of fewer unique pairs. The cited expression supports a variance calculation for fixed finite shifts. Rare-event upper limits in actual searches need a model for the trigger generation and selection, including correlations among shifts. [Wąs et al., v2, Sec. 3, Eqs. (6)–(9) and Appendix A](https://arxiv.org/pdf/0906.2120v2)

## Analysis workflows

- [Review a third-generation detector sensitivity claim](methodology/3G-MOCK-CHALLENGE.md)
- [Designing and reviewing an all-sky long-duration burst search](methodology/BURST-LONG.md)
- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
- [Evaluating a learned gravitational-wave event search at a calibrated false-alarm rate](methodology/ML-SEARCH.md)
- [Report candidates, sensitivity and upper limits in a gravitational-wave analysis](methodology/REPORTING.md)
- [Calibrating zero-lag candidates with time-shifted backgrounds](methodology/SIGNIFICANCE-SLIDES.md)
- [Choosing between a fixed FAR, a loudest event and a background percentile](methodology/SIGNIFICANCE-THRESHOLDS.md)
