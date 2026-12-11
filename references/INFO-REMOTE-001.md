---
id: "INFO-REMOTE-001"
title: "Remote source coding and irreducible measurement error"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Split expected target reconstruction error into a measurement floor and a rate-limited encoding loss on the conditional mean."
aliases: ["indirect rate distortion", "remote source coding", "compress and estimate", "conditional mean", "orthogonality principle"]
prerequisites: ["INFO-RATEDIST-001"]
related_concepts: ["INV-REG-001", "INFO-SCORECOMP-001"]
sources: ["PAPER-SONG-2017"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Remote source coding and irreducible measurement error

Let latent signal S and measurement X be jointly distributed, with square-integrable S. An encoder observes X and emits a code Z; a decoder returns \(g(Z)\). Under \(S-X-Z\), orthogonality of conditional residuals gives
\[
 E\|S-g(Z)\|^2=E\|S-m(X)\|^2+E\|m(X)-g(Z)\|^2,\quad m(X)=E[S|X].
\]
The first term is a physical observation floor for this prior and squared loss, present even with unlimited rate. An unconstrained encoder can form \(m(X)\) first and spend its code budget on the second term. Compressing X to minimize measurement-space MSE and then estimating S generally solves a different problem. [Song et al., v1, §§II–III, Propositions III.1–III.3](https://arxiv.org/abs/1707.00420v1)

For \(X=AS+N\) with independent centered real Gaussian S,N and covariances \(C_S,C_N\), \(m=C_S A^T(AC_SA^T+C_N)^{-1}X\). The floor is \(\operatorname{tr}(C_S-\operatorname{Cov}(m))\), and the compressible variances are the eigenvalues of \(\operatorname{Cov}(m)\). The project uses unnormalized squared norm; apply a per-coordinate denominator before comparing the source's numerical distortion expression. Singular prior or data directions require restriction to their support. A source component in the measurement null space can still be partially predicted through prior correlation with a measured component. Such a prediction is prior-dependent and has nonzero residual uncertainty unless the dependence is deterministic.

In the scalar case \(X=S+N\) with variances s,n, the posterior mean variance is \(s^2/(s+n)\) and the floor is \(sn/(s+n)\). At rate R bits per iid draw the target distortion is therefore \(sn/(s+n)+[s^2/(s+n)]2^{-2R}\). At zero rate this gives s, and at infinite rate it gives the conditional variance. A vector measurement containing a large independent witness-noise component can waste rate under a measurement-only distortion, even if a remote-target code discards it immediately. This transfer concerns waveform MSE under a specific signal prior. A posterior mean may vanish for two opposite phase possibilities while their joint likelihood strongly supports a signal. A detector can need aspects of the conditional distribution that are absent from its mean.
