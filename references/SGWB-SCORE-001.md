---
id: SGWB-SCORE-001
title: Cross power with uncertain independent detector variances
domain: stochastic-backgrounds
status: pilot
summary: Separate covariance-likelihood terms, derive the local cross-power score after accounting for unknown auto-noise, and identify an exact instrumental common-mode degeneracy.
aliases: [stochastic cross-correlation, efficient score, covariance confounding, common-mode instrumental noise]
prerequisites: [SGWB-MARG-001]
related_concepts: [SGWB-ORF-001, NET-RANK-001]
sources: [PAPER-CORNISH-ROMANO-2013]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# When does cross power carry the identifiable signal?

For two co-located and aligned detectors let \(d=(n_1+h,n_2+h)^T\), with independent real zero-mean Gaussians of variances \(v_1,v_2,q\), respectively. The covariance is \(C(q)=D+qJ\) where \(D=\operatorname{diag}(v_1,v_2)\) and \(J=\mathbf1\mathbf1^T\). The signal variance \(q\ge0\) has units of strain squared. Under the model, \(E[d_1d_2]=q\). It is important to specify the status of the auto-noise when deriving a detection statistic.

**Local score.** With fixed \(D\), differentiating the real Gaussian log density at \(q=0\) gives
\[
 U_J=\tfrac12\big[d^T D^{-1}J D^{-1}d-\mathrm{tr}(D^{-1}J)\big]
     =\tfrac12 \sum_{i=1}^2\left(d_i^2/v_i^2-1/v_i\right)+d_1d_2/(v_1v_2).
\]
The two auto terms are the nuisance scores for the separate unknown \(v_i\). At the null the Fisher inner product of covariance derivatives \(A,B\) is \(\langle A,B\rangle=\tfrac12\mathrm{tr}(D^{-1}A D^{-1}B)\). Diagonal directions are orthogonal to the off-diagonal direction, so the nuisance-projected score is exactly \(U_{\rm eff}=d_1d_2/(v_1v_2)\), with information \(1/(v_1v_2)\). For multiple equal-noise independent samples, sum scores. This is a local result at zero amplitude for Gaussian independent detector noises. The full finite-amplitude likelihood also has the determinant and inverse-covariance dependence. Empirical weighting with estimated variances is a further random operation. At the physical boundary \(q=0\), calibrate a constrained statistic for its actual experiment.

**Finite sample behavior.** With \(K\) independent draws let \(\hat q=K^{-1}\sum d_{1k}d_{2k}\), with known zero means and signed cross powers. Wick contraction gives
\[
 E[\hat q]=q,\qquad
 \operatorname{Var}(\hat q)=\big[(v_1+q)(v_2+q)+q^2\big]/K .
\]
The per-draw product need not be Gaussian. Under the null it is the product of independent centered normals. Dropping negative cross-power estimates or selecting the loudest frequency changes the ensemble. A complex-bin implementation must derive real-part and quadrature factors for its normalization. Window-dependent sample correlations change the effective averaging variance.

**An identifiability test.** If the noise-only model may include arbitrary \(D+aJ\), the signal model at \(q=a\) and the correlated-noise model at the same \(a\) produce identical data distributions for every sample size. Even perfect estimation of the cross spectrum cannot determine its physical origin. Use independent information or a restricted covariance family, e.g. witness measurements with a validated transfer function or independent frequency and baseline signatures. Check linear independence of signal and nuisance covariance derivatives in the relevant data design. At low SNR two almost parallel derivatives yield high variance before the exactly singular limit is reached.

**Provenance.** The two-instrument covariance is Eq. (5), p. 2 and its network spectral form is Eq. (21), p. 3. The score projection, sampling variance and correlated-instrumental counterexample above are independent calculations. VAL-UNIFIED-001 checks cross-power means and variances for independent simulated draws and constructs the equivalent noise-only covariance. It does not estimate a search false-alarm rate. [Cornish and Romano, v2](https://arxiv.org/abs/1305.2934v2)
