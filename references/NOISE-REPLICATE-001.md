---
id: NOISE-REPLICATE-001
title: Sensor self-noise and the information in colocated replicas
domain: noise-subtraction
status: analytically reviewed
summary: Separate a common environmental component from independent readout noise
  and quantify the limit set by common sensor noise.
aliases:
- replicate witnesses
- common-mode self-noise
- errors in variables
- instrument floor
prerequisites:
- NOISE-WITNESS-001
related_concepts:
- NOISE-MARGINALSENSOR-001
sources:
- PAPER-KOLEY-ADAPTIVE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Sensor self-noise and the information in colocated replicas

At one fixed interior frequency let x_i=s+u+ε_i for P calibrated colocated sensors. Here s is the desired environmental wave coefficient, u a common readout disturbance and ε_i independent readout noise. All components are zero mean and mutually uncorrelated, with powers S,U,N respectively in the same one-sided convention. Assume the target is y=a s. Equal calibration and noise symmetry make the mean witness sufficient for the optimal linear estimate; difference channels contain ε alone. The transfer from the mean is a S/(S+U+N/P). Its residual is

    R_P = |a|² S (U+N/P)/(S+U+N/P).

The output units match the target PSD. When U=0 and N/P≪S, R_P approaches |a|²N/P and independent self-noise averages down. For nonzero U the many-sensor limit is positive. P→∞ eliminates ε, yet observations only identify s+u at this site without an independent model or channel. Under a linear Gaussian assumption R_P is also conditional variance; with general fields it is a linear prediction result.

Agreement between many witnesses can therefore arise from a common instrument artifact. From witness-only covariance under these assumptions one can estimate N from diagonal minus off-diagonal power; all off-diagonal terms see S+U, so arbitrarily many replicas cannot split S and U. Different spatial coupling, a calibrated injection or independent readout electronics can introduce new information. A nonzero uncorrelated part of y adds another irreducible term. If the witness itself contains astrophysical strain the target model must also include the signal transfer; residual power alone does not quantify detection efficiency.

Koley et al. v1 §III, Eqs. (10)–(13), analyze sensor-noise contributions and the high-signal independent identical-sensor case. The finite-noise/common-mode expression and covariance identifiability check are independent extensions. [Inspected manuscript](https://arxiv.org/abs/2404.13170v1)
