---
id: "INFO-CHERNOFF-001"
title: "Optimal exponential error decay and the tilted experiment"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Derive an iid binary testing exponent and distinguish it from finite-experiment power or an asymmetric fixed-size limit."
aliases: ["Chernoff information", "tilted distribution", "Bayes error exponent", "Bhattacharyya bound"]
prerequisites: ["INFO-RENYI-001"]
related_concepts: ["INFO-HELLINGER-001", "STAT-INFO-001"]
sources: ["PAPER-VANERVEN-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Optimal exponential error decay and the tilted experiment

For two simple laws and fixed positive priors, define \(Z(s)=\int p^s q^{1-s}\), \(0\le s\le1\). For independent replicas the minimal average decision error is the integral of the lesser weighted product density. Since \(\min(x,y)\le x^s y^{1-s}\) for \(x,y\ge0\), it is bounded by \(\pi_P^s\pi_Q^{1-s}Z(s)^n\). Minimizing gives exponent \(C=-\log\inf_s Z(s)=\sup_s(1-s)D_s(P\Vert Q)\). In the ordinary iid simple-hypothesis setting the asymptotic optimal Bayes error exponent equals C under the corresponding Chernoff theorem. The elementary moment bound is only the achievability side; it does not prove a matching lower bound. [van Erven & Harremoës, v2, §IV.A, Theorems 30–32](https://arxiv.org/abs/1206.2459v2)

If the optimizer is interior and the required log moments exist, the normalized tilted density \(r_s=p^sq^{1-s}/Z(s)\) satisfies \(d\log Z/ds=E_{r_s}\log(p/q)\). At the minimizer the mean log LR vanishes. Direct substitution yields \(D(r_s\Vert p)=D(r_s\Vert q)=-\log Z(s)\) there. This intermediate distribution describes noise or signal realizations close to the decision boundary on the exponential scale. The choice \(s=1/2\) yields an always available Bhattacharyya bound and is optimal for equal-covariance Gaussian means by symmetry. Then \(C=a^2/8\) per independent real observation at whitened separation \(a\). The exact equal-prior one-observation error is \(\Phi(-a/2)\); replacing it by \(e^{-C}\) omits finite-sample behavior and prefactors.

A search over a waveform *family* lacks a single pair of densities until priors, least-favorable alternatives or conditioning choices are specified. Repeating an event with independently redrawn latent morphology gives the product of the mixture densities. Repeating observations of the *same* unknown morphology gives a mixture of conditional products. Since these are different integrals, their exponents may differ. Single-event FAR and power at a target false-alarm budget are separate decision criteria. A nonzero Chernoff information for two simulated populations says little about an unmodeled coherent disturbance with essentially the same distribution as the astrophysical population.
