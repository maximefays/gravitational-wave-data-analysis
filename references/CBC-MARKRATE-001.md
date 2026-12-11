---
id: "CBC-MARKRATE-001"
title: "Foreground–background point-process rates from ranked candidates"
domain: "compact-binaries"
status: "analytically reviewed"
summary: "Convert a distribution of selected candidate scores into signal and background count inference while retaining the distinction between event odds and a noise tail."
aliases: ["astrophysical probability", "marked Poisson mixture", "foreground count"]
prerequisites: ["CBC-SUBSETRANK-001", "BAYES-SELECT-001"]
related_concepts: ["BURST-EXPOSURE-001"]
sources: ["PAPER-CANNON-2015-RANK"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Foreground–background point-process rates from ranked candidates

Given an explicit analysis interval and score selection, model foreground and background trigger populations as independent Poisson processes. Let \(\mu_s,\mu_b\) be expected **selected counts**, \(f_s(x),f_b(x)\) normalized mark densities on the retained score region. Superposition gives intensity \(\lambda(x)=\mu_sf_s(x)+\mu_b f_b(x)\). For observed marks \(x_i\) the joint likelihood, up to a parameter-independent ordering constant, is \(e^{-(\mu_s+\mu_b)}\prod_i\lambda(x_i)\). The exponential is the probability of the unobserved rest of the point process; deleting it discards count information unless the likelihood explicitly conditions on total count. A source merger-rate parameter \(R\) enters via \(\mu_s=R\langle VT\rangle\) for a specified population and time convention.

Given known intensities, conditional astrophysical membership at score \(x\) is \(\mu_sf_s(x)/\lambda(x)\). In contrast, the probability of one or more noise events beyond \(x\) during the experiment is \(1-\exp[-\mu_b\int_x^\infty f_b(t)dt]\). The former uses local mark densities and rate odds; the latter integrates a background-only tail. A change to foreground rate changes membership even when the noise tail stays the same. Inference with uncertain rates or mark models requires averaging under the joint posterior with consistent treatment of the event itself. With identical mark densities, only the total expected count is identified, regardless of the total number of events observed in a single homogeneous configuration.

The paper constructs ranking distributions and demonstrates rate inference on simulated populations. Real correlated glitch families, clustering rules admitting several candidates per transient, and variable sensitivity can violate an independent Poisson random-measure model. Condition on search state or use a clustered/nonstationary point process where required. Restricting to scores with a well modeled noise tail introduces a selection normalization, and efficiency and rate must be computed for that same restriction. [Cannon, Hanna & Peoples, v1, Secs. IV–V](https://arxiv.org/pdf/1504.04632v1)

## Analysis workflows

- [Build a compact-binary search and interpret its candidate list](methodology/CBC-CATALOG.md)
