---
id: BAYES-RECYCLE-001
title: Recycling event posteriors into a population likelihood
domain: bayesian-inference
status: pilot-verified
summary: Reweight event-level posterior samples by a target-to-interim prior density ratio to recover a population marginal likelihood.
aliases: [hierarchical inference, importance sampling, hyperlikelihood, posterior recycling, prior reweighting]
prerequisites: [BAYES-EVID-001]
related_concepts: [BAYES-SELECT-001]
sources: [PAPER-THRANE-TALBOT-2019]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

Let the interim posterior for event \(i\) be \(p_{i0}(\theta)=L_i(d_i|\theta)\pi_{i0}(\theta)/Z_{i0}\). Replacing the prior by an intrinsic population density \(f_\Lambda\) changes the integral to
\[
m_i(\Lambda)=\int L_i f_\Lambda\,d\theta
=Z_{i0}\,\mathbb E_{p_{i0}}\!\left[f_\Lambda(\theta)/\pi_{i0}(\theta)\right].
\]
The identity follows by inserting the defining posterior density. The ratio is dimensionless only when both densities refer to the same coordinates and measure. Convert source- and detector-frame masses consistently, including a change-of-variables Jacobian where needed. For independent observations their mark likelihood contributes \(\prod_i m_i\); a selected sample requires the catalog normalization in BAYES-SELECT-001. Shared calibration or a common uncertain noise process may invalidate the product unless conditioned on or jointly integrated.

Use normalized posterior weights \(a_{ik}\) (equal \(1/n_i\) for equally weighted draws) to approximate each expectation by \(\sum_k a_{ik} f_\Lambda(\theta_{ik})/\pi_{i0}(\theta_{ik})\). Sum per-event log-sum-exp values. At one hyperparameter point the work is linear in total posterior sample count. Constants \(Z_{i0}\) drop from ratios when the events and original likelihoods are identical in both hypotheses. Changing the event noise or waveform model generally requires additional likelihood ratios.

Require absolute continuity wherever \(L_if_\Lambda>0\). Track the largest normalized weight and the weight-concentration diagnostic \(1/\sum_k\tilde w_{ik}^2\) with \(\tilde w\propto a_{ik} f_\Lambda/\pi_{i0}\). This diagnostic cannot find an entirely unvisited mode or account for serial correlation. Compare repeated estimates with larger effective posterior sample sets. The log of an unbiased positive estimator generally has negative bias. If the population collapses onto a continuous measure-zero surface, continuously distributed interim samples have no mass there and the density-ratio formula cannot implement that limit.

**Verification.** In VAL-BAYES-001 the interim prior assigns equal probability to two source classes. Summing over the entire interim posterior support exactly recovers each class-mixture predictive mass for two target priors. This verifies the transformation on a finite state space. Finite-chain convergence and hyperposterior coverage were not tested.

**Provenance.** Tutorial v9 §5, Eqs. (25)–(35), pp. 6–7. The code checks the integral identity underlying Eq. (32); the source sample mean is an approximation at finite \(n_i\). [Tutorial](https://arxiv.org/abs/1809.02293v9)
