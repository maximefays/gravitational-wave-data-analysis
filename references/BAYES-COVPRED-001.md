---
id: BAYES-COVPRED-001
title: Predictive likelihood with covariance learned from finite secondary data
domain: bayesian-inference
status: analytically-checked
summary: Integrate a common uncertain covariance for one real primary, identify the
  resulting t scale and distinguish predictive conditioning from a fixed-covariance
  null law.
aliases:
- inverse Wishart predictive
- Sellentin–Heavens likelihood
- multivariate Student
- training covariance uncertainty
prerequisites:
- PROB-WISHART-PRECISION-001
related_concepts:
- PROB-WISHART-PRECISION-001
- BAYES-EVID-001
- STAT-KELLY-001
sources:
- PAPER-SELLENTIN-HEAVENS
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Predictive likelihood with covariance learned from finite secondary data

Measure one real p-vector d and collect independent Gaussian secondary vectors sharing its covariance Σ. Center n secondary records by their empirical mean, set ν=n−1 and let their scatter be W=νS. Model d at a specified mean μ, independent of the training draws given Σ. The source adopts the covariance prior proportional to |Σ|^(−(p+1)/2) in the real symmetric matrix measure. Under that choice the posterior for Σ given W is inverse Wishart with scale W and ν degrees of freedom. S must be positive definite and ν≥p. The prior is improper; the predictive construction conditions on the proper posterior from shared training.

With residual r=d−μ and Q=rᵀS⁻¹r, integrate N(μ,Σ) over this covariance posterior. The determinant lemma gives |W+rrᵀ|=|W|(1+Q/ν). Normalizing the p-dimensional radial integral gives

    p(d | μ,S,n) = Γ((ν+1)/2) / [Γ((ν−p+1)/2) (πν)^(p/2) |S|^(1/2)]
                    × (1+Q/ν)^(-(ν+1)/2).

This is a multivariate t law with m=ν−p+1 degrees of freedom and *scale matrix* (ν/m)S. Its covariance exists for m>2 and equals νS/(m−2). For p=1 the scale equals S and the distribution is the ordinary t with ν degrees. At fixed dimension, as the independent training count grows and S→Σ, the log shape tends to the Gaussian quadratic at fixed Q. The determinant gives the inverse product of the coordinate units needed for a density. Comparing two population means with the same S cancels the determinant, while a parameter-dependent covariance or separate training ensembles change the factor.

**Interpretation at fixed training.** This is a posterior predictive density averaged over Σ given S, using a specified prior. At a fixed frequentist truth Σ the independent primary remains Gaussian conditional on the realized S. Across repeated primary and training draws at fixed Σ, the pivot Q has the scaled F law νp/(ν−p+1) times F(p,ν−p+1); it follows by rotating a whitened independent primary and applying the Wishart inverse-direction calculation. The predictive model above gives the same radial pivot, despite different conditioning. Neither assertion justifies an F or t tail after changing the template, selecting a cluster, or using the primary to estimate its own covariance.

A candidate with large Q probes the predictive polynomial tail, even when rescaling S⁻¹ could match an average curvature. This result is an uncertainty model for homogeneous Gaussian secondary data. Heavy detector tails, a different primary shape, estimated means in the *primary model*, and a data-selected metric require separate models. STAT-TFILTER-001, for example, places heavy-tailed likelihoods on individual residuals and can yield different event rankings.

**Evidence.** Sellentin and Heavens, §§2–3, Eqs. (7)–(12) and the sampling-law comparison. The determinant and univariate limits were checked analytically. [Inspected manuscript](https://arxiv.org/abs/1511.05969v2)
