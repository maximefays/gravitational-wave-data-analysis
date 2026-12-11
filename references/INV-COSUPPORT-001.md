---
id: INV-COSUPPORT-001
title: Uniqueness on a union of cosparse waveform spaces
domain: cross-disciplinary
status: source-reviewed
summary: Compare the measurement kernel with sums of candidate subspaces before claiming
  that sparse analysis coefficients identify a waveform.
aliases:
- analysis sparsity
- cosupport
- union of subspaces
- secant injectivity
prerequisites:
- INV-SPARSE-001
related_concepts:
- NET-RANK-001
- INV-GRADIENT-001
sources:
- PAPER-NAM-COSPARSE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Uniqueness on a union of cosparse waveform spaces

An analysis operator \(\Omega\in\mathbb R^{p\times d}\) encodes waveform properties as zeros of \(\Omega x\). Fix the cosupport \(\Lambda\) of rows required to vanish. The possible waveforms form \(W_\Lambda=\ker\Omega_\Lambda\), with dimension \(d-\mathrm{rank}(\Omega_\Lambda)\). If at least \(\ell\) entries must vanish, the model is a union of these spaces. A synthesis model instead uses spans of subsets of dictionary columns. Equating the two requires more than naming a dual dictionary: with redundancy, feasible coefficient vectors satisfy consistency constraints. [Nam et al., §§2–3, Eqs. (7)–(11)](https://arxiv.org/abs/1106.4987v1)

Let the whitened detector observation be \(y=Mx+e\). At zero noise, for a known cosupport, \(\ker M\cap W_\Lambda=\{0\}\) is necessary and sufficient for uniqueness within that component. When the cosupport is unknown the condition becomes
\[
\ker M\cap(W_\Lambda+W_\Gamma)=\{0\}\quad\text{for every allowed pair }(\Lambda,\Gamma).
\]
Indeed \(Mx_1=Mx_2\) hides exactly the differences \(x_1-x_2\) in that intersection, and every element of the sum is such a difference. For \(M=(1,1)\) the two coordinate axes each map injectively into the scalar data. Their unit vectors give identical measurements. A morphology search can detect nonzero data in this toy problem while being unable to identify the active axis.

With \(\|e\|\le\epsilon\) and a finite model, the quantitative replacement is the minimum restricted singular value \(\kappa=\min_{\Lambda,\Gamma}\inf_{\|w\|=1,w\in W_\Lambda+W_\Gamma}\|Mw\|\) over nonzero sums. Two feasible explanations are within \(2\epsilon/\kappa\) when \(\kappa>0\). A bound for generic random measurement matrices is not automatically a bound for an interferometer response with fixed null directions. Select a physically motivated analysis operator, construct the actual subspace basis, and inspect its image through the response. A convex relaxation such as minimizing \(\|\Omega x\|_1\) requires a separate recovery argument. Optimizer uniqueness alone says nothing about whether the true waveform belongs to the chosen class.

[Inspected source edition](https://arxiv.org/abs/1106.4987v1)
