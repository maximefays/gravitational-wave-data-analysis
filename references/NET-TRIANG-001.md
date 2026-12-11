---
id: "NET-TRIANG-001"
title: "Network triangulation with a common unknown arrival time"
domain: "network-analysis"
status: "analytically reviewed"
summary: "Eliminate the common arrival epoch before turning timing precision into a local sky-area estimate."
aliases: ["arrival-time triangulation", "tangent-plane localization", "baseline geometry"]
prerequisites: ["NET-TIMING-001", "DET-RESP-001"]
related_concepts: ["NET-RANK-001", "NET-RECON-001"]
sources: ["PAPER-FAIRHURST-2009"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Network triangulation with a common unknown arrival time

Let \(t_a=t_0-r_a\cdot\Omega/c+e_a\), with positions relative to a common origin, covariance \(\Sigma_t\) in s² and \(W=\Sigma_t^{-1}\). Near a proposed direction, columns of \(B\in\mathbb R^{3\times2}\) form an orthonormal sky tangent basis. The timing design \(U_{a,:}=-r_a^TB/c\) has units s per local radian. Profiling a common epoch in the Gaussian timing likelihood produces the two-dimensional information matrix
\[
J=U^T[W-W\mathbf1(\mathbf1^TW\mathbf1)^{-1}\mathbf1^TW]U .
\]
This Schur complement extends the independent-clock case to known correlated errors. It annihilates any common change in time and makes \(J\) independent of position origin. For positive eigenvalues, a local Gaussian ellipse of probability \(p\) has small-angle solid angle \(\pi\chi^2_{2,p}/\sqrt{\det J}\) steradians. This area conditions on one local mode. Using it as the total credible area requires the relative mass of alternative solutions and an appropriate sky prior.

A single baseline supplies at most one independent relative time, giving an annulus under timing alone. Three noncollinear sites determine the projection onto their baseline plane; reflecting through that plane gives identical delays. A source in that plane loses one tangent direction to first order, so the Gaussian formula diverges and sphere curvature enters at the next order. A fourth noncoplanar site can resolve the reflection if its delay precision suffices. For finite baselines, any predicted delay larger than baseline length divided by \(c\) is physically impossible. Indiscriminately fitting independent Gaussian pairwise delays overcounts information: \(t_1-t_3=(t_1-t_2)+(t_2-t_3)\). Use independent differences with their induced covariance or the full timestamp model. Polarization and amplitude consistency yield additional localization information only under a signal model that couples measurements across sites. [Fairhurst, v2, Sec. 4, Eqs. (25)–(33)](https://arxiv.org/pdf/0908.2356v2)

## Analysis workflows

- [Follow a gravitational-wave alert with electromagnetic observations](methodology/MULTIMESSENGER-FOLLOWUP.md)
