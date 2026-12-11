---
id: "STAT-SANDWICH-001"
title: "Score covariance and curvature under a working likelihood"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Compute sampling uncertainty at a pseudo-true parameter and identify which conditions make a model-based score test miscalibrated."
aliases: ["Godambe information", "sandwich covariance", "quasi-likelihood", "White information matrix test", "model misspecification"]
prerequisites: ["PE-FISHER-001"]
related_concepts: ["STAT-GAPS-001", "STAT-ROBUST-001"]
sources: ["PAPER-SUVEGES-2010"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Score covariance and curvature under a working likelihood

For a real scalar parameter and independent identically distributed analysis units \(X_i\), specify a working log likelihood \(\ell_i(\eta)\), with score \(U_i=\partial_\eta\ell_i\). If expected log likelihood has a unique interior optimum \(\eta_*\), then \(E U_i(\eta_*)=0\) assuming differentiation may pass under the integral. Set \(H=-E\partial_\eta U_i(\eta_*)>0\), \(J=E U_i(\eta_*)^2\). Taylor expansion of the score equation about \(\eta_*\), convergence of empirical curvature and a score central limit theorem give \(\sqrt n(\widehat\eta-\eta_*)\Rightarrow N(0,J/H^2)\). For a vector this becomes \(H^{-1}JH^{-T}\). Under the normalized correctly specified regular likelihood, differentiating \(\int p_\eta=1\) twice proves \(J=H\). Under misspecification both remain estimable in favorable regimes but their equality is an additional assertion. [Süveges & Davison, v1, §2, Eqs. (3)–(4) and Theorem 2.2](https://arxiv.org/abs/1010.1357v1)

**A calibration counterexample.** Use a fixed zero-mean null for strain samples and a Gaussian working location likelihood with assumed variance \(\sigma_0^2\). Suppose actual independent noise has finite variance \(\sigma^2\). Then \(U_i=X_i/\sigma_0^2\), \(H=1/\sigma_0^2\), \(J=\sigma^2/\sigma_0^4\), and the sandwich gives sampling variance \(\sigma^2/n\) for the estimated mean. A model-normalized score \(\sum U_i/\sqrt{nH}\) instead has asymptotic variance \(\sigma^2/\sigma_0^2\). Units are consistent: \(H,J\) each have inverse squared strain units, and the final variance has squared strain units. Conversely a non-Gaussian noise law with the same variance gives \(H=J\) for this particular location score. An information-matrix check can detect selected failures while missing others.

With time dependence a central limit theorem for the accumulated scores may involve \(J_{\rm long}=\sum_{k=-\infty}^{\infty}\operatorname{Cov}(U_0,U_k)\). Its existence requires control of temporal dependence and moments. Defining units as independent blocks is another option when justified. Estimating a sandwich cannot repair an unidentified change direction, dependence from selecting thresholds on the evaluation data, nonzero score mean under the requested null, or a target \(\eta_*\) displaced from the intended physical parameter. The source uses a misspecification diagnostic for a gap likelihood. Project calculations here concern central estimator uncertainty and fixed-design score calibration; extrapolating to exceptionally rare GW triggers requires separate tail evidence.
