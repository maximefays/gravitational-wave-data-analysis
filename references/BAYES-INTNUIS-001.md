---
id: "BAYES-INTNUIS-001"
title: "Integration over nuisance parameters and the local volume of a fit"
domain: "bayesian-inference"
status: "literature-synthesis"
summary: "Derive when profiled and integrated likelihoods have different rankings and identify the measure and dimensional factor needed to compare them."
aliases: ["integrated likelihood", "profile likelihood", "Laplace volume", "prior measure", "nuisance elimination"]
prerequisites: ["BAYES-EVID-001", "STAT-DECISION-001"]
related_concepts: ["STAT-INCIDENTAL-001", "BAYES-SHAREDLATENT-001"]
sources: ["PAPER-BERGER-LISEO-1999"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Integration over nuisance parameters and the local volume of a fit

Write \(L(\psi,\lambda)=p(x|\psi,\lambda)\) for parameter of interest ψ and nuisance vector λ of fixed dimension k. The profile \(L_p(\psi)=\max_\lambda L(\psi,\lambda)\) uses the best fit at each ψ; an integrated likelihood \(L_i(\psi)=\int L(\psi,\lambda)\pi(\lambda|\psi)d\lambda\) weights its neighborhood. A proper conditional prior gives an ordinary predictive density for x conditional on ψ. An improper weight used to compare shapes within one parameterization need not define evidence between models. A change of λ coordinates must transform the measure with its Jacobian. Choosing a uniform weight afresh after a nonlinear reparameterization changes the integral. [Berger, Liseo & Wolpert, journal pp. 1–5, §§1–2 and Example 1](https://doi.org/10.1214/ss/1009211804)

Around an isolated interior likelihood maximum with negative log likelihood Hessian H in nuisance coordinates, if the posterior peak is narrow on the prior scale then \(L_i\simeq L_p\pi(\widehat\lambda|\psi)(2\pi)^{k/2}|H|^{-1/2}\). The units of the prior density cancel those of the square-root inverse determinant. With multiple separated regular maxima, sum their contributions. Boundaries, ridges and nearly absent waveform components can invalidate the Gaussian approximation. A high isolated sky peak and a lower broad mirror arc need not keep their order after integration.

For a tractable detector example take \(y=s_\psi+F_\psi h+n\) with independent real \(n\sim N(0,C)\), nuisance \(h\sim N(0,H_0)\) and fixed matrices at each ψ. Integration gives \(y|\psi\sim N(s_\psi,C+F_\psi H_0 F_\psi^T)\). Evaluating a penalized best-fit quadratic reproduces its exponent by completing the square, but omitting the determinant of the effective covariance changes the ψ ranking whenever the response volume varies. With an unpenalized free h the profile instead orthogonally projects the residual out of the design in the C metric. These are three distinct models or objectives. A sky-marginal counterpart must also include the normalized physical sky measure. The statistical size of an integrated ranking follows from its full null and declared mixture or uniform nuisance requirement.

## Analysis workflows

- [Infer compact-binary source parameters for a candidate](methodology/PE-EVENT.md)
