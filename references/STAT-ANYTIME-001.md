---
id: "STAT-ANYTIME-001"
title: "Predictive likelihoods for anytime-valid evidence"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Construct an optional-stopping guarantee from predictable densities and identify why a running composite-null e-process can lack the martingale property itself."
aliases: ["e-process", "Ville inequality", "test martingale", "anytime p-value", "confidence sequence"]
prerequisites: ["STAT-SPLITLR-001"]
related_concepts: ["STAT-CUSUM-001", "STAT-SHIRT-001"]
sources: ["PAPER-WASSERMAN-2020"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Predictive likelihoods for anytime-valid evidence

At step t choose a normalized conditional prediction \(q_t(x_t\mid\mathcal F_{t-1})\) using only history. Under a fixed sequential null law \(p_{\theta,t}(x_t\mid\mathcal F_{t-1})\), define \(M_t^\theta=\prod_{i\le t}q_i/p_{\theta,i}\). Integrating the new factor conditional on history gives expectation at most one, with equality under appropriate absolute continuity. Thus M is a nonnegative test supermartingale starting at one. Stopping at first crossing of \(1/\alpha\) or a bounded horizon gives crossing probability at most α; letting the horizon grow gives Ville's inequality. This controls the probability of *any* crossing under a fixed no-signal model, a distinct stopping criterion from average run length. [Wasserman et al., v4, §8, Theorems 9–11](https://arxiv.org/abs/1912.11436v4)

For a composite null, one available process is \(E_t=(\prod_{i\le t}q_i)/\sup_{\theta\in\Theta_0}(\prod_{i\le t}p_{\theta,i})\). For every true θ it is pointwise dominated by \(M_t^\theta\). The same crossing bound follows without asserting that E itself is a supermartingale for every θ. A running p-value is \(\min(1,1/\max_{s\le t}E_s)\). Inverting point-null crossings over time gives a simultaneous confidence sequence. Prespecifying a family of models and mixing their numerator predictors with normalized prior weights before observing outcomes is compatible with the bound. Selecting the best trajectory after seeing the stream generally increases crossings.

A filter for a streaming coalescence candidate can update its waveform forecast using past residuals. Evaluating a residual under a model re-fitted using that same residual violates predictability unless the resulting object is independently demonstrated to be a normalized conditional density. If the per-step predictor is exactly the null then M stays at one regardless of monitoring duration. Restarting a new e-process after every noise excursion and reporting the largest historical crossing introduces extra tests; including all start times in a predetermined mixture restores a common initial budget with a sensitivity cost for late starts. A misspecified null for colored instrumental noise invalidates the expectation argument at its first step. No test-martingale theorem assigns a correct event FAR to an incorrectly factored noise model.
