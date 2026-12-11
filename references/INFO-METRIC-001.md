---
id: INFO-METRIC-001
title: Local statistical distance and waveform identifiability
domain: cross-disciplinary
status: source-reviewed
summary: Compute a Fisher metric in normalized model coordinates and distinguish a local degeneracy from a global
  ambiguity.
aliases:
- information geometry
- KL curvature
- Fisher–Rao metric
- local identifiability
- variational inference
- natural gradient
prerequisites:
- PE-FISHER-001
related_concepts:
- INV-REG-001
- LISA-OVERLAP-001
sources:
- PAPER-NIELSEN-2020
- PAPER-STUART-2010
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Local statistical distance and waveform identifiability

For a smooth normalized family \(p(d|\theta)\) with common support and differentiation under the integral, define the score \(s=\partial_\theta\log p\). Normalization gives \(E s=0\) and \(-E\partial^2\log p=E ss^T=I\). Taylor expansion of the second log density in \(D_{\rm KL}(p_\theta\|p_{\theta+\delta})\) gives \(\delta^TI\delta/2+o(\|\delta\|^2)\). Natural logarithms give nats. Entries of \(I\) have reciprocal parameter-pair units. Under \(\theta=\theta(\phi)\) the pullback is \(J^T I J\), hence the quadratic distance is independent of a smooth invertible coordinate choice. The natural gradient \(I^{-1}\nabla f\) is the local steepest-ascent direction in this metric up to normalization when \(I\) is nonsingular. [Nielsen, v2, pp. 18–26, Eqs. (79)–(80), (116)–(118), and §4.1, Eqs. (176)–(178)](https://arxiv.org/abs/1808.08271v2)

**Network reduction.** For a real Gaussian observation with fixed known \(C\), two predicted means have exact KL distance \(\|C^{-1/2}(g_1-g_2)\|^2/2\), obtained by expanding the expected difference of residual quadratics. Linearizing gives \(I=G^TC^{-1}G\) for mean Jacobian \(G\). Profiling a linear nuisance with whitened columns \(H\) replaces \(C^{-1/2}G\) by its residual orthogonal to \(\mathrm{col}(H)\). This diagnoses information lost to a nuisance even at high SNR. If covariance varies with parameters the metric also contains a covariance-derivative term. A null first derivative can coexist with a nonzero higher-order separation. Distinct signs in a square-law response can be globally indistinguishable despite positive local curvature away from zero. [Stuart, §§2.2–2.3](https://doi.org/10.1017/S0962492910000061)

**Variational objective.** For normalized trial density \(q\) supported inside the posterior, integrating \(\log p(d,\theta)=\log p(\theta|d)+\log p(d)\) gives the bound \(E_q[\log p(d,\theta)-\log q]=\log p(d)-D_{\rm KL}(q\|p(\theta|d))\). A unimodal trial can concentrate on one of two separated modes and leave a positive evidence gap. Similar bounds for two hypotheses can have different gaps. Calibrating false alarms from their difference requires the full fitted procedure. This finite-dimensional identity follows from Bayes' rule. The metric describes nearby normalized likelihoods, while the evidence averages over the entire prior.
