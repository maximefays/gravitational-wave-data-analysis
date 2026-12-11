---
id: FAIL-SUBSPACE-001
title: Projecting onto a signal before removing fitted interference
summary: A signal-only projection can assign detection significance to a mean that the null model can fit exactly.
sources: [PAPER-SCHARF-FRIEDLANDER-1994]
related_concepts: [STAT-SUBSPACE-001, NET-PROJ-001]
---

In unit noise covariance, let \(e_1,e_2\) be orthonormal coordinates. Fit a nuisance along \(e_1\) under both hypotheses and add a signal along \(e_1+e_2\) under the alternative. For the pure nuisance \(d=b e_1\), both means fit the observation exactly. The nested likelihood gain is zero for every \(b\). The signal-only projector instead assigns energy \(|b|^2/2\), which can exceed any fixed threshold.

Removing the nuisance from the **data alone** leaves a different error. For \(d=e_2\) the correct added energy is one. Projecting the cleaned data onto the original normalized signal yields \(1/2\). Express both data and signal response in the orthogonal complement of the whitened nuisance design. Injecting a pure nuisance checks leakage, and injecting a surviving signal checks its normalization. Sensitivity is lost to the extent that the physical signal lies in the fitted nuisance span. This two-coordinate calculation is analytic. VAL-SUBSPACE-001 tests nuisance rejection and the gain against separate least-squares fits on a larger fixture. [Scharf & Friedlander, Sec. VII](https://doi.org/10.1109/78.301849)
