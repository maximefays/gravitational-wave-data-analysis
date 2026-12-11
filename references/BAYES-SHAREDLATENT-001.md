---
id: "BAYES-SHAREDLATENT-001"
title: "Sharing a latent waveform across observations changes the evidence"
domain: "bayesian-inference"
status: "literature-synthesis"
summary: "Compare a mixture of conditional products with a product of marginal likelihoods and identify the coherence information lost by redrawing a shared latent signal."
aliases: ["random effects", "shared nuisance parameters", "mixture of products", "population predictive likelihood", "phase coherence"]
prerequisites: ["BAYES-INTNUIS-001"]
related_concepts: ["INFO-CMI-001", "NET-PROJ-001"]
sources: ["PAPER-BERGER-LISEO-1999"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Sharing a latent waveform across observations changes the evidence

If independent measurements conditional on one latent signal h have likelihoods \(p_i(x_i|h)\), integrating gives \(\int\prod_i p_i(x_i|h)\pi(h)dh\). Multiplying \(\prod_i\int p_i(x_i|h_i)\pi(h_i)dh_i\) assumes independent latent draws. The difference persists even when every individual marginal is reproduced exactly. The source discusses integration over random effects and nuisance parameters. This entry specializes that distinction to coherent repeated measurements. [Berger et al., §2.1, random-effects example](https://doi.org/10.1214/ss/1009211804)

Consider two real observations \(X_i=h+\epsilon_i\), \(h\sim N(0,\tau^2)\), independent \(\epsilon_i\sim N(0,\sigma^2)\). Both observations have marginal variance \(\sigma^2+\tau^2\). The shared model has off-diagonal covariance \(\tau^2\), while redrawing h for each gives zero. In sum and difference coordinates \(u=(x_1+x_2)/\sqrt2\), \(v=(x_1-x_2)/\sqrt2\), the shared variances are \(\sigma^2+2\tau^2\) and \(\sigma^2\). Under a noise-only hypothesis both are \(\sigma^2\). The shared-versus-noise Gaussian LR therefore depends on \(u^2\) only, with determinant term \(-\tfrac12\log(1+2\tau^2/\sigma^2)\). With two independent signal draws both coordinates have enlarged variance, making the corresponding LR depend on \(u^2+v^2\). Consequently equally energetic in-phase and out-of-phase records have the same redrawn-latent ranking but different shared-latent rankings.

A GW network extends the shared model by inserting the detector response matrix and geometric phase. Sharing across *frequency* is an additional physical prior: allowing an independent h per bin may be natural for an arbitrary waveform, while a common polarization parameter can couple frequencies. An environmental disturbance with the same covariance pattern as the latent waveform can remain indistinguishable under this second-order model. The number of detectors alone cannot select a latent-sharing assumption. Record which quantities are shared across detectors, bins, events and epochs before integrating them. The algebra is a project counterexample to multiplying independently marginalized single-detector evidences for a coherent source.
