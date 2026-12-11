---
id: NOISE-ROBUSTDESIGN-001
title: Array design across uncertain propagation models
domain: noise-subtraction
status: analytically reviewed
summary: Specify the field models covered by an array-design guarantee and identify
  designs that cannot distinguish even one of them.
aliases:
- robust design
- worst-case placement
- propagation uncertainty
prerequisites:
- NOISE-DOPT-001
related_concepts:
- NOISE-PSARRAY-001
sources:
- PAPER-JOSHI-SENSOR
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Array design across uncertain propagation models

Let J_s(z) be the information matrix for scenario s (e.g. azimuth distribution, polarization mix or uncertain sensor response) at fractional sensor weights z with a fixed budget. A finite-scenario worst-case determinant design maximizes t subject to t≤log det J_s(z) for every s. Each constraint is a concave hypograph when the scenario matrix is affine in z and positive definite. The fractional optimum bounds the discrete worst-case optimum from above; a physical array evaluated in every scenario gives a lower bound. If a direction is never observed under some s, a full-field unregularized determinant score is minus infinity regardless of the quality in the other scenarios. State whether prior information or a narrower target resolves this impossibility.

Consider one scalar parameter and a choice of one witness. In two known propagation states, the first witness has information (100,0.01) and the second (1,1). The design maximizing mean information under equal state probabilities selects the first; the guaranteed minimum selects the second. Averaging information matrices over states models a different experiment when many independent measurements actually experience both known states. If one unknown state persists over an entire run, the expected precision and expected estimation variance also differ because inversion is nonlinear. The worst-case guarantee covers only the declared uncertainty set.

For a GW site, a family built by perturbing seismic wave speeds at fixed coupling may exclude localized disturbances, correlated self-noise and calibration drift. Treat those omissions as model restrictions. Compare the optimization objective with the physical residual and causal response required at the target. Joshi and Boyd §V.F formulate robust sensor selection for uncertain responses. The finite-state example and distinction between block-persistent and repeated states are independent. [Journal article at author's site](https://web.stanford.edu/~boyd/papers/pdf/sensor_selection.pdf)
