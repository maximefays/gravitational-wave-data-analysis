---
id: ML-ORBIT-001
title: When orbit pooling preserves a detection statistic
domain: machine-learning
status: source-reviewed
summary: Distinguish a known exact symmetry, marginalization over a nuisance group
  and a maximum over transformations.
aliases:
- invariant pooling
- orbit pooling
- nuisance group
- group averaging
prerequisites:
- ML-GROUP-CONV-001
related_concepts:
- BAYES-EVID-001
- STAT-TRIALS-001
sources:
- PAPER-COHEN-GROUP-CNN
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# When orbit pooling preserves a detection statistic

An equivariant feature map has components permuted under a group action. Summing or maximizing over all group elements yields an invariant scalar because a permutation preserves the full sum or maximum. These two poolings do not represent the same scientific hypothesis. The source presents pooling as an architectural group operation. The likelihood interpretation below is a separate derivation. [Cohen and Welling, §4, pooling and coset pooling](https://arxiv.org/abs/1602.07576v3)

Suppose a finite group \(G\) transforms a reference signal law into \(p_g(x)\) with prior \(\pi_g\), while \(p_0(x)\) is a common null. A population test uses \(B(x)=\sum_g\pi_g p_g(x)/p_0(x)\), whereas a profiled test uses \(\max_g p_g(x)/p_0(x)\). Uniform \(\pi_g\) gives invariance when the alternatives permute under the action and the null is invariant (including any density Jacobians). Arbitrary pooling of logits or features is generally neither of these likelihood ratios. For transformed scores \((9,1)\) versus \((6,6)\), a maximum prefers the first event and a uniform likelihood average the second. If many group elements represent the same physical configuration, weights must reflect the intended prior on configurations, accounting for stabilizers.

Exact invariance removes all distinctions within each orbit. That is lossless for simple testing precisely when the true likelihood ratio is constant along those orbits, up to null sets. An asymmetric glitch population can break the null symmetry even when the signal family itself is symmetric. Likewise pooling time shifts may suit an event decision but discards a within-window arrival-time label. Use equivariant outputs when localization matters, and include all searched transformations in noise calibration when a maximum is used. Constraining a network can reduce sample requirements if the task actually has that symmetry; the algebra does not establish population-wide detection gains.

[Inspected source edition](https://arxiv.org/abs/1602.07576v3)
