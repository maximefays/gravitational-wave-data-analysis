---
id: NOISE-DOPT-001
title: Discrete sensor design and a computable confidence-volume bound
domain: noise-subtraction
status: analytically reviewed
summary: Bound what any array of a fixed size can measure under a specified linear
  parametric field model.
aliases:
- D-optimal design
- log determinant
- convex relaxation
- sensor thinning
prerequisites:
- PE-FISHER-001
related_concepts:
- NOISE-ARRAY-001
sources:
- PAPER-JOSHI-SENSOR
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Discrete sensor design and a computable confidence-volume bound

Suppose independent real unit-variance sensor errors perturb y_i=a_iᵀθ+ε_i, after division by each calibrated sensor noise standard deviation. For a chosen subset S, J_S=Σ_{i∈S}a_i a_iᵀ is its information matrix. With Gaussian errors and full column rank, the estimator covariance is J_S⁻¹, and a fixed-probability confidence ellipsoid has volume proportional to det(J_S)^(−1/2). Choose k actual sensors to maximize log det J_S. If physical components of θ have distinct units, compare the dimensionless determinant ratio to one common positive definite reference information matrix, or work in physically declared normalized coordinates.

Let each sensor have a fractional weight z_i in [0,1] with Σz_i=k. The relaxed objective log det Σ z_i a_i a_iᵀ is concave in z on positive definite designs. If U is its optimum and L the score of any realizable full-rank subset, then L≤opt_discrete≤U. Consequently the selected confidence volume divided by the best possible volume lies between one and exp((U−L)/2). Rounding a relaxed solution can collapse rank; checking the rounded information matrix is essential before quoting a finite gap. Sensor replicas or multisite repeated measurements require their actual dependence model.

For a vector response field, a near-optimal determinant controls a global volume, while the error variance for a particular gravity projection cᵀθ is cᵀJ_S⁻¹c. A determinant certificate cannot guarantee that quantity is small. A prior precision can regularize a singular J, in which case the reported volume is prior-conditioned. Joshi and Boyd, §§II–III, especially Eqs. (7), (9) and the upper/lower bounds after (9). The volume-ratio formula follows independently by exponentiating the score gap. [Journal article at author's site](https://web.stanford.edu/~boyd/papers/pdf/sensor_selection.pdf)
