---
id: RMT-PAIR-COV-001
title: Covariance from independent paired differences with unknown mean
domain: cross-disciplinary
status: source-reviewed
summary: Eliminate an unknown common mean without giving a matrix concentration theorem
  dependent centered summands.
aliases:
- paired difference covariance
- unknown mean covariance
- heavy-tailed features
prerequisites:
- RMT-SPECTRAL-ROBUST-001
related_concepts:
- PROB-ADAPT-001
- RMT-GAP-001
sources:
- PAPER-MINSKER-MATRIX
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Covariance from independent paired differences with unknown mean

For \(2n\) iid real \(d\)-vectors with unknown mean \(\mu\), define \(Y_j=(z_{2j-1}-z_{2j})(z_{2j-1}-z_{2j})^T/2\). Expanding the product shows \(E Y_j=C\): the two terms in \(E zz^T\) combine while both cross terms equal \(\mu\mu^T\). Distinct pairs are independent. This yields exactly the independent matrix-mean problem for which a spectrally truncated estimator and concentration bound can be derived. Centering every original \(z_i\) with a fitted common mean creates dependencies. Using all pairs also creates dependencies and requires a distinct argument (e.g. for a U-statistic). [Minsker, §4.1 and Corollary 4.1](https://arxiv.org/abs/1605.07129v5)

Let \(u=z-\mu\), \(M_4=E[\|u\|^2 uu^T]\). A direct expansion with two independent copies gives
\[
E Y^2=\tfrac12\big(M_4+\mathrm{tr}(C)C+2C^2\big).
\]
Each mixed term linear in a centered independent copy vanishes. The cross-products of their dot product and outer products produce the \(C^2\) contribution. For one real coordinate this reduces to \((E u^4+3C^2)/2\), the known fourth moment of a difference divided by four. Units are variance squared. Use the operator norm of this proxy in the Hermitian matrix-mean theorem with \(n\) pairs. For complex data replace all observation outer products by Hermitian ones. Write P=E[uuᵀ] for the pseudo-covariance and M₄=E[||u||²uuᴴ]. Expanding the independent pair gives E[Y²]=(M₄+tr(C)C+C²+PPᴴ)/2. The two fourth-moment terms from a single draw contribute M₄/2 after scaling. Mixed terms with one copy from each draw contract into a trace, a covariance product and a pseudo-covariance product. In real coordinates P=C, giving the displayed real formula. For a proper complex scalar of variance c, P=0 and M₄=2c² under Gaussianity, yielding 2c² as required by the exponential squared-magnitude law. This extension was derived independently of Minsker's real-data example.

A deterministic drift between pair means \(m_a,m_b\) adds \((m_a-m_b)(m_a-m_b)^T/2\) to the expected contribution, even with independent identically distributed centered errors. Correlation between neighboring records adds cross terms with the opposite sign. Thus differencing two overlapping detector windows can systematically understate covariance. Specify which mean is shared, how independence is justified, and whether event contamination appears in either member. A physically common signal constant within each pair cancels; if learning a noise covariance under that design this is a property of the estimator, not a demonstration that arbitrary astrophysical transients have been safely excluded.

[Inspected source edition](https://arxiv.org/abs/1605.07129v5)
