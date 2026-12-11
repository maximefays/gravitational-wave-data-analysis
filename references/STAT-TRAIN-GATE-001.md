---
id: STAT-TRAIN-GATE-001
title: Energy-selected Gaussian training samples and conditional scatter bias
domain: statistical-detection
status: source-reviewed
summary: Quantify the covariance target shift when secondary samples are retained
  only if their own whitened energy passes a cut.
aliases:
- secondary data selection
- training contamination
- truncated chi-squared
prerequisites:
- PROB-ADAPT-001
related_concepts:
- STAT-KELLY-001
- RMT-WISHART-UPPER-001
sources:
- PAPER-MA-WISHART
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Energy-selected Gaussian training samples and conditional scatter bias

Ma's §1 central white Wishart construction takes independent *unselected* Gaussian rows. Consider an independent extension in a known white metric. Start from iid \(x\sim N(0,I_p)\), and accept a secondary draw only if \(R=\|x\|^2\le t\), \(0<t<\infty\). Under this gate the angular distribution stays uniform, while \(R\) has a truncated \(\chi_p^2\) law. Reflections force the off-diagonal covariance to vanish; equal coordinate variances and the trace identity give
\[
E[xx^T\mid R\le t]=b(t)I_p,\qquad b(t)=\frac{F_{\chi^2_{p+2}}(t)}{F_{\chi^2_p}(t)}.
\]
To see the factor, use \(r f_{\chi^2_p}(r)=p f_{\chi^2_{p+2}}(r)\) and integrate to \(t\). Hence \(0<b(t)<1\), tending to one as \(t\to\infty\); as \(t\downarrow0\), \(b(t)\sim t/(p+2)\). With a fixed true whitening of a nonidentity covariance \(C\) the analogous cut in Mahalanobis norm gives \(b(t)C\) on transforming back. Gating on a fixed individual coordinate instead generally biases shape as well as scale.

Accepted draws sampled until a fixed count remain independent under a fixed gate, but each outer product has trace at most \(t\); their scatter cannot be ordinary Wishart at any positive scale because its trace has bounded support. Correcting by \(1/b(t)\) removes the mean bias, yet cannot restore that distribution. With abundant gated samples a fixed ungated Gaussian primary scored against the fitted inverse has limiting energy \(\chi_p^2/b(t)\) rather than \(\chi_p^2\). A scale-invariant score can cancel a common limiting scalar while its finite-training law still depends on the gated angular and radial sampling. Selecting the quietest order statistics from a fixed pool also makes the cutoff random.

A secondary-data veto may exclude genuinely contaminated training windows and still impose this bias on the clean subset. Specify whether the veto uses external independent state information, the secondary's own energy or the primary. The three experiments lead to different conditional reference populations. A null before gating does not justify a nominal adaptive false-alarm rate after gating. The closed form here assumes Gaussian symmetry and a fixed true scale; fitted scales and detector-state mixtures need their own selection law.

[Inspected publication](https://arxiv.org/abs/1203.0839v1)
