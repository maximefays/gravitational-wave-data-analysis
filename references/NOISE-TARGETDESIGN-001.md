---
id: NOISE-TARGETDESIGN-001
title: Designing sensor precision for one physical functional
domain: noise-subtraction
status: analytically reviewed
summary: Identify when a chosen array can estimate gravitational acceleration despite
  an unidentified nuisance field.
aliases:
- c-optimal design
- estimability
- goal-oriented sensor placement
- Schur complement design
prerequisites:
- NOISE-DOPT-001
related_concepts:
- NOISE-KRIGFUNCTION-001
sources:
- PAPER-JOSHI-SENSOR
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Designing sensor precision for one physical functional

For a fixed deterministic field parameter vector θ and a specified acceleration target cᵀθ, Gaussian linear measurements y=Aθ+ε with independent properly weighted rows have information J=AᵀA. An unbiased linear estimator wᵀy exists exactly if Aᵀw=c. If c lies outside the row space, there is v in ker A with cᵀv≠0; θ and θ+v induce the same measurements and predict different accelerations. If c is estimable, the least-variance such estimator has w=A J†c and variance cᵀJ†c. For fixed sensor standard deviations and full rank this is a directionally normalized error with physical units of target squared.

For a design with weighted information J(z), the block matrix with first row blocks J(z), c and second row blocks cᵀ, t is positive semidefinite exactly when c lies in range J(z) and t≥cᵀJ(z)†c. This supplies a convex-relaxation certificate even for a singular nuisance direction. It also exposes a pitfall: substituting the pseudoinverse without the range check gives zero apparent variance for a completely unmeasured target. A prior can fill the gap, changing the estimand's uncertainty interpretation.

For two sites with response vectors e₁ and e₂, one rational single-sensor design for target θ₁ uses the first site. It has zero determinant for the whole field but measures the target with finite variance. Rotating the target by ninety degrees reverses the selection. Trace, determinant and strongest sensor-target coherence are different objective functions. Use a weighted set of frequency-dependent target directions when the measured acceleration combines mass motions; state how the frequency-specific risks are integrated. Joshi and Boyd, §V.E, treat linear functions of the unknowns. The singular range test and two-site counterexample are direct extensions. [Journal article at author's site](https://web.stanford.edu/~boyd/papers/pdf/sensor_selection.pdf)
