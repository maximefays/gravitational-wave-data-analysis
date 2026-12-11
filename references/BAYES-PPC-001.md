---
id: "BAYES-PPC-001"
title: "Posterior predictive discrepancies and their prior-predictive calibration"
domain: "bayesian-inference"
status: "literature-synthesis"
summary: "Determine which quantity a posterior predictive tail probability averages and why its frequency interpretation generally differs from a fixed-null p-value."
aliases: ["posterior predictive p-value", "posterior predictive check", "convex order", "realized discrepancy"]
prerequisites: ["BAYES-EVID-001"]
related_concepts: ["STAT-SPLITLR-001", "BAYES-PMEASURE-001"]
sources: ["PAPER-RUBINDEL-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Posterior predictive discrepancies and their prior-predictive calibration

Under a proper model \(\theta\sim\pi, X\sim p_\theta\), replicate \(X'\) independently given θ and choose a scalar discrepancy \(D(X,\theta)\) for which larger values mean worse fit. Define \(U=P_\theta[D(X',\theta)\ge D(X,\theta)\mid X,\theta]\) and \(P_B=E[U|X]\). When the conditional discrepancy law is continuous, U is uniform at each θ under repeated data, hence also under the prior predictive joint experiment. Jensen then gives \(E[f(P_B)]\le E[f(U)]\) for every integrable convex f. In particular \(E P_B=1/2\) and \(\operatorname{Var}P_B\le1/12\). The averaging is over both θ and data; conditional-on-one-fixed-instrument-state guarantees require additional evidence. [Rubin-Delanchy & Lawson, v3, §§1–2, Theorem 3 and Corollary 1](https://arxiv.org/abs/1412.3442v3)

Convex-order concentration toward the center does not imply a smaller lower tail at every cutoff. For \(0<a\le1/2\), apply Jensen to \(f(p)=(2a-p)_+\). On \(P_B\le a\), \(f(P_B)\ge a\). Since \(E(2a-U)_+=2a^2\), \(P(P_B\le a)\le2a\). The paper shows this worst-case bound can be achieved in its discrepancy class. Naively interpreting a predictive probability of 0.01 as a uniformly calibrated 1% rejection criterion can therefore overstate the evidence. Ties need an explicit randomizer or their own finite-sample argument. This bound does not imply any posterior probability of an astrophysical hypothesis.

An extreme insensitive check is to fit an unknown Gaussian mean with a broad Gaussian prior and compare the raw observed sample mean to a replicate mean. With a nearly flat prior the posterior predictive mean is nearly the fitted sample mean and the right-tail probability tends to one half, even when the observed location is physically surprising under another model. A discrepancy on residual structure, cross-detector null energy or time-dependent morphology can address a different defect. Specify which parameters and latent effects are redrawn or shared when generating the replicate. In a selected catalog a predictive check for recorded candidates must reproduce selection or condition on it. Finite posterior sampling error is a separate uncertainty, especially for rare replicate tails.

## Analysis workflows

- [Infer compact-binary source parameters for a candidate](methodology/PE-EVENT.md)
