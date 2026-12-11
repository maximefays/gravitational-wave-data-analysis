---
id: "STAT-HC-001"
title: "Higher criticism for a weak aggregate departure"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Detect an excess of modest one-sided significances by standardizing tail counts across thresholds."
aliases: ["higher criticism", "standardized empirical process", "global null", "rare weak mixtures"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["STAT-SPARSEBOUND-001", "STAT-BJ-001", "STAT-FDR-001"]
sources: ["PAPER-DONOHO-JIN-2004"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Higher criticism for a weak aggregate departure

At a fixed search design take independent continuous \(p_i\) uniformly distributed on \([0,1]\) under the joint null. For a fixed cut \(t\), \(C_t=\sum_i 1[p_i\le t]\) has null mean \(nt\) and variance \(nt(1-t)\). Higher criticism searches for unexpectedly many small values through a standardized discrepancy. A common ordered version is
\[
 H_n=\max_{1\le i\le \lfloor\alpha_0 n\rfloor}
 \frac{\sqrt n\,(i/n-p_{(i)})}{\sqrt{p_{(i)}(1-p_{(i)})}} ,
\]
where \(0<\alpha_0<1\) fixes the upper index fraction and the \(p_{(i)}\) are sorted. Restricting the smallest allowed \(p\) or changing the range changes the finite-sample statistic. Maximization costs \(O(n\log n)\) with sorting. Under the null, threshold counts are strongly dependent even for independent observations: \(\operatorname{Cov}(C_s,C_t)=n[\min(s,t)-st]\). The supremum therefore needs a joint null law. For the source's statistic \(H_n/\sqrt{2\log\log n}\to1\) in probability under the iid null. This slow first-order result alone supplies no finite-sample significance threshold. [Donoho & Jin, v1, §1.1–1.2, Theorems 1.1–1.2 and §3](https://arxiv.org/abs/math/0410072v1)

**Why several thresholds matter.** If the alternative changes the p-value CDF from \(t\) to \(t+\Delta_t\), the expected standardized excess at fixed \(t\) is \(\sqrt n\Delta_t/\sqrt{t(1-t)}\). A handful of extreme observations may dominate at tiny \(t\); a larger number of moderately ranked observations may dominate at a less severe cut. Neither the maximizing cut nor a significant global score proves that each counted coordinate contains signal. Local discoveries require a separate selection and error-control problem.

For overlapping spectrogram atoms, even individually exact null p-values cannot restore independence. In the extreme case \(p_i=U\) for all \(i\), \(C_t=n1[U\le t]\) has variance \(n^2t(1-t)\). Applying the iid standardizer exaggerates fluctuations by \(\sqrt n\). At a finite search threshold, calibrate the actual joint map after whitening and after any sky or duration optimization. A signal in spectrogram *power* can yield valid p-values, but its induced p-value distribution need not match the sparse normal *location* model used for the published optimality boundary. The covariance identity, duplicated-pixel counterexample and CDF-shift calculation follow directly from the indicators.
