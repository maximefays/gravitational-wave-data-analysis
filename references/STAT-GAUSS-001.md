---
id: "STAT-GAUSS-001"
title: "Proper complex Gaussian network likelihood"
domain: "statistical-detection"
status: "pilot"
summary: "Whiten multichannel Fourier coefficients using their finite-bin covariance and distinguish a complex variance from either quadrature variance."
aliases: ["spectral covariance","proper complex normal","Mahalanobis norm","correlated-noise Whittle likelihood"]
prerequisites: []
related_concepts: ["NET-PROJ-001","STAT-TRIALS-001"]
sources: ["PAPER-CHATTERJI-2006","PAPER-CIREDDU-2024"]
verification: {"source_checked":true,"derivation_checked":true,"numerical_tested":true,"real_data_tested":false}
---

# Proper complex Gaussian network likelihood

In a fixed interior Fourier bin let \(d\in\mathbb C^D\) be strain coefficients, \(m=Fh\) a candidate mean and \(C=E[(d-m)(d-m)^H]\succ0\) the known coefficient covariance. A proper complex normal has zero pseudo-covariance \(E[(d-m)(d-m)^T]\). A Cholesky solve gives \(x=L^{-1}d,\ \mu=L^{-1}m\), \(LL^H=C\). Both whitened quantities are dimensionless. A unit proper coordinate has independent real and imaginary parts of variance \(1/2\).

The real Gaussian density of the \(2D\) standardized quadratures and the complex linear change of variables give
\[
p(d\mid m,C)=(\pi^D\det C)^{-1}\exp[-(d-m)^HC^{-1}(d-m)].
\]
A covariance-independent determinant cancels when comparing means. If the alternatives have different covariance, their determinants enter the log odds. For a known mean, \(\log\Lambda=2\,\mathrm{Re}(\mu^Hx)-\|\mu\|^2\); averaging this at \(H_1\) gives \(\|\mu\|^2\). Real unit-noise data carry a factor \(1/2\) multiplying the squared residual in the log density.

**Finite samples.** A one-sided PSD requires conversion to the covariance of the chosen FFT. With the time-scaled transform and a rectangular interval \(T\), use \(C=(T/2)S^{(1)}\) under the independent-bin model. With windowing or short segments the spectral window couples bins. A dense intersite whitener accounts for simultaneous detector correlations only. Inspect pseudo-covariance and cross-bin covariance before multiplying single-bin densities.

**Normalized multichannel Whittle likelihood.** Let \(r_k=X_{d,k}-X_{s,k}\) have units of strain s, and \(S_k\) be the one-sided detector spectral matrix in strain²/Hz, conjugating the second detector index. With \(C_k=S_k/(2\Delta f)=L_k L_k^H\), Cireddu v3 Eqs. (7)–(9) give the log density with respect to the real and imaginary parts of the retained coefficients.
\[
\log p = -\sum_k\left[\|L_k^{-1}r_k\|^2+D\log\pi+2\sum_{a=1}^D\log (L_k)_{aa}\right],
\qquad \|L_k^{-1}r_k\|^2=2\Delta f\,r_k^HS_k^{-1}r_k .
\]
The log density uses fixed coefficient units. Each bin contributes the full determinant \(\det(\pi C_k)\) in the denominator because the complex-linear map from unit noise has real Jacobian \(|\det L_k|^2\). A square root would give the wrong covariance weight when fitting a noise model. Permuting the detector-major stack into frequency-major order yields one such factor per independent interior frequency. DC and an even-length Nyquist bin need separate real densities if retained. VAL-CIREDDU-001 checks the normalization and conjugation against a Gaussian density in real quadratures. [Cireddu et al., v3, Sec. II.A and Appendix A](https://arxiv.org/html/2312.14614v3)

The original journal PDF prints a square root in Eqs. (7) and (8) on page 104060-3. APS identifies both equations in its August 2025 correction notice. The full determinant above was read from the corrected v3 preprint. The revised APS typesetting remains to be inspected directly. [Original journal PDF](https://research-portal.uu.nl/ws/files/248171507/PhysRevD.110.104060.pdf) · [APS correction notice](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.110.104060)

**An estimated weight changes the test.** For \(K\) independent off-source proper complex training samples with zero mean and variance \(\sigma^2\), \(\hat\sigma^2/\sigma^2=G/K,\ G\sim\Gamma(K,1)\). A new sample energy has \(U=|d|^2/\sigma^2\sim{\rm Exp}(1)\) independent of \(G\). Hence \(P(|d|^2/\hat\sigma^2>t)=E[e^{-tG/K}]=(1+t/K)^{-K}\), tending to \(e^{-t}\) only as \(K\) grows. Window overlap, contaminated training or spectral matrix estimation require different calculations.

**Provenance and checks.** II.B–C, Eqs. (6)–(10), (21)–(23), pp. 3, 5 supply the independent-instrument case. The dense covariance likelihood, Jacobian and scalar training-sample law are independent derivations. IMPL-NET-001 tests known-covariance whitening, properness, and least squares; VAL-NET-001 measures the scalar plug-in tail with four independent training samples. No empirical detector PSD has been assessed here. [Chatterji et al., v2](https://arxiv.org/abs/gr-qc/0605002v2)
