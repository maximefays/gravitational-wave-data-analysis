---
id: "STAT-UMPU-001"
title: "Unbiased two-sided tests in a conditional exponential family"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Solve two moment constraints to allocate size between tails and obtain uniform power optimality within the unbiased class."
aliases: ["UMP unbiased", "UMPU", "two-sided exponential family test", "similarity"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["STAT-SELECTED-001", "STAT-NUISCORE-001"]
sources: ["PAPER-FITHIAN-2014"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Unbiased two-sided tests in a conditional exponential family

For one natural parameter \(a\) and statistic \(T\), suppose densities are proportional to \(e^{aT}\) against a fixed base measure. A level-α unbiased test of the point null \(a=a_0\) has power at least its null rejection probability at every alternative; in the exact-size formulation take that null probability to be α. At a differentiable interior minimum, the derivative of power is zero, giving \(E_0[(T-E_0T)\phi]=0\). Thus two constraints determine a two-tail rule: \(E_0\phi=\alpha\) and \(E_0[T\phi]=\alpha E_0 T\). Use possible boundary randomization in discrete families. Pure equal-tail allocation generally satisfies only the first constraint. [Fithian, Sun & Taylor, v4, §3.1 Theorem 5 and Corollary 6](https://arxiv.org/abs/1410.2597v4)

To see the optimality argument, take any \(a\ne a_0\). The LR is a positive multiple of \(e^{(a-a_0)T}\), a strictly convex function. A straight line through its values at the two critical endpoints lies above it between the endpoints and below it outside. Multiply the difference between the LR and this line by the difference between the outside-interval test and a competing rule. The product is pointwise nonnegative. Integration removes both terms of the line by the two moment constraints. The same critical function therefore dominates each competitor at every alternative under the usual existence conditions. Comparing with the constant rule α proves unbiasedness of the constructed test.

For a nuisance natural parameter \(\eta\) multiplying statistic \(V\), the conditional law of \(T\mid V\) depends only on \(a\). Performing the two moment constraints for each V yields a similar conditional rule. Under the full exponential-family and completeness conditions in the cited theorem, the unbiased class has the required conditional constraints. For a fixed Gaussian mean shift in known real unit noise, symmetry gives matching cuts about zero and recovers the familiar absolute signed score test. With a one-sided physical amplitude, a two-sided unbiased specification can unnecessarily spend size on impossible negative signals. If choosing a sky or noise state used the observations, conditioning only on V may leave additional selection; include the actual event defining the reported question.
