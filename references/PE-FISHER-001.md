---
id: PE-FISHER-001
title: Fisher information after fitting nuisance amplitudes
domain: parameter-estimation
status: analytically-checked
summary: Identify local intrinsic-parameter information from waveform derivatives perpendicular to fitted amplitude directions and distinguish it from global estimation error.
aliases: [Fisher information, Schur complement, Cramér–Rao, nuisance parameters, projected Fisher matrix, local identifiability]
prerequisites: [CW-FSTAT-001]
related_concepts: [STAT-GAUSS-001, NET-RANK-001, STAT-TRIALS-001]
sources: [PAPER-JK-2012]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Intrinsic information conditional on the nuisance model

With additive real Gaussian noise of known parameter-independent covariance, transform the observations to whitened coordinates. Let \(h(\theta)\) denote the whitened mean and \(J_{:i}=\partial_i h\). At the true parameters the score is \(J^T(y-h)\); taking its covariance gives the expected information \(\Gamma=J^TJ\). Each element has units \(1/(\theta_i\theta_j)\). If the covariance varies with parameters, its derivative contributes information and this Gram formula is incomplete. In an identifiable regular model the unbiased-estimator covariance obeys the positive-semidefinite bound \(\mathrm{Cov}(\hat\theta)\succeq\Gamma^{-1}\). Interpreting that inverse as an actual error matrix requires stronger conditions such as concentration within one regular likelihood mode and approximate efficiency.

At \(h=H(\xi)a\), set \(D_{:i}=(\partial_{\xi_i}H)a\). The full Jacobian is \([H,D]\). For each small perturbation \(d\xi\), choose the compensating increment in amplitudes that minimizes \(\|H\,da+D\,d\xi\|^2\). Orthogonal least squares leaves \((I-P_H)D\,d\xi\). Thus the efficient local intrinsic information is \(D^T(I-P_H)D\), the Schur complement of \(H^TH\) for full column rank. A fixed-rank basis can still describe locally identifiable tangent directions after removal of redundant coordinates. A pseudoinverse at a rank-changing point does not restore regular statistical inference.

For example, if \(h=a e^{\xi}u\), \(\partial_\xi h\) lies in the amplitude span and intrinsic information vanishes despite a positive \(\|\partial_\xi h\|^2\). Conversely \(h(\theta)=(\cos 2\theta,\sin 2\theta)\) in unit noise has positive local information \(4\) but \(\theta\) and \(\theta+\pi\) produce identical data distributions. Local curvature does not resolve global aliases. At low SNR an unrelated peak can dominate even in a locally regular family. Likelihood maps, simulation with coverage checks, and identification of boundaries or prior truncation are needed when reporting errors.

For computation, differentiate the whitened signal in consistent units at the specified parameter point, factor the amplitude design and form the residualized derivative columns before multiplying by their transpose. Report singular values or a numerical rank threshold. This entry has an independent tangent-space derivation and the two analytic counterexamples; no numerical error-coverage or physical-source test was executed for it.

Source §3.4, Eqs. (56)–(58), p. 15; §4.2, Eqs. (65)–(81), pp. 17–19; §4.7.2, pp. 28–29 for threshold outliers. [Jaranowski & Królak v2](https://arxiv.org/abs/0711.1115v2)
