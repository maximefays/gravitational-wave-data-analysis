---
id: "STAT-INCIDENTAL-001"
title: "Incidental means can make a profiled noise variance inconsistent"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Count the residual degrees of freedom when every added segment also contributes a new nuisance parameter with limited information."
aliases: ["Neyman–Scott problem", "incidental parameters", "restricted likelihood", "degrees-of-freedom bias"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["BAYES-INTNUIS-001", "PROB-ADAPT-001"]
sources: ["PAPER-BERGER-LISEO-1999"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Incidental means can make a profiled noise variance inconsistent

Let independent Gaussian observations be \(X_{ij}=\mu_i+\epsilon_{ij}\), \(i=1,\ldots,m\), \(j=1,\ldots,k\), with real noise variance \(v\), a common unknown physical variance in squared strain units, and one unknown mean per segment. There is no model for the \(\mu_i\). At \(\widehat\mu_i=\bar X_i\), the joint log likelihood becomes \(-(mk/2)\log v-\mathrm{RSS}/(2v)\) up to constants, so the profile maximum is \(\widehat v_p=\mathrm{RSS}/(mk)\). Within each segment demeaning leaves k−1 real noise coordinates. Exactly \(\mathrm{RSS}/v\sim\chi^2_{m(k-1)}\). Thus as m grows at fixed \(k\ge2\), \(\widehat v_p\) converges to \((k-1)v/k\). More total observations shrink uncertainty about the wrong limit. This project fixed-replication example extends the normal-variance profile/integrated comparison in the source. [Berger et al., journal pp. 2–3, Example 1 and discussion of Neyman–Scott](https://doi.org/10.1214/ss/1009211804)

First projecting each segment onto its k−1 orthonormal contrasts produces independent \(N(0,v)\) coordinates. Their restricted likelihood gives \(\widehat v_R=\mathrm{RSS}/[m(k-1)]\). Formally integrating each segment likelihood over its mean against a flat measure introduces a factor proportional to \(v^{1/2}\) per segment, producing the same v-dependent likelihood. The improper measure's arbitrary constant does not affect the estimator but cannot be used uncritically for evidence when the number of means differs between models. For k=1 every residual is zero and there is no within-segment scale information. For large k the fractional difference shrinks.

A burst workflow may fit a free amplitude to each pixel group and estimate the noise floor from the fitted residuals. Degrees of freedom consumed per group remain material if the number of nuisance amplitudes grows with the data. In a proper-complex fixed-rank subspace the relevant residual dimension is complex and changes the chi-square conversion. For a data-selected nonlinear fit, subtracting a nominal number of coefficients need not give the true residual distribution. Where a physical random-effects model for the segment means is justified, integrating over that *proper* model can retain additional information and produces a different variance likelihood. Data-driven selection and training/candidate reuse must be carried into search calibration.
