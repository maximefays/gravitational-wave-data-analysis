---
id: TF-BOXSCALE-001
title: Window occupancy, overlap and weak-signal excess-power gain
domain: signal-processing
status: source-reviewed
summary: Relate a multiscale box statistic to track filling fraction and compute its
  correlation under overlapping placements.
aliases:
- HACR box size
- overlapping box averages
- occupancy loss
prerequisites:
- TF-ATOMS-001
related_concepts:
- TF-GRAM-LAW-001
- BURST-HYSTERESIS-001
sources:
- PAPER-GAIR-HACR
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Window occupancy, overlap and weak-signal excess-power gain

Let a box A contain N independently whitened powers, each of stationary mean μ and variance v. For the box average, the null mean is μ and the variance is v/N. If m cells receive an additional mean power e each, the displacement in null standard deviations is m e/√(Nv). For uniform rectangular signal support, enlarging the box inside the bright patch improves this displacement as √N. Once the box contains the source, further enlargement decreases it as 1/√N. A thin diagonal track can occupy m≪N cells even when a large square encloses most of its duration. This displacement is a first-moment diagnostic; detection at a specified tail also depends on the alternative distribution. Gair and Jones use dyadic time and frequency box sizes, overlapping placements and averages before applying HACR. [§III.A.1, Eq. (3.1), inspected edition](https://arxiv.org/abs/gr-qc/0610046v2)

With iid input, two averages on A and B have covariance v |A∩B|/(|A||B|), hence correlation |A∩B|/√(|A||B|). Moving an N-pixel one-dimensional box by one pixel gives correlation (N−1)/N. More generally with a power covariance matrix V, normalized indicator vectors w_A,w_B give covariance w_Aᵀ V w_B. For zero-mean proper-complex Gaussian coefficients, Vᵢⱼ is the squared magnitude of coefficient covariance, before further binning. An average across two overlapping boxes therefore does not gain precision as if their observations were distinct.

Anisotropic resolution can improve occupancy for nearly horizontal tracks but can merge neighbouring harmonics across frequency. Define box sizes in both seconds and hertz, and apply all tested placements, scales and final area requirements during calibration. Compare with a shape-matched track integral at the same event threshold after paying for its larger geometry search.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0610046v2)
