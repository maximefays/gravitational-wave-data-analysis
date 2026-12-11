---
id: "NET-PROJ-001"
title: "Coherent profile likelihood as a signal-space projection"
domain: "network-analysis"
status: "pilot"
summary: "Profile arbitrary complex polarization coefficients in a known Gaussian covariance and compute the fixed-design GLRT."
aliases: ["GLRT","matched subspace detector","coherent energy","excess power"]
prerequisites: ["DET-RESP-001","STAT-GAUSS-001"]
related_concepts: ["NET-NULL-001","NET-RANK-001","NET-RECON-001","STAT-TRIALS-001","STAT-SUBSPACE-001","PROB-ADAPT-001"]
sources: ["PAPER-CHATTERJI-2006","PAPER-CIREDDU-2024","PAPER-SCHARF-FRIEDLANDER-1994"]
verification: {"source_checked":true,"derivation_checked":true,"numerical_tested":true,"real_data_tested":true}
---

# Coherent profile likelihood as a signal-space projection

At one fixed time-frequency bin and sky, \(H_0:d=n,\ H_1:d=Fh+n\); \(h\) contains \(p\) unrestricted deterministic complex polarization coefficients. Set \(x=L^{-1}d,\ A=L^{-1}F=U_r\Sigma_r V_r^H,\ P=U_rU_r^H\), with \(C=LL^H\) the known noise covariance and \(r\) the response rank. The possible whitened means form precisely \(\mathrm{col}(A)\). Thus
\[
\|x-Ah\|^2=\|(I-P)x\|^2+\|Px-Ah\|^2.
\]
The infimum is the first term, attained by \(h=A^+x\). Subtracting the minimized residual from the noise-only objective yields \(\log\Lambda=\|U_r^H x\|^2=E_s\) for proper complex noise. A real network uses \(2\log\Lambda=E_s\). In both cases \(E_s\) is dimensionless. For a fixed one-dimensional waveform direction, this is a squared matched-filter output with an unrestricted fitted amplitude. Allowing all complex coordinates in a prescribed time-frequency tile instead gives excess power within its fixed signal subspace.

For \(K\) independent proper bins and free \(h_k\) per bin, \(2\sum E_{s,k}\sim\chi^2_{2\sum r_k}(\lambda)\), \(\lambda=2\sum\|P_k\mu_k\|^2\). This follows by rotating with \(U^H\) and summing squared unit real normals. Under \(H_0\) set \(\lambda=0\). For a template constraint linking bins, stack the measurements and responses first; the degrees of freedom follow the rank of the **joint** signal model. A rank-zero model yields a point mass at zero.

**Compute.** Solve triangular systems for \(x,A\), factor \(A\), project into retained singular vectors, and accumulate squared magnitudes. Use the same time-delay phase on response and covariance if changing coordinate frame. Avoid normal equations when the response is poorly conditioned. With a trusted noise level, profile likelihood measures evidence against noise alone. A full-rank two-site incoherent glitch can yield an arbitrarily large value.

If a deterministic interference mean is fitted under both hypotheses, whiten its design in the same metric. Let \(V\) span its orthogonal complement with orthonormal columns. Apply this projector method to \(V^Hx\) with response \(V^HA\) and unit noise covariance. Only the signal components surviving interference rejection contribute to the likelihood gain. STAT-SUBSPACE-001 gives the residual degrees of freedom and the reference law when an overall noise scale must also be fitted. [Scharf & Friedlander, Secs. VII–VIII](https://doi.org/10.1109/78.301849)

**Using a measured or supplied cross spectrum.** Cireddu et al. Eq. (6a) at equal frequency places the conjugate on detector \(m\) in \(S_{\ell m}=2\Delta f\,E[X_\ell X_m^*]\). With the time-scaled DFT and a column of simultaneous detector coefficients, pass \(C=S/(2\Delta f)\) to the network factorization. If an estimator returns \(E[X_\ell^*X_m]\) with the same spectral scaling, transpose its spectral matrix once before converting units. Both orderings can be Hermitian positive definite and pass Cholesky. A complex, phase-sensitive residual distinguishes them. [Cireddu et al., v3, Sec. II.A](https://arxiv.org/html/2312.14614v3#S2.SS1)

For the network mean \(Fh\), the exponent in the corrected Eq. (7) is \(-\|L^{-1}(d-Fh)\|^2\). The determinant in Eqs. (7)–(8) cancels between two means evaluated with identical covariance, bins and coordinates. Maximizing over the unrestricted complex \(h\) then yields the projection above. Cireddu et al. evaluate a waveform-family likelihood for parameter estimation. The unrestricted amplitude fit and its null law are project derivations. VAL-CIREDDU-001 checks the translation through the network implementation using a non-real detector cross spectrum.

**Provenance and checks.** Chatterji et al. II.B (9)–(19), pp. 3–4, and Appendix A (A5)–(A7), p. 16 give the complementary null-space geometry. IMPL-NET-001 compares the result to generalized least squares. VAL-NET-001 checks central and noncentral CDFs with 60,000 draws. Unknown sky needs separate calibration (STAT-TRIALS-001). [Chatterji et al., v2](https://arxiv.org/abs/gr-qc/0605002v2)

For a rank-one response and a finite sample covariance, the same projection formula defines a plug-in score. PROB-ADAPT-001 gives the null law for independent training and for training that includes the scored vector. Record the covariance divisor and overlap before choosing a cut.

In DATA-001, the rank-two response spanned both Hanford and Livingston coordinates in every retained frequency bin. Subtracting residual energy therefore left every two-site tile maximum unchanged in the O3a strain comparison. Virgo supplied a third coordinate, so this identity no longer held. The two three-site rankings each crossed in 27 held-out seconds, of which 26 were the same seconds. These empirical counts condition on the fixed direction, 12-tile search and separately calibrated thresholds. STAT-TRIALS-001 gives the comparison with the registered rate target. [O3a strain release](https://doi.org/10.7935/nfnt-hm34)
