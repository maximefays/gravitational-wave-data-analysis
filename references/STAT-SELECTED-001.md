---
id: "STAT-SELECTED-001"
title: "Selective likelihood after a candidate or model is chosen"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Condition on the reporting event and retain information among its possible outcomes to estimate a selected signal parameter."
aliases: ["post-selection inference", "selective likelihood", "data carving", "truncated Gaussian pivot"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["STAT-UMPU-001", "STAT-TRIALS-001"]
sources: ["PAPER-FITHIAN-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Selective likelihood after a candidate or model is chosen

For an event \(A\) defined by a known selection algorithm, density conditional on selection is \(p_\theta(y)1_A(y)/P_\theta(A)\). The normalization depends on the parameter. Differentiating gives the selected score \(U_\theta(y)-E_\theta[U_\theta(Y)\mid A]\) under regularity. Holding a fixed candidate label after seeing data without adjusting the likelihood ignores this centering. If the original model is exponential with statistic T, truncating its base measure to A preserves the exponential family, with a different cumulant function and conditional information. [Fithian, Sun & Taylor, v4, §§2–3, Corollary 6](https://arxiv.org/abs/1410.2597v4)

Take \(Y\sim N(\mu,1)\) and report a candidate only if \(Y>c\). For \(y>c\) the conditional right-tail p-value under \(\mu=0\) is \(\bar\Phi(y)/\bar\Phi(c)\), uniform on (0,1) among selected null observations. Under \(\mu\), put \(z=c-\mu\), \(\lambda=\varphi(z)/\bar\Phi(z)\). The selected score is \(y-\mu-\lambda\); its information is \(1+z\lambda-\lambda^2\), using the truncated normal mean and variance. Since \(E_\mu[Y\mid Y>c]=\mu+\lambda\), the raw selected amplitude estimate is biased upward. As c increases a rare selection may occur in an increasingly narrow range above the cut, leaving little amplitude information among selected measurements.

With two independent subrecords, using the first to select and the second alone to fit discards any residual information in the first conditional on the selection event. Data carving uses the conditional law of both. If the complete first subrecord is conditioned on, it has no residual randomness to exploit. Carving requires a tractable and accurate description of selection, including vetoes, clustering, any maximization, and noise-estimation decisions. Conditional error for a selected hypothesis, global false-alarm probability before selection and a population likelihood conditioned on detection are three distinct quantities. A false-alarm threshold used to publish the catalog does not by itself supply a valid confidence interval for the fitted amplitude of its loudest candidate.
