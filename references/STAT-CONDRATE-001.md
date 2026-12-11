---
id: "STAT-CONDRATE-001"
title: "Conditioning out a common rate in on/off transient counts"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Use a Poisson sufficient statistic to eliminate the shared nuisance rate exactly and quantify which scale information conditioning sacrifices."
aliases: ["conditional Poisson test", "on/off counts", "exposure ratio", "similar test"]
prerequisites: ["STAT-UMPU-001"]
related_concepts: ["BURST-EXPOSURE-001", "STAT-EXTINDEX-001"]
sources: ["PAPER-FITHIAN-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Conditioning out a common rate in on/off transient counts

For independent event counts \(X\sim\mathrm{Poisson}(\lambda t_1 r)\) and \(Y\sim\mathrm{Poisson}(\lambda t_0)\), the known exposures \(t_0,t_1\) are in seconds, \(\lambda\) is a rate per second and r is a dimensionless relative rate. Conditioning on \(N=X+Y\) gives \(X\mid N\sim\mathrm{Binomial}(N,rt_1/(rt_1+t_0))\). This follows by dividing the joint count likelihood by the Poisson probability of N. The unknown common background rate cancels. Under \(r=1\) and a positive-excess alternative, the binomial tail increases monotonically with X at fixed N. Conditional rejection at level α for every N guarantees the same unconditional bound for every λ. A two-sided unbiased specification instead uses the conditional binomial size and first-moment constraints. The source supplies the general conditional exponential-family argument; the count model here is a project specialization. [Fithian et al., v4, §3.1, Theorem 5](https://arxiv.org/abs/1410.2597v4)

For a one-sided test, conditional size exactly α may require randomization at the boundary, including the uninformative stratum N=0. A nonrandomized inclusive tail is conservative. If N=1 and exposures are equal, observing the single event on-source has null probability one half. Calling it significant based only on "zero off-source events" would ignore the conditioned count and the short exposure. With \(t_0\gg t_1\), the same outcome can carry stronger evidence about relative rates. Conditioning removes absolute-rate information, which can matter when a well-constrained independent calibration for λ exists. An additive astrophysical rate \(s\) in the on-source channel yields a conditional contrast involving \(s/\lambda\); recovering an absolute rate requires additional information or the full joint model.

Events must be independently counted within intervals of known live exposure. Reusing the same foreground event in many time slides, allowing quality-dependent rates in the two intervals, or counting several pixels per instrumental transient generally breaks the product-Poisson law. A mixture over a single shared λ still preserves the conditional binomial identity, but two distinct epoch-specific rates need not. Selecting the on-source interval after examining the counts creates an extra selection event. This exact conditional test concerns a fixed comparison and supplies no correction for reporting only the most significant time window.
