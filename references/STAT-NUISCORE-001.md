---
id: "STAT-NUISCORE-001"
title: "Efficient weak-signal scores in a nuisance tangent space"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Remove nuisance directions from a weak-signal score and recognize when an astrophysical perturbation can be reproduced to first order by changing the noise model."
aliases: ["efficient score", "score test", "local power", "Schur complement", "nuisance tangent space", "local asymptotic normality"]
prerequisites: ["STAT-ROBUST-001", "PE-FISHER-001"]
related_concepts: ["STAT-SANDWICH-001", "NET-RANK-001"]
sources: ["PAPER-ALLEN-2002", "PAPER-JK-2012"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Efficient weak-signal scores in a nuisance tangent space

In a regular differentiable family with real signal coordinate \(a\) and finite-dimensional nuisance vector \(\eta\), evaluate the per-observation score \((U_a,U_\eta)\) at the fixed null. Endow zero-mean scores with the inner product \(E_0[UV]\). The least-squares projection of \(U_a\) on nuisance scores solves \(b I_{\eta\eta}=I_{a\eta}\), where \(I\) is the null score covariance. The efficient score and information are
\[
 U_{\rm eff}=U_a-I_{a\eta}I_{\eta\eta}^{-1}U_\eta,\qquad
 I_{\rm eff}=I_{aa}-I_{a\eta}I_{\eta\eta}^{-1}I_{\eta a}.
\]
This assumes identifiable nuisance directions and a nonsingular nuisance Gram matrix. Redundant nuisance coordinates can first be removed by choosing a basis for their score span. The projection makes the residual orthogonal to every nuisance score and insensitive in mean to an infinitesimal nuisance displacement at the null. Allen et al. derive the weak-signal likelihood derivative for specified noise; Jaranowski and Królak discuss projected Fisher information. This entry combines the two arguments in a regular local experiment. [Allen et al., v2, §II.A](https://arxiv.org/abs/gr-qc/0105100v2) · [Jaranowski & Królak, §4.2, Eqs. (73)–(77)](https://doi.org/10.12942/lrr-2012-4)

For \(n\) iid regular observations with square-integrable scores, the normalized score sum \(\Delta_n=n^{-1/2}\sum_i U_i\) has an asymptotically Gaussian null law. In a locally asymptotically normal experiment, log likelihood at parameter offset \(h/\sqrt n\) relative to the null is \(h^T\Delta_n-h^TIh/2+o_P(1)\). Maximizing this quadratic over local nuisance shifts at both hypotheses leaves the efficient score. For local signal \(h_a/\sqrt n\), the standardized efficient sum has mean shift \(h_a\sqrt{I_{\rm eff}}\) in the limiting experiment. The squared statistic has asymptotic \(\chi^2_1\) under a two-sided regular null; a positive-direction score uses one tail. Profile likelihood, score and Wald tests can share this first-order limit with regular consistent fits. They can diverge at finite sample size, with a boundary, or under a waveform direction identifiable only under signal.

In one fixed real whitened record \(x\sim N(au+B\eta,I)\), \(U_{\rm eff}=u^T(I-P_B)x\) and \(I_{\rm eff}=\|(I-P_B)u\|^2\). The projected sum is exactly Gaussian here. At \(u\in\mathrm{col}(B)\) every effect of \(a\) can be absorbed into the nuisance mean and the denominator vanishes. Near this condition a high raw matched-filter SNR may coexist with little power after accounting for a freely fitted common-mode disturbance. Training noise independently can constrain \(\eta\) and hence change the block information matrix; profiling on the candidate and fixing an external calibration define different experiments. With an infinite-dimensional nuisance model, projection uses the closure of its legitimate tangent space; constructing that space for real detector drift is an additional modeling task.
