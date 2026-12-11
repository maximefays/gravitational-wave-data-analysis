---
id: BAYES-EVID-001
title: Marginal likelihood, model odds and prior volume
domain: bayesian-inference
status: pilot-verified
summary: Integrate a normalized likelihood over a proper model prior to obtain a predictive data density and convert its ratio to posterior model odds.
aliases: [evidence, Bayes factor, posterior odds, marginal likelihood, Occam factor]
prerequisites: []
related_concepts: [BAYES-RECYCLE-001, BAYES-SELECT-001]
sources: [PAPER-THRANE-TALBOT-2019, PAPER-THRANE-TALBOT-2020]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

For alternative physical models \(M_i\), specify a sampling density \(L_i(d|\theta_i)\), a proper normalized parameter prior \(\pi_i\), and positive prior model probabilities. The joint density factors as \(p(M_i)L_i\pi_i\). Integrating out the parameters gives \(Z_i(d)=\int L_i(d|\theta_i)\pi_i(\theta_i)d\theta_i\), in the units of a data density. The ratio \(B_{12}=Z_1/Z_2\) is dimensionless for identical data and reference measure. Posterior odds equal \(B_{12}p(M_1)/p(M_2)\). With exactly two exhaustive alternatives, odds \(O\) imply posterior model probability \(O/(1+O)\).

The integral averages the quality of fit over each model's predicted outcomes. A region much narrower than the prior receives proportionately small weight. For one signed datum \(y|a\sim N(a,\sigma^2)\), compare \(M_0:a=0\) with \(M_1:a\sim N(0,\tau^2)\). Convolution gives
\[
B_{10}=\frac{\sigma}{\sqrt{\sigma^2+\tau^2}}
\exp\!\left[\frac{y^2\tau^2}{2\sigma^2(\sigma^2+\tau^2)}\right].
\]
The ratio goes to one as \(\tau\to0\), and to zero as \(\tau\to\infty\) for any fixed \(y\). A broad prior can therefore reduce evidence for a model whose maximized likelihood is large. An improper amplitude prior leaves its overall predictive normalization undetermined.

For discrete priors, compute a log-sum-exp of log likelihood plus log prior mass. For continuous models, normalized quadrature or a validated evidence estimator must integrate over the correct measure and parameter support. Retain the noise determinant whenever covariance depends on the model or parameter. Calibrating false alarms from the ratio requires an additional noise experiment. Conditioning the whole experiment on catalog membership also changes the predictive density under each model (BAYES-SELECT-001).

**Verification.** Independent Gaussian convolution above. VAL-BAYES-001 checks the finite-mixture example: an unselected loud outcome has mass 0.14 versus 0.38, giving \(B_{12}=7/19\); prior odds 1:3 give posterior odds \(7/57\), or probability \(7/64\). This exact enumeration checks the odds identity. Sampling efficiency and calibrated performance on detector noise remain open.

**Provenance.** Tutorial v9 §2, Eqs. (3)–(4), p. 2 and §3, Eqs. (18)–(21), p. 4. The corrigendum, p. 1 item 2, corrects the name of the odds. The convolution and numeric illustration are independent examples. [Tutorial](https://arxiv.org/abs/1809.02293v9) · [Corrigendum](https://doi.org/10.1017/pasa.2020.23)
