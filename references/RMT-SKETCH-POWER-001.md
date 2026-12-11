---
id: RMT-SKETCH-POWER-001
title: Exact Gaussian detection information after a linear sketch
domain: cross-disciplinary
status: source-reviewed
summary: Compute the noncentrality surviving a fixed sketch, including the induced
  covariance, and expose when template distance preservation is insufficient.
aliases:
- sketched detection power
- projection sufficiency
- row space information
prerequisites:
- RMT-JL-BANK-001
- NET-PROJ-001
related_concepts:
- RMT-SHRINK-ORACLE-001
sources:
- PAPER-ACHLIOPTAS-JL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Exact Gaussian detection information after a linear sketch

Let \(x\sim N(s,I_D)\) versus \(N(0,I_D)\) in known real whitened coordinates. A predetermined full-row-rank \(k\times D\) sketch \(T\) yields covariance \(TT^T\) and mean \(Ts\). Re-evaluating the exact Gaussian likelihood on the sketched observation gives noncentrality
\[
\rho_T^2=(Ts)^T(TT^T)^{-1}Ts=s^TPs,\qquad P=T^T(TT^T)^{-1}T .
\]
\(P=P^T=P^2\) projects onto the row space, so \(0\le \rho_T^2\le\|s\|^2\). Equality holds if \(s\) lies in that space. The lost KL divergence for the simple alternative is \(\|(I-P)s\|^2/2\). Orthogonal decomposition directly proves sufficiency when every allowed signal lies in the retained row space: the discarded residual then has the same independent Gaussian law under all hypotheses. A rank-deficient sketch gives the same formula on its supported coordinates using a pseudoinverse. Arbitrary nonsingular rescaling of the compressed rows leaves \(P\) unchanged.

A one-row example links this calculation to Achlioptas's *different* geometric guarantee. Let \(D=2,T=(1,1)\), \(s=(1,0)^T\). The bank \(\{0,s\}\) has its single distance exactly preserved, but \(TT^T=2\), so half the original noncentrality survives. With \(s=(1,-1)^T/\sqrt2\) all information vanishes. For a Haar-uniform \(k\)-row space independent of \(s\), rotational invariance gives \(EP=(k/D)I\) since \({\rm tr}(P)=k\). This exact expected SNR fraction concerns that specific random space; it need not hold for a learned or data-selected projection. [Geometric antecedent: Achlioptas, Theorem 1.1. Gaussian information statements here are independent derivations.]

A GW filter may compress to the span of a sufficiently small known template family without losing its fixed-model likelihood. A projection designed to preserve distances among templates in an enlarged feature space alone offers a different design criterion. Noise-weight the actual observation, retain the induced covariance, and state which signal directions must keep their power. If the projection is chosen by looking at the primary observation, condition or calibrate the selection rule.

[Inspected publication](https://doi.org/10.1016/S0022-0000(03)00025-4)
