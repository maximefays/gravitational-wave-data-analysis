---
id: FAIL-ML-SUPPORT-001
title: High importance-sampling efficiency with a missing posterior mode
summary: All realized weights can be identical even when the flow omits half the target evidence.
sources: [PAPER-DAX-2023]
related_concepts: [ML-FLOW-001, BAYES-EVID-001]
---

Let two disjoint parameter regions have unnormalized target integrals \(Z/2\) each. A proposal equal to the normalized target on the first region and zero elsewhere produces constant weights \(Z/2\). Every reported sample looks equally useful, \(\hat n_{\rm eff}=n\), and \(\hat Z=Z/2\) for any sample size. If instead the proposal assigns mass \(p>0\) to the second region, the chance of never inspecting it in \(n\) independent draws is \((1-p)^n\). Support is then adequate for unbiased evidence in expectation across runs, while a typical finite run can still miss the mode.

**Diagnostic.** Examine coverage of disjoint prior regions, symmetry-related modes, and likelihood peaks identified by independent methods. Compare regional posterior mass as well as overall efficiency. Use the same likelihood and prior in these comparisons.

**Mitigation and cost.** A defensive proposal mixture with a positive prior component can ensure support throughout the prior whenever the likelihood is finite. It can incur highly variable weights and expensive low-likelihood evaluations. Independent proposals and sampler comparisons cost additional likelihood evaluations. The construction identifies a limitation of an internal diagnostic, with no inference about the occurrence of this failure in a particular catalog event. [Dax et al., p. 2 and supplemental discussion of mass coverage](https://arxiv.org/abs/2210.05686v2)
