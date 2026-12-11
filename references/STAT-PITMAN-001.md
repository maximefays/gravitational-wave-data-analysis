---
id: "STAT-PITMAN-001"
title: "Local asymptotic relative efficiency of competing weak-signal scores"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Compare sample sizes at fixed local power using slope-to-noise ratios and distinguish this criterion from a global FAR claim."
aliases: ["Pitman asymptotic relative efficiency", "efficacy", "local power", "sign test"]
prerequisites: ["INFO-DQM-001", "STAT-ROBUST-001"]
related_concepts: ["STAT-NUISCORE-001", "STAT-SCHEFFE-001"]
sources: ["PAPER-ALLEN-2002", "PAPER-CHEN-MOUSTAKI-2020"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Local asymptotic relative efficiency of competing weak-signal scores

In a regular iid scalar signal family with null score U and a fixed score function \(g(X)\) of null mean zero and variance \(v>0\), the derivative of \(E_a[g]\) at zero is \(c=E_0[gU]\) under justified differentiation. For local positive amplitude \(a=h/\sqrt n\), the standardized sum has limiting mean shift \(hc/\sqrt v\) and unit variance under the usual local central limit conditions. Relative to another fixed statistic its Pitman efficiency is the ratio of their squared standardized slopes, with signs oriented consistently. To match nontrivial local power at the same asymptotic size, a statistic with half the squared slope requires twice as many independent units. [Allen et al., v2, §II.A, weak-signal likelihood derivatives](https://arxiv.org/abs/gr-qc/0105100v2) · [Chen et al., v2, likelihood regularity before Theorem 1](https://arxiv.org/abs/2008.03971v2)

Cauchy–Schwarz bounds \(c^2/v\le E U^2\), with equality when g is proportional to the efficient score in this simple nuisance-free model. For real standard-normal location noise the efficient score is X. For the sign statistic, \(v=1\) and \(c=E|X|=\sqrt{2/\pi}\), giving efficiency \(2/\pi\). A binary sign transformation sacrifices Gaussian-amplitude information. Under an iid centered Laplace model of known scale b, the location score almost everywhere is \(\operatorname{sign}(X)/b\). The ordering reverses: the sign is efficient while the sample mean has squared slope \(1/(2b^2)\) compared with \(1/b^2\) for the sign. Both comparisons use fixed iid noise models and the same direction of weak amplitude.

A realistic waveform offers one observation per sample with different template weights and dependent colored noise. Any effective sample-size or triangular-array argument needs explicit covariance and a physical scaling of the template. With nuisance variation replace U by the efficient residual score when the competing rules are nuisance-orthogonal, or analyze size distortion directly. Optimizing over sky, duration or sign changes the local experiment. At a preassigned false-alarm probability tending to zero with n, the ordinary fixed-quantile local Gaussian approximation can be poor even if the efficiency calculation is algebraically correct. This local result neither guarantees robustness to large glitches nor predicts ranking for loud signals.
