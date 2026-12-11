---
id: SGWB-ORF-001
title: Overlap reduction as a response-weighted angular covariance
domain: stochastic-backgrounds
status: pilot
summary: Construct a Hermitian signal cross spectrum by propagating independent sky-polarization modes through detector responses with the correct phase and sky normalization.
aliases: [overlap reduction function, isotropic stochastic background, anisotropic covariance kernel, directional overlap]
prerequisites: [SGWB-MARG-001, DET-RESP-001]
related_concepts: [SGWB-SCORE-001]
sources: [PAPER-CORNISH-ROMANO-2013]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Propagate a sky distribution to the detectors

Use propagation phases in the convention \(H_i^A(f,\hat n)=F_i^A(\hat n)e^{+2\pi i f\,\mathbf{x}_i\cdot\hat n/c}\), consistent with the direction and sign in source Eq. (20). The resulting kernel uses \(E[\tilde d_i\tilde d_j^*]\). Reversing the definition of direction or of cross-spectrum order changes the phase sign. Here \(F_i^A\) is a long-wavelength tensor response. \(c\) converts positions in metres into light-travel seconds.

Suppose plus and cross sky modes are independent, equally populated and mutually incoherent between directions, with angular weight \(S_h(\hat n,f)\ge0\) in the source convention. For fixed \(f\) the network signal spectral matrix is
\[
 K_{ij}=\frac1{4\pi}\int d\Omega_{\hat n}\;S_h(\hat n,f)
       \sum_{A=+,\times}H_i^A(f,\hat n)H_j^{A*}(f,\hat n).
\]
In the isotropic case \(K_{ij}=S_h(f)\gamma_{ij}(f)\). The dimensionless kernel \(\gamma\) includes the response to both polarizations. \(K\) has PSD units of strain squared per hertz. Applying this model to raw Fourier coefficients requires the chosen segment-duration and one-sided conversion. Adding instrumental cross spectra to \(K\) gives the measured spectra. A nonzero intersite cross spectrum is astrophysically ambiguous in the presence of unknown correlated noise.

**Derivation and numerical prescription.** Partition the sphere into solid angles \(\Delta\Omega_a\), use variance proportional to \(S_h(\hat n_a,f)\Delta\Omega_a/(4\pi)\) for each polarized mode, multiply by \(H_i^A\) and sum. Mode independence removes cross-direction and cross-polarization terms in the covariance. Holding per-pixel variance fixed while refining the grid makes the predicted power grow with the number of pixels. For any complex detector weights \(w\), \(w^\dagger K w\) is a sum of nonnegative weighted squared response amplitudes. Use Hermiticity, positivity and \(|K_{ij}|^2\le K_{ii}K_{jj}\) as numerical checks. When \(2\pi f|\mathbf x_i-\mathbf x_j|/c\) is large, refine angular quadrature to resolve phase oscillations. Direction-dependent covariances or polarized backgrounds require a polarization covariance matrix inside the integral, and correlations between sky directions require a double integral.

**Fix the normalization before comparing.** For a co-located, right-angle detector pair with identical arms and \(fL/c\ll1\), insert \(F^+=(1+\mu^2)\cos(2\phi)/2,\ F^\times=-\mu\sin(2\phi)\), \(\mu=\cos\theta\). Averaging the squared response over \(\phi\) and \(\mu\) gives \(\gamma_{ii}=2/5\). Rotating the second detector in the same plane by \(\alpha\) multiplies the co-located overlap by \(\cos(2\alpha)\). To report an overlap normalized to unity in this reference geometry, multiply \(\gamma\) by \(5/2\) and rescale the associated \(S_h\) inversely for the same predicted covariance. This convention change is independent of one-sided versus two-sided PSD conventions.

**Source and verification.** Eqs. (13)–(18), p. 2 and (19)–(24), p. 3 of Cornish and Romano v2 give the source sky prior, the continuum limit and the separated baseline. VAL-UNIFIED-001 checks the right-angle result, the relative rotation and one displaced synthetic baseline by numerical angular integration. The independent Gram-matrix and reference-geometry derivations do not validate actual detector geometry, calibration, or an anisotropic sky inversion. [Versioned source](https://arxiv.org/abs/1305.2934v2)

## Analysis workflows

- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
- [Estimate an isotropic stochastic background across baselines](methodology/SGWB-ISOTROPIC.md)
