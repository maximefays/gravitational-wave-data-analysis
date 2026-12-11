---
id: FAIL-ADAPTIVE-NUMERATOR-001
title: Fitting a predictive numerator on the sample it scores
summary: An in-sample unit-normal predictive fit can produce an infinite null mean for a nominal e-value.
sources: [PAPER-WASSERMAN-2020]
related_concepts: [STAT-SPLITLR-001, STAT-ANYTIME-001, STAT-SEQGLR-001]
---

Let the null be a single real standard normal observation X. The unit-variance normal density with mean fitted as X, evaluated at that same X, is constant. Dividing by the null density gives exp(X²/2). Its mean under the null is infinite because multiplying by the normal density leaves a positive constant over the real line. The unnormalized ratio therefore fails the very first moment check required by the e-value guarantee. A familiar parametric model for each fixed mean does not make the data-dependent predictive density normalized.

Trace which samples determined the numerator, the denominator, and next-step weights. A fit frozen from an independent record restores a density with fixed integral on the scored sample; a predictable sequential conditional likelihood does so when history dependence is modeled accurately. Splitting a short signal reduces useful integration time. Alternatively a fully calibrated ordinary GLR can use the full fit, with its own trial and stopping law. [Wasserman et al., v4, Theorems 3 and 9](https://arxiv.org/abs/1912.11436v4)
