---
id: RMT-SPIKE-001
title: What does an outlying sample covariance eigenvalue identify?
domain: cross-disciplinary
status: source-reviewed
summary: Use the aspect ratio and eigenvector overlap to distinguish a high-dimensional spectral outlier from an
  accurately recovered noise direction.
aliases:
- Marchenko–Pastur law
- random matrix theory
- sample covariance eigenvalues
- spiked covariance
- BBP transition
- covariance shrinkage
prerequisites:
- PROB-ADAPT-001
related_concepts:
- STAT-GAUSS-001
- NET-PROJ-001
sources:
- PAPER-DONOHO-GAVISH-JOHNSTONE-2018
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# What does an outlying sample covariance eigenvalue identify?

Scale observations so the isotropic noise variance is one. For independent real Gaussian columns \(x_j\in\mathbb R^p\) with known zero mean, use \(S=n^{-1}\sum_j x_j x_j^T\). In the proportional limit \(p/n\to\gamma\in(0,1]\), with finitely many fixed population spikes and the other variances one, the limiting noise bulk lies between \(b_\pm=(1\pm\sqrt\gamma)^2\). Its continuous density there is \(\sqrt{(b_+-x)(x-b_-)}/(2\pi\gamma x)\). Multiplying all data by a strain scale rescales covariance eigenvalues by its square. Eigenvectors and ratios are dimensionless. [Donoho, Gavish and Johnstone, v3, §1.1 and §9](https://arxiv.org/abs/1311.0851v3)

For an isolated population spike \(\ell>1+\sqrt\gamma\), the associated sample eigenvalue converges to \(\ell[1+\gamma/(\ell-1)]\). Squared cosine with the true eigenvector tends to \(c^2=(1-\gamma/(\ell-1)^2)/(1+\gamma/(\ell-1))\). Below the separation threshold an upper spike merges into the upper edge and overlap tends to zero. At fixed supercritical \(\ell\), a visible eigenvalue still has \(c^2<1\). These are limiting statements. The edge itself supplies no prescribed finite-sample false-alarm probability for an eigenvalue or a search. [Source, Eqs. (1.1)–(1.7)](https://arxiv.org/abs/1311.0851v3)

**Which shrinkage?** In one spiked direction \(u\) let \(\Sigma=I+(\ell-1)uu^T\) and fit \(I+a vv^T\) using the sample direction \(v\). Squared Frobenius error is \((\ell-1)^2+a^2-2a(\ell-1)|u^Tv|^2\). Its minimizer gives a fitted eigenvalue \(1+(\ell-1)c^2\) asymptotically. Shrinking a precision matrix, minimizing operator loss and maximizing the power of a particular coherent score have different objectives. At \(\gamma\to0\) with fixed \(\ell>1\), eigenvalue bias and eigenvector inconsistency vanish.

The motivating transfer is covariance estimation for a high-dimensional collection of strain features. A small fixed detector count, overlapping windows, changing spectral baselines and reuse of a candidate in training change the experiment. A line, shared disturbance or signal leakage can all produce a spike. For detection, identify the training columns and conditioning, use independent noise and injections when estimating power, and include rank selection in any calibration. These formulas alone supply neither source labels nor a CFAR theorem.
