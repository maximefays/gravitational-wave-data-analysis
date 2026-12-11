---
id: INV-NUCLEAR-CERT-001
title: Dual certificates for exact nuclear-norm completion
domain: cross-disciplinary
status: source-reviewed
summary: Distinguish sufficient optimality conditions for recovering a particular
  low-rank matrix from assumptions on the random sampling ensemble.
aliases:
- nuclear norm completion
- dual certificate
- tangent space
- subgradient
prerequisites:
- INV-COMPLETE-001
related_concepts:
- INV-STABLE-PCP-001
- INV-SPARSE-001
sources:
- PAPER-CANDES-RECHT-COMPLETE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Dual certificates for exact nuclear-norm completion

Let \(M=U\Sigma V^H\) have rank \(r\), and minimize \(\|X\|_*\) subject to observed entries matching \(M\). Define the tangent space \(T=\{UB^H+CV^H\}\). Its orthogonal-complement projection is \(P_{T^\perp}(H)=(I-UU^H)H(I-VV^H)\). A sufficient deterministic certificate is (i) injectivity of \(P_\Omega\) restricted to \(T\) and (ii) an observed-entry-supported matrix \(Y\) with \(P_TY=UV^H,\ \|P_{T^\perp}Y\|_{\rm op}<1\). These conditions turn a convex optimum into a unique recovered matrix. Constructing such a \(Y\) with high probability is the harder probabilistic step in the original matrix completion theorem. [Candès and Recht, §3, Lemma 3.1, Eq. (3.6)](https://arxiv.org/abs/0805.4471v1)

For any feasible perturbation \(H\), its entries vanish on \(\Omega\), so \(\mathrm{Re}\langle Y,H\rangle_F=0\). Choose a nuclear-norm subgradient \(UV^H+W\) with \(W\in T^\perp,\ \|W\|_{\rm op}\le1\) supporting \(P_{T^\perp}H\). The subgradient inequality bounds the objective increase below by \((1-\|P_{T^\perp}Y\|_{\rm op})\|P_{T^\perp}H\|_*\). A non-increasing feasible move must therefore lie entirely in \(T\); injectivity forces \(H=0\). The strict norm margin is sufficient, and its absence alone does not demonstrate nonuniqueness. This derivation uses dimensionless singular directions while \(\|H\|_*\) has the units of matrix entries.

When observations are noisy, truth and estimate need only agree up to a residual tolerance on observed entries. Then the previously vanishing inner product with \(Y\) may have either sign and the original exact proof no longer gives a quantitative stability constant. Conditioning of sampling on \(T\), size of the dual witness, and an explicit noise model become relevant. For a detector array with arbitrary transients, verify physical plausibility of low rank, observe the actual missingness pattern, and keep recovery error distinct from detection performance. Zero residual on observed entries is a feasibility check, never by itself an identification certificate.

[Inspected source edition](https://arxiv.org/abs/0805.4471v1)
