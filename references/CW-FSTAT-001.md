---
id: CW-FSTAT-001
title: Profiling real linear amplitudes at a fixed phase model
domain: continuous-waves
status: pilot-verified
summary: Compute a rank-aware F-statistic by projecting the real strain coordinates onto the linear amplitude space of fixed waveforms.
aliases: [F-statistic, amplitude maximization, continuous-wave detection, matched subspace, generalized likelihood ratio]
prerequisites: [STAT-MATCH-001]
related_concepts: [NET-PROJ-001, NET-RECON-001, STAT-TRIALS-001, PE-FISHER-001]
sources: [PAPER-JK-2012]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Linear amplitude maximization at fixed intrinsic parameters

At a specified sky location, spin evolution, phase law and observation window, many CW responses have \(h=\sum_{j=1}^p a_j h_j(\xi)\), with **real** coefficients \(a_j\). The argument also covers other signal families admitting this factorization. The usual count of four amplitude basis functions comes from a particular tensor waveform and detector response. It is not a universal number of measurable amplitudes. Fix the retained band, whitening, noise covariance and \(\xi\) independently of the noise realization.

Apply the real coordinate map of STAT-MATCH-001 to obtain the data \(y\in\mathbb R^D\) and columns of \(H\in\mathbb R^{D\times p}\). With \(N=H^Ty,\ M=H^TH\), the log likelihood ratio is \(a^TN-\frac12a^TMa\). Its gradient is \(N-Ma\). If the columns are independent, \(\hat a=M^{-1}N\) and \(2\mathcal F=N^TM^{-1}N\). For general rank \(r\), factor \(H=U_r\Sigma_r V_r^T\). The fitted signal is \(U_rU_r^T y\), the minimum norm amplitude solution is \(V_r\Sigma_r^{-1}U_r^Ty\), and \(2\mathcal F=\|U_r^Ty\|^2\). The residual is orthogonal to the fit. Noise-only components \(U_r^Ty\) are independent real \(N(0,1)\) with known unit covariance. A fixed mean \(\mu\) yields \(\chi^2_r(\lambda)\) for \(2\mathcal F\) with \(\lambda=\|U_r^T\mu\|^2\). Only an in-span injection gives \(\lambda=\rho^2\). For exact rank zero \(2\mathcal F=0\). Energy and \(2\mathcal F\) are dimensionless.

This equivalence to coherent projection requires realifying the coefficient space consistently. NETWORK models allowing independent complex amplitudes for each polarization at each frequency may fit many more directions than a common real amplitude vector over all frequencies. Two real quadratures for one complex amplitude count as two real directions. Constraining a coefficient, selecting a rank after inspecting the data or imposing a nonuniform physical prior changes the test. For a fixed preselected truncation, the statistic uses the retained rank while signals in discarded directions lose power. A tiny singular value can leave formal detectability intact under unbounded amplitudes while destroying polarization reconstruction accuracy.

For implementation, build the \(p\) sampled waveforms, scale raw FFTs and split real/imaginary parts, then project using SVD rather than explicitly squaring the condition number in \(M\). IMPL-MATCH-001 returns \(2\mathcal F\) and its retained rank. Three input templates with one exact duplicate combination give a two-degree law in VAL-MATCH-001. A maximum over \(\xi\) needs a background or random-field treatment including the entire scan. The source's independent-cell expression is approximate for correlated cells. Further tests should quantify sidereal modulation, gaps and PSD estimation in an actual CW search.

Source §§2 and 4.1, Eqs. (30), (59)–(64), pp. 9, 16–17; §4.3.1, Eqs. (84)–(87), pp. 19–20; §4.3.2, Eq. (99), p. 22. The rank-deficient form, SVD implementation and mismatched-injection qualification are project derivations. [Jaranowski & Królak v2](https://arxiv.org/abs/0711.1115v2)

## Analysis workflows

- [Search for persistent emission from an isolated spinning neutron star](methodology/CW-ALLSKY.md)
- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
