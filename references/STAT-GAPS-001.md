---
id: "STAT-GAPS-001"
title: "Estimating extremal clustering from interexceedance gaps"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Infer within-cluster and between-cluster time scales from the scaled gap law, and diagnose the threshold and run parameter used to decluster."
aliases: ["intervals estimator", "Ferro–Segers", "K-gaps", "threshold declustering"]
prerequisites: ["STAT-EXTINDEX-001"]
related_concepts: ["STAT-EXTREME-001"]
sources: ["PAPER-FERRO-SEGERS-2003", "PAPER-SUVEGES-2010"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Estimating extremal clustering from interexceedance gaps

Let \(T\) be the number of regular sampling intervals from an exceedance to the next exceedance, conditional on an exceedance at the origin. Write \(p=\Pr(X>u)\). For independent trials \(P(T>t)=(1-p)^{\lfloor t\rfloor}\), so \(pT\) approaches a unit exponential as \(p\downarrow0\). Under stationarity, a positive extremal index and the separated-block mixing condition of Ferro and Segers, the limit has mass \(1-\theta\) at zero and, with probability \(\theta\), an exponential draw of rate \(\theta\). Tiny normalized gaps identify multiple exceedances in one cluster. For \(t>0\), the limiting tail is \(\theta e^{-\theta t}\). Integrating it gives first and second moments of the *limit* of 1 and \(2/\theta\). Deriving convergence of empirical moments requires further conditions. [Ferro & Segers, §2 Theorem 1 and §3 Eqs. (1)–(5)](https://doi.org/10.1111/1467-9868.00401)

For successive observed exceedances at indices \(s_i\), use \(T_i=s_{i+1}-s_i\). If at least one gap exceeds two, their lattice-adjusted intervals estimate is
\[
 \widehat\theta=\min\!\left(1,\frac{2\,[\sum_i(T_i-1)]^2}{m\sum_i(T_i-1)(T_i-2)}\right),
\]
where \(m\) counts observed gaps. Otherwise, when \(m>0\), replace the fraction by \(2(\sum_i T_i)^2/(m\sum_i T_i^2)\). With fewer than two exceedances there are no observed gaps. Subtracting one gives zero contribution from immediately adjacent exceedances. Uncertainties depend on how often complete clusters are observed. Treating every zero-like gap as an independent cluster overstates the information.

**Choosing a gap model.** For a run parameter \(K\ge0\), define \(S_i=(T_i-K)_+\) in sample intervals. A working likelihood for scaled gaps \(pS_i\) uses mass \(1-\theta\) for each zero and density \(\theta^2\exp(-\theta pS_i)\) for positive gaps. The two factors of \(\theta\) in this density come from the positive mixture weight and the exponential density. Choosing \(K\) too large can merge independent arrivals. A poor threshold can mix changing noise regimes or include many non-tail observations. Süveges and Davison compare the expected curvature and score variance of this working likelihood to detect misspecification. Interpret the test in the joint threshold/run-parameter model and report sensitivity across viable choices. Preserve segment boundaries in living time and avoid manufacturing a short gap across detector downtime. No independence of adjacent finite-threshold gaps follows just from their one-gap limiting law. [Süveges & Davison, v1, §§2–3](https://arxiv.org/abs/1010.1357v1)
