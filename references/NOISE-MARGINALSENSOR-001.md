---
id: "NOISE-MARGINALSENSOR-001"
title: "Conditional value of an additional witness sensor"
domain: "noise-subtraction"
status: "analytically reviewed"
summary: "Quantify incremental cancellation from a candidate witness after the existing array has already accounted for shared field information."
aliases: ["sensor placement", "partial coherence", "conditional residual variance"]
prerequisites: ["NOISE-PSARRAY-001"]
related_concepts: ["NOISE-WIENER-001", "NOISE-ARRAY-001"]
sources: ["PAPER-BADARACCO-2019"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Conditional value of an additional witness sensor

Given an array \(X\), a target \(y\) and a candidate witness \(w\), use a positive joint spectral covariance at a fixed frequency. Define \(w_\perp=w-S_{wX}S_{XX}^{-1}X\) and \(y_\perp=y-S_{yX}S_{XX}^{-1}X\). The extra coefficient is fitted on \(w_\perp\), orthogonal to the existing regressors. Thus the reduction in target residual PSD is
\[
\Delta S=\frac{|S_{yw}-S_{yX}S_{XX}^{-1}S_{Xw}|^2}{S_{ww}-S_{wX}S_{XX}^{-1}S_{Xw}} .
\]
The denominator is the candidate's new independent power and the numerator measures its covariance with remaining target fluctuations. If the denominator vanishes, positive semidefiniteness forces the numerator to vanish: an exact duplicate contributes zero. This is an independent rank-one update of the source's full-array residual criterion. It is an exact population least-squares statement with known CSD and a frequency-specific filter. With joint Gaussian channels the residual covariance additionally equals a conditional covariance.

A sensor with zero raw target coherence can nevertheless be valuable. Let \(a,b\) be independent unit-power fields, target \(y=a\), available witness \(x=a+b\) and candidate \(w=b\). Alone \(w\) explains none of the target. Given \(x\) it allows \(y=x-w\) exactly, reducing residual from one half to zero. This demonstrates that greedy screening by individual coherence can discard sensors needed to distinguish different seismic modes. The case also shows that marginal increments can increase after adding a complementary sensor; general diminishing returns require additional assumptions.

For realistic array design, evaluate the increment at each frequency under a field model, then combine residuals using a specified target-band objective. If the target is differential strain rather than single-mass acceleration, form its correct between-mass weighted covariance first. For fixed true covariance the oracle residual is monotone as witnesses are added, since the larger fit can set the new coefficient to zero. Fitting extra noisy correlations in finite training data can worsen held-out residuals. Array placement and filter fitting selected on the same limited site survey need independent evaluation under field variability. [Badaracco & Harms, v1, Secs. 2–4, Wiener residual and sensor geometry](https://arxiv.org/pdf/1903.07936v1)

## Analysis workflows

- [Design and evaluate a seismic witness array for Newtonian noise](methodology/NOISE-NEWTONIAN.md)
