---
id: "NET-RECON-001"
title: "Polarization reconstruction and singular-value regularization"
domain: "network-analysis"
status: "pilot"
summary: "Quantify polarization noise amplification, regularization bias and the difference between a fitted response and a projector."
aliases: ["Moore-Penrose inverse","polarization degeneracy","Tikhonov","truncated SVD","three-detector burst inversion","timing mirror"]
prerequisites: ["NET-PROJ-001"]
related_concepts: ["NET-RANK-001","NET-NULL-001"]
sources: ["PAPER-CHATTERJI-2006","PAPER-GURSEL-TINTO-1989"]
verification: {"source_checked":true,"derivation_checked":true,"numerical_tested":true,"real_data_tested":false}
---

# Polarization reconstruction and singular-value regularization

Let \(A=U_r\Sigma_r V_r^H\) be the whitened response. Least squares in each singular direction gives the minimum-norm estimator \(\hat h=V_r\Sigma_r^{-1}U_r^H x\). Its expectation is \(V_rV_r^H h\). With unit coefficient covariance its covariance is \(V_r\Sigma_r^{-2}V_r^H\). Thus the estimable polarization row space has variance \(1/s_i^2\) per unit right singular vector. Zero estimated variance in a discarded direction reflects an imposed estimator constraint; the data carry no information about that component. A finite singular value can yield an enormous estimation variance without destabilizing the in-span fitted power.

Penalizing \(\|x-Ah\|^2+\gamma^2\|h\|^2\) with \(\gamma>0\) gives independent singular-coordinate filters \(s_i/(s_i^2+\gamma^2)\). The mean transfer in the corresponding polarization direction is \(t_i=s_i^2/(s_i^2+\gamma^2)\), and its noise variance is \(s_i^2/(s_i^2+\gamma^2)^2\). The penalty presumes a metric on polarization coefficients and \(\gamma\) carries the same units as \(s_i\). Under a non-unitary polarization reparameterization, transform the penalty as well. A Gaussian amplitude prior gives the same MAP point in a matching metric, but its marginal likelihood also contains a prior-volume determinant. A penalized optimizer alone does not compute evidence.

For \(A=\mathrm{diag}(1,10^{-6})\), a unit whitened noise amplitude in the weak coordinate reconstructs as \(10^6\). A unit true weak polarization gives data \(10^{-6}\) there; choosing \(\gamma=10^{-6}\) reconstructs \(1/2\) in noiseless data. Hard truncation discards the component entirely. The ridge fitted-data matrix has eigenvalues \(t_i\in(0,1)\); squared fitted power uses \(t_i^2\) weights. Neither is an orthogonal projector, so simply reusing a fixed-rank chi-square law miscalibrates a ridge score.

**Usage and evidence.** Inspect singular values, basis conventions and the retained rank for every tested geometry. Use explicit SVD factors, without inversion of a Gram matrix. IMPL-NET-001 implements truncation and ridge on retained modes, and checks conditioning on the diagonal example. Appendix A (A5)–(A7), p. 16, and Appendix B (B14)–(B16), p. 17 provide the full-rank and aligned reconstruction. The covariance, bias and shrinkage formulas are independently derived here. Selection of regularization from detector data remains open. [Chatterji et al., v2](https://arxiv.org/abs/gr-qc/0605002v2)

## Three-detector waveform inversion

For a fixed direction, align three real detector strains \(d\) using the geometric delays. Assume two tensor polarizations with full-column-rank real response \(F=[f_+,f_\times]\), a positive-definite covariance \(C\) in the aligned basis, and a known zero noise mean. Put \(k=f_+\times f_\times\). The entries of \(k\) are the signed determinants obtained by omitting one site. Every compatible noiseless datum obeys \(k^T d=0\). If a selected two-site determinant vanishes, another pair can still determine both amplitudes. Use all site weights in the whitened reconstruction when data are noisy. [Gürsel & Tinto, Secs. III–IV, pp. 3892–3896](https://doi.org/10.1103/PhysRevD.40.3884)

At rank two, residuals \(e=d-Fh\) fill the affine plane \(k^T e=k^T d\). Minimizing \(e^T C^{-1}e\) gives \(e=Ck(k^Td)/(k^TCk)\) and null energy \((k^Td)^2/(k^TCk)\). For independent site noise the denominator is the sum of the three cofactor-squared site variances, as in the instantaneous integrand of Eq. (4.14). Under a fixed true response this normalized residual energy has a one-degree-of-freedom chi-square law for a single real Gaussian sample. An angular minimum computed from many band-limited samples requires calibration of the full search.

Two noncollinear baselines can give exactly the same delays for distinct mirror directions. Test each response plane against the observed strain across time. If both matrices have rank two and their planes differ, the two fits agree exactly for any pulse on their intersection line. Two linearly independent temporal polarization profiles distinguish those planes in noiseless data. VAL-GURSEL-001 constructs both cases with physical right-angle interferometers. FAIL-MIRROR-001 gives the degeneracy and its diagnostics.
