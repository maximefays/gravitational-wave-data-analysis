---
id: RMT-CCA-NULL-001
title: Null canonical correlation, nuisance regression and geometric saturation
domain: cross-disciplinary
status: source-reviewed
summary: Map the largest fitted cross-correlation to two independent projected Gaussian
  scatters with the correct residual degrees of freedom.
aliases:
- canonical correlation analysis
- canonical roots
- spurious coherence
prerequisites:
- RMT-JACOBI-ROOT-001
- RMT-ANGLES-001
related_concepts:
- NET-PROJ-001
- RMT-SKETCH-POWER-001
sources:
- PAPER-JOHNSTONE-JACOBI
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Null canonical correlation, nuisance regression and geometric saturation

Let \(X,Y\) be \(N\times p,N\times q\) real data matrices. After projecting out a common fixed rank-\(r\) nuisance design, express both in orthonormal coordinates on the residual space of dimension \(d=N-r\). A fitted intercept counts once in \(r\). Suppose rows originally have independent joint Gaussian noise with block-diagonal positive covariance under the null. Then residual coordinates again have independent Gaussian rows and blocks. For full column ranks, with \(P_Y\) the projector on the residual \(Y\) space, the squared largest canonical correlation is
\[
r_1^2=\max_{a\ne0}\frac{a^TX^TP_YXa}{a^TX^TXa}.
\]
Conditionally on independent \(Y\), rotate the residual coordinates to diagonalize \(P_Y\). The first \(q\) and remaining \(d-q\) rows of the rotated \(X\) are independent. Their scatters \(B=X^TP_YX,\ A=X^T(I-P_Y)X\) are Wishart with those degrees and the common marginal \(X\) covariance. For \(d-q\ge p\) this identifies the finite greatest-root distribution \(\theta_1(p,d-q,q)\). Johnstone (v2, §2.1, Eqs. 11–13) treats known zero means and estimated means explicitly; the fixed-design extension follows by the same orthogonal rotation. A nuisance basis learned jointly from the two blocks requires conditioning anew.

A count reveals a sharp impossibility separate from a weak-signal phase transition. If \(p,q\le d\) and \(p+q>d\), their full column spaces intersect in dimension at least \(p+q-d\). Every common direction has sample canonical correlation exactly one under independent blocks as well as many alternatives. Take three centered observations and two features per block. Each block spans the residual plane almost surely, so both canonical correlations are one. Searching all linear combinations and reporting the best fitted correlation can thus report perfect apparent coupling between independent detector and witness arrays.

Independent test observations, a frozen low-dimensional design or an explicit regularized null can restore a nondegenerate comparison. Specifying a ridge parameter changes the statistic and loses the stated exact Jacobi law. Temporal correlation, overlapping Fourier bins and complex features also require a revised observation model before interpreting a correlation as environmental coupling.

[Inspected publication](https://arxiv.org/abs/0803.3408v2)
