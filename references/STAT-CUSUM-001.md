---
id: "STAT-CUSUM-001"
title: "A likelihood scan with a persistent unknown change time"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Recover the CUSUM recursion from a maximum over change times and specify the minimax delay and false-alarm criteria."
aliases: ["Page CUSUM", "quickest change detection", "Lorden delay", "average run length"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["STAT-SHIRT-001", "STAT-SEQGLR-001"]
sources: ["PAPER-VEERAVALLI-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# A likelihood scan with a persistent unknown change time

At discrete time \(t\) suppose independent observations have density \(f_0\) until an unknown first changed sample \(k\), and \(f_1\) from \(k\) onward. A candidate sustained change has log ratio \(\sum_{j=k}^t\ell_j\) with \(\ell_j=\log[f_1(X_j)/f_0(X_j)]\) in nats. The maximum over all onset times through \(t\), augmented by an empty segment, satisfies \(W_0=0,\ W_t=\max(0,W_{t-1}+\ell_t)\). Indeed each nonempty candidate either extends yesterday's accumulated evidence or starts today. The rule \(T_b=\inf\{t: W_t\ge b\}\) needs one scalar beyond the incoming observation. A nonzero head start defines a different stopping rule. [Veeravalli & Banerjee, arXiv v1, §IV, Eqs. (41)–(53)](https://arxiv.org/abs/1210.5552v1)

Let \(E_\infty T\) measure mean run length in samples when no change ever occurs. At sample spacing \(\Delta t\), the corresponding mean waiting time is \(\Delta t E_\infty T\). For fixed threshold and iid regenerative restarts, its reciprocal is the long-run alarm rate per second. Lorden's criterion penalizes the largest conditional expected delay over deterministic onsets and essential-worst prechange histories. With first changed sample \(k\), one convention uses \(\sup_k\operatorname{ess\,sup} E_k[(T-k+1)^+|\mathcal F_{k-1}]\). The cited chapter uses a zero-at-immediate-detection delay and notes the convention difference. For fully specified iid laws the classical CUSUM is optimal in the Lorden formulation with its matching false-alarm constraint. The drift under persistent change is \(D(f_1\Vert f_0)>0\); at large thresholds the leading delay scale is \(b/D\) under suitable moment and overshoot control.

**Holding the observed experiment fixed.** For real whitened scalar \(N(0,1)\) versus \(N(a,1)\), \(\ell=ax-a^2/2\) has expected values \(\mp a^2/2\) under the two states. A transient lasting \(L\) samples provides expected log evidence \(La^2/2\) across its true interval. Once it ends, the drift turns negative. A persistent-change optimality theorem gives no guarantee of crossing before the event ends. Independent mismatched real templates with opposite signs can even give negative drift during a genuine event. Estimate the relevant performance as delay or probability of detection *within the allowed interval*, retaining the chosen horizon, reset policy, state stratification and background fitting. Optional stopping is built into this statistic. A fixed-sample likelihood threshold needs recalibration for it.
