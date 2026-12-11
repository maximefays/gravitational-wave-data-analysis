---
id: SGWB-MARG-001
title: Gaussian waveform marginalization as an additive signal covariance
domain: stochastic-backgrounds
status: pilot
summary: Integrating latent Gaussian strain shifts the network covariance by the response-projected signal covariance and retains a determinant penalty.
aliases: [random effects, stochastic templates, covariance likelihood, Gaussian convolution, Woodbury identity]
prerequisites: [STAT-GAUSS-001]
related_concepts: [NET-PROJ-001, SGWB-SCORE-001, SGWB-ORF-001]
sources: [PAPER-CORNISH-ROMANO-2013]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Marginalize an uncertain waveform

Take \(d=Fh+n\) with \(m\) real data components, an \(m\times p\) fixed response, \(n\sim N(0,D)\), \(h\sim N(b,E)\), and independent \(h,n\). Hyperparameters determining \(D,E,b,F\) are conditioned on. The characteristic function of \(d\) at \(t\) is the product of those of \(Fh\) and \(n\), giving
\[
 d\sim N(Fb,C),\qquad C=D+FEF^T .
\]
This derivation permits singular \(E\succeq0\). For \(D\succ0\) the data density exists even when \(F\) has deficient rank. If \(d\) is strain, both terms in \(C\) have strain-squared units. A nonzero mean describes a deterministic component with residual waveform uncertainty. Taking \(E\to0\) leaves the deterministic template \(Fb\). For independent proper complex Gaussians replace the transpose by the adjoint and use the complex normal density. A real time series' DC and Nyquist coefficients need the real law.

For \(b=0\) let \(x=D^{-1/2}d\) and let \(U\operatorname{diag}(\lambda_j)U^T=D^{-1/2}FEF^TD^{-1/2}\) on its nonzero eigenspace. The log likelihood ratio of the two fixed real models satisfies
\[
 2\log\Lambda=\sum_j\left[\frac{\lambda_j}{1+\lambda_j}|u_j^T x|^2-\log(1+\lambda_j)\right].
\]
This follows by subtracting the noise-only quadratic and determinant from the Gaussian density. Under noise alone the powers follow independent \(\chi^2_1\) laws along the fixed eigenvectors. Under the stipulated zero-mean random signal, the projected variances become \(1+\lambda_j\). With a fixed deterministic injected \(h\), a different conditional law applies. For proper complex coefficients the right-hand side equals **\(\log\Lambda\)** and unit complex powers have unit-mean exponential laws.

**Distinguish profiling from marginalization.** Profiling unrestricted amplitudes yields a hard projection. As each \(\lambda_j\to\infty\), the quadratic weights here approach one, but the log determinant diverges. Dropping it changes comparisons between prior scales, ranks or hypotheses. An improper uniform amplitude prior has no defined evidence normalization. In a rank-one toy pair, integrating a common Gaussian amplitude over the conditional likelihood directly yields the same normalized bivariate density as the covariance model. VAL-UNIFIED-001 checks this identity at fixed nonzero variance.

**Implement.** Factor \(D\), whiten data and \(FE^{1/2}\) by triangular solves, and obtain \(\lambda_j\) as squared singular values of the latter. Accumulate \(\log(1+\lambda_j)\) stably with \(\mathrm{log1p}\). This approach uses a narrow \(m\times p\) factor when \(p\ll m\). Time/frequency-dependent covariance can be stacked across bins. Binwise multiplication of densities requires block independence. Estimation or marginalization of the noise and signal hyperparameters introduces another inference stage.

**Count observed coordinates in the density.** Two detectors with \(N\) real coefficients each produce a marginal over \(2N\) real observations, even if they share only \(N\) latent signal coefficients. Its denominator is \((2\pi)^N\sqrt{\det C}\). Using \((2\pi)^{N/2}\sqrt{\det C}\) gives total mass \((2\pi)^{N/2}\), including in the zero-signal limit. A common multiplicative factor cancels between two likelihoods only if both use that same factor and data measure. VAL-COV-001 checks the total mass for four observed coordinates. REVIEW-GAUSSIAN-CONVENTIONS records the editions examined for the wavelet example. [Cornish & Romano, arXiv v2, Eqs. (28)–(33)](https://arxiv.org/abs/1305.2934v2)

**Source scope.** Cornish and Romano give the common real scalar example in Eqs. (1)–(7), pp. 1–2 and general convolution and inverse in Eqs. (25)–(27), p. 3. The characteristic-function argument, singular-prior extension and whitened mode comparison above are independent derivations. The full model's ability to separate astrophysical covariance from environmental covariance depends on the admitted noise family. [Versioned source](https://arxiv.org/abs/1305.2934v2)

## Analysis workflows

- [Report candidates, sensitivity and upper limits in a gravitational-wave analysis](methodology/REPORTING.md)
- [Estimate an isotropic stochastic background across baselines](methodology/SGWB-ISOTROPIC.md)
