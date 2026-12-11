---
id: "CBC-METRIC-001"
title: "Template mismatch as a projected metric"
domain: "compact-binaries"
status: "analytically reviewed"
summary: "Construct the local template-bank distance after removing extrinsic time and phase and distinguish mismatch from parameter covariance."
aliases: ["template-bank metric", "ambiguity function", "minimal match"]
prerequisites: ["STAT-MATCH-001", "PE-FISHER-001"]
related_concepts: ["CBC-COVER-001", "NET-TIMING-001"]
sources: ["PAPER-OWEN-1996"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Template mismatch as a projected metric

For normalized real templates \(u(\lambda,\alpha)\) in the noise-weighted Hilbert space, let \(\lambda\) denote intrinsic parameters and \(\alpha\) analytically optimized extrinsic ones. Since \((u,u)=1\), differentiation gives \((u,\partial_i u)=0\) and \((u,\partial_i\partial_j u)=-(\partial_i u,\partial_j u)\). The match deficit at nearby parameters is therefore \(1-(u,u+du+\cdots)\simeq\frac12 G_{ij}\Delta\theta^i\Delta\theta^j\), \(G_{ij}=(\partial_i u,\partial_j u)\). Minimizing over extrinsic offsets takes the Schur complement: \(g=(G_{\lambda\lambda}-G_{\lambda\alpha}G_{\alpha\alpha}^{-1}G_{\alpha\lambda})/2\). Singular extrinsic directions require a projection onto their actual span. Dimensions of each element are inverse products of parameter units, leaving mismatch dimensionless.

For a fixed amplitude spectrum and phase model \(\Psi(f;\lambda)\), a small phase error is weighted by normalized template power over PSD. Free phase removes the constant function and a free arrival removes the linear-frequency function. The remaining half weighted mean-square phase error is the intrinsic mismatch. An intrinsic parameter changing only an overall epoch has zero projected metric even if its unprojected phase derivative is large. Owen's positive-sign Fourier kernel reverses phase conventions relative to the project. Consistently conjugating the template preserves the mismatch norm.

The matrix controls a loss in expected recovered SNR normalized to optimal SNR. Statistical information for parameter estimation at high SNR carries an extra \(\rho^2\) factor and depends on priors or search boundaries; confusing these uses yields an amplitude-dependent bank spacing. Non-smooth termination frequencies and large offsets can invalidate a quadratic expansion. A globally degenerate second branch is also invisible in a local metric. Evaluate exact matches where waveforms terminate or the bank curves rapidly. [Owen, v1, Sec. II, Eqs. (2.10)–(2.16)](https://arxiv.org/pdf/gr-qc/9511032v1)
