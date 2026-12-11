---
id: "BAYES-ONSOURCE-001"
title: "Using an on-source noise posterior in a burst Bayes factor"
domain: "bayesian-inference"
status: "analytically reviewed"
summary: "An exact conditional expectation identity specifies which model supplies spectral weights and when a plug-in spectrum changes evidence."
aliases: ["joint spectral marginalization", "Whittle determinant", "on-source PSD"]
prerequisites: ["STAT-GAUSS-001", "BAYES-INTNUIS-001"]
related_concepts: ["BAYES-SPECTRALLINES-001", "BAYES-COVPRED-001"]
sources: ["PAPER-CHATZIIOANNOU-PSD", "PAPER-LITTENBERG-BAYESLINE"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Using an on-source noise posterior in a burst Bayes factor

For an interior Fourier coefficient of a real strain record with time-scaled transform d̃, suppose the residual r=d̃−h̃ obeys a proper complex Gaussian with variance C=T S(f)/2. Its density relative to the real and imaginary components is exp(−|r|²/C)/(π C). Each quadrature has variance C/2. For conditionally independent bins, keeping the data fixed while S varies adds −Σ log Cᵢ as well as −Σ |rᵢ|²/Cᵢ to log likelihood, up to fixed constants. A finite taper or very sharp lines may violate diagonal covariance; a full covariance uses −log det C. Endpoints of the real transform require their own real-valued normalization. [Chatziioannou et al., §II](https://arxiv.org/abs/1907.06540)

Let η determine this spectrum and let Z_M(η) integrate signal or glitch parameters at fixed η. If S and G share the same proper spectral prior π(η), define the on-source posterior under G by w_G(η)=π(η)Z_G(η)/∫πZ_G. Then Z_S/Z_G=∫w_G(η)[Z_S(η)/Z_G(η)]dη by direct cancellation on the common support. This justifies one specific reuse of an on-source posterior. Averaging the numerator likelihood against w_G and dividing by an independently computed evidence would reuse the datum. The plug-in ratio at a posterior median need not equal this expectation. Distinct spectral priors require an additional prior-density ratio and absolute continuity. Independently obtained off-source posterior information can instead specify a predictive prior for the new segment under an explicit stationarity/transfer assumption.

For a single bin with observed |r|²=q>0, ∂log p/∂C=−1/C+q/C² changes sign at C=q. Dropping the determinant makes the score strictly increasing in C and misrepresents this inference. The version-specific discrepancy concerns Eq. (6) in the BayesLine preprint. Dwell fractions, evidence values and candidate false-alarm probabilities answer different questions even with exact integration. [Littenberg & Cornish, arXiv v1, §IV.C](https://arxiv.org/abs/1410.3852v1)

## Analysis workflows

- [Infer compact-binary source parameters for a candidate](methodology/PE-EVENT.md)
