---
id: FAIL-FFT-DOF-001
title: Counting two members of a conjugate pair as independent
summary: A real strain channel contributes one independent complex interior bin for each positive and negative frequency pair.
sources: [PAPER-CHATTERJI-2006]
related_concepts: [NET-NULL-001, STAT-GAUSS-001]
---

For a real time series \(z_{-k}=z_k^*\). Consider one proper interior-bin variate with unit complex variance. Summing its power and its conjugate gives \(S=2|z_k|^2\). It has expectation 2 and variance 4. Two independent unit complex pixels would give the same expectation and variance 2. Thus checking only average energy misses the calibration error. Count positive interior bins once and handle DC and Nyquist as real variables; if working in the full spectrum, carry the exact dependence and weights. Check the variance and tail of the actual code's statistic. A nontrivial window additionally couples distinct interior frequencies, so one-sided storage alone does not ensure independence. See the transform convention in notation.md and the distinction between the formal sum in Eq. (24) and the paper's positive-bin simulation. This counterexample is analytic. [Chatterji et al., II.C–D](https://arxiv.org/abs/gr-qc/0605002v2)
