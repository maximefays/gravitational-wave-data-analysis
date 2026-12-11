---
id: FAIL-CCA-SATURATION-001
title: Perfect fitted witness coherence forced by residual dimension
summary: Maximizing sample canonical correlation produces exactly unit roots under a clean independent-block null when fitted spaces must intersect.
related_concepts: [RMT-CCA-NULL-001, RMT-JACOBI-ROOT-001, RMT-ANGLES-001]
sources: [PAPER-JOHNSTONE-JACOBI]
---

Suppose two centered, full-column-rank feature blocks each have two columns measured on three iid observations. Both data matrices have column space equal to the plane perpendicular to the constant vector. For every nonzero sample vector in this plane, there is a linear combination of each block reproducing it. Both canonical correlations are one with probability one even when the underlying Gaussian blocks are independent. Distinguishing a predictive witness from an unrelated sensor is impossible from this fitted maximum alone. Interpreting it as a noiseless environmental noise subtraction coefficient would confound in-sample fit and physical coupling.

With residual observation dimension \(d\) and ranks \(p,q\), the exact intersection dimension is at least \(p+q-d\). Count residual degrees after offsets and fixed nuisance projections, record the ranks, and check this bound before fitting. A frozen reduced basis, new test rows or a regularized estimator can change the experiment. Regularization changes the null law. For \(p+q\le d\), the exact Gaussian null still permits substantial positive fitted correlations. The finite counterexample and subtraction implication are independent deductions from the column-space geometry. [Johnstone, §2.1, Eqs. (11)–(13) and mean correction](https://arxiv.org/abs/0803.3408v2)
