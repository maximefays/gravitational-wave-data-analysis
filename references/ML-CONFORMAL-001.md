---
id: ML-CONFORMAL-001
title: Finite calibration and the resolution of conformal ranks
domain: machine-learning
status: analytically-checked
summary: Derive an operating-point guarantee from exchangeability and determine when
  finite calibration forces an uninformative decision.
aliases:
- split conformal
- exchangeable ranks
- marginal coverage
- outlier testing
prerequisites:
- ML-CFAR-001
related_concepts:
- ML-CFAR-001
- STAT-TRIALS-001
sources:
- PAPER-ANGELOPOULOS-BATES
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Finite calibration and the resolution of conformal ranks

Fix a score s(x,y) before looking at calibration outcomes. Large values mean that y is poorly explained at x. Sort the n calibration scores. At nominal error α use the k-th smallest, k=ceil((n+1)(1−α)), extending the list by positive infinity. Return all y with score below or equal to that cutoff. A continuous score puts the new true label at a uniformly random rank among n+1 exchangeable labeled cases. Exactly k ranks are accepted, including all ranks for k=n+1. Ties with inclusive acceptance can increase coverage. This argument also works with dimensionful residuals when all scores use the same units. It is the ranks that are dimensionless.

For a fixed noise-only search score where large means interesting, count calibration scores at least as large as the new one. Add one to the count and divide by n+1. Under exchangeability this is a conservative p-value for one new trial. If α<1/(n+1), the procedure cannot reject even a loud outlier. For repeated independent draws from a continuous null with CDF F, the conditional coverage of a fixed realized kth threshold is F(S_(k)), which for k≤n follows Beta(k,n+1−k) across calibration sets. This follows by transforming to uniform order statistics. Reuse of that same threshold couples decisions through its random coverage. Multiplying a per-trial guarantee by a nominal number of highly overlapping time windows supplies neither a distribution of loudest events nor an exposure in years.

**Choose the trial before scoring.** To assess a maximum over sky, paths and clustering, compute the same maximum on each exchangeable full block. Calibrating on individual pixels and testing on the maximum changes the ranked objects. Fix the score and preprocessing with separate training data. If a desired false-alarm probability would require more independent noise blocks than exist, report the rank resolution. A confidence set for source parameters from signal injections answers a different question from a p-value for noise.

**Evidence.** Manuscript Theorem 1, §§3.3 and 4.4, Proposition 3. The order-statistic and block-maximum interpretations above are independent checks. [Inspected manuscript](https://arxiv.org/abs/2107.07511v6)
