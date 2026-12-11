---
id: "STAT-CONE-001"
title: "Likelihood-ratio geometry at boundaries and singularities"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Derive the local null statistic from a difference of Gaussian distances to feasible tangent cones and locate failures of parameter-counting rules."
aliases: ["tangent-cone LRT", "chi-bar-square", "Chernoff regularity", "boundary testing", "singular likelihood"]
prerequisites: ["INFO-DQM-001"]
related_concepts: ["STAT-NUISCORE-001", "STAT-SPLITLR-001"]
sources: ["PAPER-CHEN-MOUSTAKI-2020"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Likelihood-ratio geometry at boundaries and singularities

In a regular ambient experiment with identifiable true parameter and positive-definite Fisher matrix I, compare nested feasible parameter sets. At the null truth take their tangent cones \(T_0\subseteq T_1\), and transform them to \(C_j=I^{1/2}T_j\). Under local quadratic likelihood, estimator consistency and the source's tangent-set regularity conditions, twice the log GLR converges to
\[
 \inf_{u\in C_0}\|Z-u\|^2-\inf_{u\in C_1}\|Z-u\|^2,\qquad Z\sim N(0,I_d),
\]
where \(I_d\) is the identity in the whitened real score coordinates. Completing the square in \(v^TZ-\|v\|^2/2\) gives the formula. When both cones are nested linear spaces the difference is squared norm in the incremental orthogonal subspace, a chi-square with their dimension difference. A curved cone, a union of rays or a boundary produces another distribution. [Chen, Moustaki & Zhang, v2, Theorems 1–2 and conditions C1–C7](https://arxiv.org/abs/2008.03971v2)

For a point null versus the positive quadrant in two orthogonal unit-information coordinates the statistic is \((Z_1^+)^2+(Z_2^+)^2\), giving weights 1/4, 1/2, 1/4 on zero, chi-square one and chi-square two. Rotating a Euclidean quadrant relative to anisotropic Fisher information changes the *whitened* opening angle and hence these weights. A distinct two-template alternative that allows exactly one of two nonnegative amplitudes has a union of two rays. For orthogonal rays its statistic is \(\max[(Z_1^+)^2,(Z_2^+)^2]\), whose null CDF at \(x\ge0\) equals \(\Phi(\sqrt x)^2\). Both constructions use two axes, yet assign different probabilities to high scores.

A GW polarization amplitude/model-order test can place a component variance at zero and render its direction unidentified. Writing a Fisher inverse in those unconstrained coordinates can fail. The source embeds a singular submodel in a regular ambient probability model when possible. A new search with a continuum of sky directions, estimated colored covariance and a variable-dimensional waveform dictionary needs a new identifiable embedding or a complete-search calibration. The cone result addresses local null distribution at a specified truth; behavior for nearby truths can be nonuniform across a singularity.
