---
id: ML-SBC-001
title: Data-dependent simulation-based calibration ranks
domain: machine-learning
status: analytically-checked
summary: Construct a diagnostic that can detect a posterior estimator which ignores
  the measured strain.
aliases:
- posterior ranks
- simulation-based calibration
- SBC
- joint likelihood diagnostic
prerequisites: []
related_concepts:
- ML-FLOW-001
- BAYES-EVID-001
sources:
- PAPER-MODRAK-SBC
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Data-dependent simulation-based calibration ranks

Generate θ* from the stipulated population prior and d from the measurement model at θ*. Draw M independent θ_m from the fitted posterior conditional on the same d. Fix a scalar test quantity g(θ,d), for example the network residual energy. Under an exact posterior θ* and θ_m are exchangeable given d. With continuous g the number of draws below the truth is uniform on the integers from zero through M, also conditional on d. For ties, randomize the truth's position uniformly among all tied positions. Dependent sampler draws require their own assessment of effective independent sampling. Using a different dataset for g(θ*,d) than for g(θ_m,d) changes the test.

**An estimator which ignores every measurement.** Draw θ* uniformly from {−1,+1} and set d=θ* with no measurement error. A broken sampler outputs independent prior draws. Its marginal is the prior and the randomized rank of g(θ,d)=θ is uniform across datasets. Its conditional inference fails completely. Take g(θ,d)=1{θ=d} and M=1. The truth has g=1. With probability one half the sampler has g=0 and the truth necessarily ranks second. Otherwise there is a tie. Hence P(rank=1)=3/4, versus 1/2 for the correct posterior. The calculation distinguishes the test quantity from the number of draws. A flat histogram for a particular marginal establishes a necessary calibration property only.

The same logic permits prespecified bins defined by measured d. Binning on θ* selects the truth by a rule which does not select the posterior draws. Even a perfect Bayesian posterior can have nonuniform ranks within such a bin. Use strain-conditioned groups to diagnose an estimated posterior, truth-conditioned injections to ask frequentist coverage questions, and report which population generated the draws. Inference on simulations validates the computation relative to that simulator. Witness leakage, incorrect noise, or a missing waveform family in nature may still dominate performance.

**Evidence.** Manuscript §3 Theorems 1, 4 and 7, §4 and Appendix B. The discrete example and tie calculation are independent. [Inspected manuscript](https://arxiv.org/abs/2211.02383v3)
