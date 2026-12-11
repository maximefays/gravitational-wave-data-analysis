---
id: "STAT-TFILTER-001"
title: "Fourier-domain Student likelihoods and signal-dependent reweighting"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Derive an iteratively reweighted matched filter from a frequency-local latent precision model and identify where candidate-dependent weighting enters its ranking."
aliases: ["Student-t filter", "latent precision", "robust EM", "iteratively reweighted least squares", "PSD uncertainty"]
prerequisites: ["STAT-ROBUST-001", "DSP-WHITEN-001"]
related_concepts: ["PROB-SCATTER-001", "STAT-ACE-001"]
sources: ["PAPER-ROVER-2011"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Fourier-domain Student likelihoods and signal-dependent reweighting

For an interior bin in the physical Fourier convention take \(e=X_k-s_k(a)\) and nominal complex scale \(C_k=T S_k^{(1)}/2\). Under a Gaussian reference \(E|e|^2=C_k\). Suppose instead that conditional on dimensionless precision \(\lambda_k\), \(e\sim\mathcal{CN}(0,C_k/\lambda_k)\) with independent \(\lambda_k\sim\mathrm{Gamma}(\nu_k/2,\mathrm{rate}=\nu_k/2)\) between bins. Define \(q_k=2|e|^2/C_k\), the real two-quadrature Mahalanobis norm. Integration over precision gives a factor proportional to \((1+q_k/\nu_k)^{-(\nu_k+2)/2}\). Thus the profiled ranking compares a sum of logarithms across bins at the fitted signal to that under zero signal. Röver writes the Fourier amplitudes as raw DFTs, for which \(X_k=\Delta t\,\widetilde d_k\) and \(q_k=4\Delta t|\widetilde d_k-\widetilde s_k|^2/(N_t S_k^{(1)})\). This conversion applies only to interior complex bins. For finite \(\nu_k>2\), marginal noise variance is \(C_k\nu_k/(\nu_k-2)\); for \(\nu_k\le2\) it is infinite. Calling the nominal scale an expected physical PSD in either case changes the model. [Röver, v3, §III.A–C, Eqs. (28)–(32) and Appendix A](https://arxiv.org/abs/1109.0442v3)

**Derive the weights.** The conditional density contributes one factor of \(\lambda_k\) and an exponential with rate \(q_k/2\). The posterior precision has mean \(w_k=(\nu_k+2)/(\nu_k+q_k)\). For a real or complex linear amplitude model the EM update solves weighted least squares with metric \(w_k/C_k\) at the current residuals. Use an appropriate real parameter representation when amplitudes are physically real. Reevaluate the full marginal log likelihood for every candidate. A single residual fit under the null gives a frozen filter with a different objective. As \(\nu\to\infty\), \(w\to1\) and the Gaussian filter is recovered. A very loud unexplained bin instead contributes a weight approaching zero. A real instrument line and a true signal missing from the template can both incur this downweighting.

With a common precision for an entire group, the conditional real dimension becomes \(2K\) for \(K\) complex bins and the posterior mean becomes \((\nu+2K)/(\nu+\sum q_k)\). A large residual in one bin then suppresses the other bins in that group. Thus independent-bin and shared-texture models can have identical univariate marginals but different coherent detection rankings. Overlapping Fourier windows also challenge the independent conditional likelihood. The source compares searches with simulated signals in detector noise; that comparison uses specific data, waveforms and optimization choices. A monotone EM objective at the fitted amplitude does not establish a global optimum or a common FAR across noise epochs. The grouped extension is an analytical model comparison.
