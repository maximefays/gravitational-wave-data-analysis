---
id: FAIL-COV-001
title: Finite PSD training inflates a nominal exponential tail
summary: A known-variance noise model underestimates the tail when a proper complex sample is divided by a noisy independent variance estimate.
sources: [PAPER-CHATTERJI-2006]
related_concepts: [STAT-GAUSS-001, NET-PROJ-001]
---

A fitted variance in the denominator introduces chance small denominators. With four independent proper complex training samples, known zero mean and a new noise-only bin, the scaled energy has survival \((1+t/4)^{-4}\). Choosing \(t=\ln100\) as a nominal 1% threshold produces \(4.669\%\) false alarms. VAL-NET-001 measures \(4.608\%\). Check tail counts and effective training sample support in off-source data. If the training model is justified, use its finite-sample law or fit the complete pipeline background. Longer training reduces variance while potentially averaging over nonstationarity.

The scalar result is independently derived in STAT-GAUSS-001. Multichannel covariance estimates, a median PSD or overlapping Welch segments need their own distribution. The cited paper trains its whitener on an off-candidate interval; the four-sample example is our diagnostic. [Chatterji et al., III.D](https://arxiv.org/abs/gr-qc/0605002v2)
