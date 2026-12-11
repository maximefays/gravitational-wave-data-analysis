---
id: NOISE-PREVIEW-001
title: Preview time, spatial propagation and sensor placement
domain: noise-subtraction
status: analytically reviewed
summary: Determine whether a physically upstream sensor increases useful warning time
  for the field one intends to cancel.
aliases:
- preview sensing
- propagation delays
- causality
- spatial diversity
prerequisites:
- NOISE-CAUSAL-001
related_concepts:
- NOISE-ARRAY-001
sources:
- PAPER-COREY-CAUSAL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Preview time, spatial propagation and sensor placement

A placement compared only by magnitude coherence can obscure a critical sign. Let a nondispersive plane disturbance along direction n reach position r at time t₀+n·r/v. A spatial witness a distance b upstream on that ray measures a copy b/v seconds before the target. For a required processing and actuation delay Δ, exact feedforward of that particular coherent component is possible only when the information arrives early enough, apart from whatever can be predicted from its own past. Delaying a computation offline changes this constraint. The relevant speed is the propagation speed of the disturbance being witnessed. A gravitational response to a distributed seismic field can also couple to sources away from the test mass, which invalidates a single-ray arrival model.

Independently, let w_t be white and suppose z_up(t)=w_(t+1) and z_down(t)=w_(t−1) in unit sample intervals. Both spectra have unit coherence with w_t. With zero processing delay, the earlier witness supplies w_t using its previous sample. The later one supplies no linear predictive information about w_t. Reverse the propagation direction and the preferred location reverses. For a colored disturbance, a late sensor may still predict time-correlated fluctuations. Deciding the improvement by a geometric time inequality alone would miss this effect. NOISE-CAUSAL-001 expresses the amount in the lag-energy distribution of innovations.

Corey et al. §§2–4 analyze geometry and spectral diversity of causal arrays and demonstrate delay-dependent behavior in acoustics. A site-specific GW application needs the direction distribution, frequency-dependent phase, sensor/processing delays and target transfer, along with a stated lookahead budget. A seismometer physically near a test mass can be excellent for retrospective subtraction yet ineffective for a narrowly constrained feedforward action. The one-sample construction is an analytical transfer to a single propagating mode. [Inspected manuscript](https://arxiv.org/abs/1808.00082v1)
