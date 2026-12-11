---
id: "INFO-SCORECOMP-001"
title: "Joint mean and covariance compression in a Gaussian network"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Form the linear-plus-quadratic statistic for parameters affecting both signal and noise and convert the real Fisher weights to proper-complex bins."
aliases: ["generalized Gaussian score compression", "quadratic estimator", "massive optimal data compression", "MOPED"]
prerequisites: ["ML-SCORE-001", "STAT-GAUSS-001"]
related_concepts: ["INFO-DEFICIENCY-001", "INFO-METRIC-001", "SGWB-SCORE-001"]
sources: ["PAPER-ALSING-2018"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Joint mean and covariance compression in a Gaussian network

Suppose a real vector of measured detector coefficients has mean m and positive covariance C, both smooth in physical parameters. At a fixed fiducial parameter write r=x−m, \(m_j=\partial_jm\), and \(C_j=\partial_jC\). Differentiating the normalized Gaussian log likelihood gives one compressed coordinate per parameter,
\[
 t_j=m_j^TC^{-1}r+\tfrac12 r^TC^{-1}C_jC^{-1}r-\tfrac12\operatorname{tr}(C^{-1}C_j).
\]
The last term centers the covariance contribution. With proper complex bins and real parameters the first term becomes \(2\mathrm{Re}(m_j^HC^{-1}r)\); both covariance terms have coefficient one. This formula applies to the actual complex Fourier covariance, including its normalization, index order and inter-bin dependencies. Its output has the inverse units of the parameter. [Alsing & Wandelt, v2, §§2–3, Gaussian model Eqs. (12)–(17)](https://arxiv.org/abs/1712.00012v2)

For real Gaussian noise the linear and centered quadratic parts are uncorrelated by vanishing odd moments. Gaussian fourth-moment contraction gives \(I_{jk}=m_j^TC^{-1}m_k+\tfrac12\mathrm{tr}(C^{-1}C_jC^{-1}C_k)\). For a proper complex vector this becomes \(2\mathrm{Re}(m_j^HC^{-1}m_k)+\mathrm{tr}(C^{-1}C_jC^{-1}C_k)\). These are covariances of the compressed coordinates. If the mean varies but the covariance is fixed the stored quantities are whitened template correlations. If the covariance varies at fixed mean, all information may instead be in centered products of channels. A parameter changing both can require both terms at the same fiducial point.

Take a single fixed proper-complex pair with zero mean, diagonal variances one and real correlation a with |a|<1. At a=0 its score is \(2\mathrm{Re}(x_1^*x_2)\) with variance two. Saving only auto-powers gives a compressed law invariant under a→−a by changing the sign of one channel. It throws away this signed local correlation information although it can retain sensitivity to the magnitude through the dependence of the auto-powers. Dropping the imaginary cross-power similarly loses sensitivity to an imaginary covariance derivative. A calibration model coupling response phase and covariance must include the appropriate off-diagonal terms.

ML-SCORE-001 gives the conditional-score argument for local information preservation, including inaccessible simulator variables. Here the reusable recipe is for an explicitly normalized Gaussian likelihood with known derivatives. Local equality alone does not make the saved vector sufficient at distant parameters. For example, a curved real Gaussian mean \((a,a^2)\) has only the first coordinate in its a=0 score; the omitted second coordinate contributes \(a^4/2\) to the KL divergence from zero at a finite shift. A bank of fiducials changes storage, trial selection and the induced distribution of reported scores.
