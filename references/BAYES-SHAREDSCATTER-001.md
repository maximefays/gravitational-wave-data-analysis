---
id: BAYES-SHAREDSCATTER-001
title: Joint predictive evidence for observations sharing one covariance
domain: bayesian-inference
status: analytically-checked
summary: Determine when multiplying individually marginalized likelihoods assigns
  the wrong joint probability to several bins or triggers.
aliases:
- shared covariance posterior
- matrix t predictive
- off-source training reuse
- conditional independence
prerequisites:
- BAYES-COVPRED-001
related_concepts:
- BAYES-COVPRED-001
- PROB-ADAPT-001
- ML-JOINTRATIO-001
sources:
- PAPER-SELLENTIN-HEAVENS
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Joint predictive evidence for observations sharing one covariance

Use a real p-dimensional inverse-Wishart posterior for Σ from independent secondary observations, with positive definite scale W and ν≥p degrees of freedom. Let R be a p-by-k matrix of new residual vectors under a fixed mean model. Suppose they are conditionally independent N(0,Σ) given the same Σ. Their joint Gaussian density includes |Σ|^(−k/2) exp[−tr(Σ⁻¹RRᵀ)/2]. Integrating once over Σ produces a joint density proportional to |W|^(ν/2)/|W+RRᵀ|^((ν+k)/2), with factor π^(−kp/2) Γ_p((ν+k)/2)/Γ_p(ν/2), where Γ_p is the real multivariate gamma. At k=1 this reduces to the one-vector predictive law by cancellation of the multivariate gamma ratio. At k>1 the determinant couples the residuals. Products of one-vector predictive laws instead integrate over a new independent covariance draw per column.

For p=1, k=2, sign-symmetric zero-mean draws have zero cross covariance whenever it exists. Their squares have covariance Var(σ²|W)>0 whenever ν>4: conditional on σ² each squared residual has mean σ², and their conditional covariance is zero. Sign independence in this example is compatible with dependent amplitudes. Repeated large observations can be evidence for one common noise-scale shift; independent scale marginalization assigns separate uncertainty to each large observation. This distinction also changes the evidence for a coherent signal explaining multiple residuals.

The assumption of exchangeable columns with identical covariance is physical. A frequency-dependent detector network does not satisfy it simply because a common PSD estimator was used. One could instead posit common calibration parameters multiplying known bin-specific covariances; this generally changes the sufficient noise scatter. In a sequential predictive calculation, start with (W,ν) and after observing each residual update to (W+rrᵀ,ν+1) before scoring the next. Multiplying those conditional predictives exactly reconstructs the joint density. This Bayesian calculation complements the frequentist dependence of scores sharing one off-source training fit.

**Evidence.** The starting covariance posterior and one-vector predictive are source-supported in Sellentin and Heavens §2. The k-column extension, normalization and squared-amplitude counterexample are independent analytical derivations. [Inspected manuscript](https://arxiv.org/abs/1511.05969v2)
