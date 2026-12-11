---
id: "CBC-VETOPOWER-001"
title: "Noncentral consistency statistics for mismatched signals"
domain: "compact-binaries"
status: "analytically reviewed"
summary: "Bound the expected frequency-residual power when a real signal misses a matched-filter template, including loud-signal veto failures."
aliases: ["mismatch noncentrality", "signal consistency bias", "glitch rejection"]
prerequisites: ["CBC-BANDCHI-001", "CBC-METRIC-001"]
related_concepts: ["BURST-VETO-001"]
sources: ["PAPER-ALLEN-2005-CHI"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Noncentral consistency statistics for mismatched signals

Let \(\mu_j=E z_j\) be the actual mean complex band outputs in the unit-quadrature convention and \(\mu=\sum_j\mu_j\). With the fixed equal-band independent Gaussian experiment, the band consistency statistic has a noncentral \(\chi^2_{2p-2}(\lambda)\) law with \(\lambda=p\sum_j|\mu_j-\mu/p|^2\). Hence \(E X=2p-2+\lambda\). Mismatch in total amplitude alone is absorbed by the fitted total response. A distortion that rearranges contributions among bands changes \(\lambda\); multiplying signal amplitude by two multiplies this noncentrality by four. A fixed veto threshold tuned on quiet matched signals can thus reject loud astrophysical events.

In whitened signal geometry, the in-band quadratures decompose into a two-real-dimensional span of full-template amplitude/phase and its orthogonal residual span. Let \(\rho_{\rm opt}^2\) be squared norm of the true signal, and \(M\) its phase-optimized amplitude match to the tested template at the specified time. The projected residual power satisfies \(0\le\lambda\le\rho_{\rm opt}^2(1-M^2)\), by Pythagoras and contraction of orthogonal projection. For small mismatch \(m=1-M\) the upper bound is approximately \(2m\rho_{\rm opt}^2\). The bound need not be tight. A perturbation entirely outside both the band-quadrature span and the template reduces the normalized match without adding band residual power. For a second construction move mean response \(+a\) to one band and \(-a\) to another, keeping \(\mu\) fixed: the total recovered SNR remains fixed while \(\lambda\) increases by \(2p|a|^2\) when other residuals initially vanish.

This bound applies to fixed templates and known PSD. Conditional distributions of the loudest recovered template and empirical glitch rankings require their own calibration. Comparing two vetoes at the same numerical veto cut can hide different false-alarm and population recovery rates. A useful evaluation holds search FAR fixed and varies mismatch independently of amplitude. [Allen, v2, Sec. VI, Eqs. (6.14)–(6.26), and Sec. VII](https://arxiv.org/pdf/gr-qc/0405045v2)
