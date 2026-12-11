---
id: STAT-KELLY-001
title: Adaptive subspace detection with homogeneous or scaled training
domain: statistical-detection
status: literature-synthesis
summary: Profile an unknown covariance jointly and distinguish Kelly, adaptive matched
  filter, and scale-invariant subspace scores.
aliases:
- Kelly detector
- CFAR
- adaptive matched subspace detector
- adaptive coherence estimator
- unknown covariance
- homogeneous training
- matrix CFAR
prerequisites:
- PROB-ADAPT-001
- STAT-SUBSPACE-001
related_concepts:
- STAT-DECISION-001
- PROB-SCATTER-001
- STAT-TRIALS-001
- STAT-ACE-001
- STAT-SANDWICH-001
sources:
- PAPER-LIU-2022
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Adaptive subspace detection with homogeneous or scaled training

Observe one primary \(x\in\mathbb C^p\) and \(K\ge p\) independent secondary vectors \(z_k\) of known zero mean. In homogeneous proper Gaussian noise all have the same positive-definite covariance \(C\). The alternative shifts the primary by \(H a\) in a prescribed subspace of rank \(r>0\). Define the **scatter** \(S=\sum z_kz_k^H\), \(y=S^{-1/2}x\), and \(P\) the orthogonal projector onto \(\mathrm{col}(S^{-1/2}H)\). Write \(E=\|Py\|^2,\ R=\|(I-P)y\|^2\). These energies are dimensionless. Using the average \(S/K\) multiplies both by \(K\), so the constant one in the expressions below must then be replaced by \(K\).

| Nuisance model or decision rule | Score (monotone equivalents give the same rankings) |
|---|---|
| Common unknown covariance profiled jointly under each hypothesis | \(E/(1+R)\) or \(U=E/(1+R+E)\). Rank one gives Kelly's GLRT. |
| Covariance estimated using only secondaries, then fixed for the primary test | \(E\), the subspace adaptive matched filter up to the training normalization. |
| Unknown positive primary-to-secondary variance ratio, common covariance shape | \(E/(E+R)\), the adaptive subspace detector. Rank one gives adaptive coherence (ACE). Require \(r<p\) for discriminating power. |

**Derivation and null law.** With residual \(v=x-Ha\), the profiled Gaussian likelihood is proportional to \(\det(S+vv^H)^{-(K+1)}\). The determinant lemma gives \(\det S(1+v^HS^{-1}v)\). Minimization over amplitude leaves \(R\); the null leaves \(E+R\). The resulting LR is \([1+E/(1+R)]^{K+1}\). If the primary covariance is \(\gamma C\), profiling \(C\) first gives a factor \(\gamma^{-p}(1+R/\gamma)^{-(K+1)}\). For \(R>0\) the optimal \(\gamma\) is proportional to \(R\), yielding a ratio monotone in \(E/(E+R)\). For \(r=p\) the alternative fits perfectly and this scale fit is singular.

Apply an invertible linear change to all observations and the design together. Both scatter-metric energies remain unchanged. After whitening by the true covariance, joint unitary invariance of the primary and secondary noise rotates any fixed transformed rank-r design subspace onto the first r coordinate axes. Thus the homogeneous null law averaged over independent training is free of \(C\). This is the matrix constant-false-alarm-rate property at one specified trial. The central complex F law of the odds \(E/(1+R)\) corresponds to \(U\sim\mathrm{Beta}(r,K-p+1)\); equivalently \((K-p+1)E/[r(1+R)]\sim F_{2r,2(K-p+1)}\). For rank one and \(0\le u\le1\), \(P_0(U>u)=(1-u)^{K-p+1}\). Here the law is the source's Gaussian result. The profiling and scale conversions above are independent. Changing \(C\) only in the primary, scoring data used for training, or selecting the loudest direction can invalidate this threshold. Freezing one realized training matrix also changes the conditioning. [Liu et al., v1, §4.1 Eqs. (35)–(38), (46)–(54)](https://arxiv.org/abs/2102.03474v1)

In one network bin set \(H\) to the delayed detector response with the same units as \(x\) per unit amplitude. Use a Cholesky solve and an orthonormal basis for the whitened columns. In a two-detector full-rank response the ACE/subspace angle equals one for every nonzero primary, even when the data are glitches. At a fixed direction and frequency, Kelly-type power depends on the matched projection in the true metric. Across a sky or time-frequency bank the local pivot alone gives no event rate. The radar model supplies a conditional transfer to detector data. [Kelly's original article](https://doi.org/10.1109/TAES.1986.310745)

## Scale homogeneity and angular mismatch

Compare the statistic when a *fixed* metric is applied to a primary observation with a different shape. In two complex dimensions take training covariance I, signal direction e₁ and primary noise covariance diag(λ,1). The adaptive cosine reduces in the infinite-training limit to λU/(λU+V) for independent unit exponentials U,V. Its tail beyond c is λ(1−c)/[c+λ(1−c)]. Multiplying the entire primary by a common scale cancels; changing only its first variance does not. Thus at c=.99, λ=99 gives tail 1/2 even with the secondary shape known exactly. This is an angular statistic's counterexample, not a null distribution for Kelly's test. Finite shared training, candidate-inclusive fitting and shape drift require different calibration experiments. See STAT-ACE-001 and PROB-ADAPT-001.
