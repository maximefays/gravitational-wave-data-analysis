---
id: "BAYES-PMEASURE-001"
title: "Bounding evidence carried by a reported p-value"
domain: "bayesian-inference"
status: "literature-synthesis"
summary: "Derive a Bayes-factor floor in a specified family of p-value distributions and distinguish it from posterior odds based on the full detector record."
aliases: ["Sellke–Bayarri–Berger calibration", "p-value to Bayes factor", "point null", "evidence bounds"]
prerequisites: ["BAYES-EVID-001", "STAT-INFO-001"]
related_concepts: ["BAYES-PPC-001", "STAT-TRIALS-001"]
sources: ["PAPER-SELLKE-2001"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Bounding evidence carried by a reported p-value

Suppose the *reported statistic* P is continuous uniform under a specified point null. Under an alternative take the normalized density \(f_1(p)=a p^{a-1}\), \(0<a\le1\). This family favors smaller p-values. Conditional on the value p, a Bayes factor for null against alternative for this reduced observation is \(B_{01}=1/f_1(p)\). The derivative of \(\log f_1\) with respect to a is \(1/a+\log p\), with second derivative \(-1/a^2\). For \(p< e^{-1}\), maximizing over a gives \(a_*=-1/\log p\), so \(B_{01}\ge-e p\log p\). For \(p\ge e^{-1}\), the maximum is at \(a=1\), yielding bound one. A convex mixture of the stated alternatives cannot exceed their pointwise maximum. This elementary project proof covers a restricted explicit family. The paper develops related calibrations with additional assumptions on the alternative behavior of minus log P. [Sellke, Bayarri & Berger, journal pp. 62–66, calibration in Eq. (2) and discussion of alternative classes](https://doi.org/10.1198/000313001300339950)

At p=0.05 the lower bound is approximately 0.407. With equal model prior odds, this yields a lower posterior null probability \(0.407/(1+0.407)\approx0.289\) for this class of p-value experiments. Different prior odds multiply the Bayes factor in the usual direction. This is a lower bound across possible alternative densities, not the Bayes factor of a specific astrophysical population. Selecting a prior after seeing p can attain the pointwise envelope but cannot turn that envelope into a single calibrated predictive density across all p.

The bound fails for arbitrary alternative densities: density concentrated in a narrow interval around a specific reported p can give arbitrarily large \(f_1(p)\) while remaining normalized. If the raw data record contains auxiliary dimensions informative for signal versus glitch, the Bayes factor for those full data need not equal its counterpart for P. A local p-value reported after maximizing a sky scan is generally nonuniform under the experiment that produced the report. Posterior predictive tail probabilities likewise need not be uniform even under the model. Establish the null law, prior odds, data reduction and alternative class before interpreting an evidence calibration. No fixed relationship between a quoted FAR per year and posterior astrophysical probability follows.
