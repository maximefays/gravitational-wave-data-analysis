---
id: RMT-JL-BANK-001
title: A finite template bank under a random metric embedding
domain: cross-disciplinary
status: source-reviewed
summary: Bound simultaneous pairwise template distortion and distinguish this event
  from calibration over noise draws.
aliases:
- Johnson–Lindenstrauss
- sparse random projection
- finite bank embedding
prerequisites:
- RMT-ANGLES-001
related_concepts:
- RMT-SKETCH-POWER-001
sources:
- PAPER-ACHLIOPTAS-JL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# A finite template bank under a random metric embedding

In a fixed real whitened feature space, take \(N\ge2\) predetermined vectors in \(\mathbb R^D\). For \(0<\epsilon<1,\beta>0\), Achlioptas (JCSS 66, Theorem 1.1, p. 673) constructs \(T=R^T/\sqrt{k}\) with independent entries of \(R\) either equiprobable signs or values \(+\sqrt3,0,-\sqrt3\) with probabilities \(1/6,2/3,1/6\). A sufficient dimension is
\[
k\ge (4+2\beta)\log N\,/\,(\epsilon^2/2-\epsilon^3/3).
\]
With probability at least \(1-N^{-\beta}\) over the one draw of \(R\), all the bank's squared pairwise distances lie after transformation between \(1-\epsilon\) and \(1+\epsilon\) times their original values. Each coordinate has mean zero and variance one before scaling, which gives \(E\|Tx\|^2=\|x\|^2\) for each fixed input. Stronger concentration controls a single difference and the union bound accounts for at most \(N(N-1)/2\) differences. The dependence among pairwise distances does not invalidate this union bound.

Include the origin in the declared bank to guarantee norm control. Polarization of the resulting distances recovers approximate inner products with additive error bounded by \(\epsilon(\|u\|^2+\|v\|^2+\|u-v\|^2)/2\). Nearly orthogonal templates can consequently have poor *relative* overlap accuracy. The coordinates must represent the intended physical noise metric before applying Euclidean geometry. Learning the bank from the realized map changes the quantifier; for \(k<D\), every map has a nonzero kernel element that an adaptive template could choose and lose entirely. A continuum bank needs a covering argument and off-grid control. The sufficient dimension can exceed \(D\) for a small bank at tight tolerance, in which case this bound offers no compression benefit.

This is a distribution over random maps. Once a search freezes its map, the background distribution is instead a probability over detector observations conditional on that map. The distance guarantee for a finite set of templates offers no covariance normalization for the transformed data, and no search threshold.

[Inspected publication](https://doi.org/10.1016/S0022-0000(03)00025-4)
