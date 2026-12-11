---
id: ML-TRANSFER-001
title: Calibrating a learned transient ranking across populations
domain: machine-learning
status: verified
summary: Evaluate a trigger re-ranking at fixed background rate and distinguish morphology transfer, trigger recovery and population weighting.
aliases: [cWB XGBoost, selection function, train-test leakage, distribution shift, sensitive distance]
prerequisites: [STAT-TRIALS-001]
related_concepts: [BURST-CONSISTENCY-001]
sources: [PAPER-MISHRA-2021, PAPER-CUOCO-2025]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Calibrating a learned transient ranking across populations

A burst reconstruction can use generic waveforms while its final ranking favors specific morphologies. Let \(B\) mean a candidate was built, \(M\) its morphology, and \(R\) the final score. For an injection in population \(p\),
\[
P_p(\mathrm{det})=\int P(B\mid M)\,P(R\ge t\mid B,M)\,dp(M).
\]
Use the fraction of all inserted signals recovered for end-to-end efficiency. A fraction among reconstructed signals measures a different conditional probability. Keep the preselection, energy cuts, class weights and observing conditions with the result. A classifier trained on enriched injections and reweighted noise needs an astrophysical population and a new calibration before its output can be interpreted as a posterior. [Mishra et al., Secs. III–V and Apps. A–C](https://arxiv.org/abs/2105.04739v1)

**Match significance before comparing methods.** Freeze tuning, the learned map and any vetoes on development data. Calibrate each final ranking separately with background processed through the entire search. Count surviving independent-event clusters per unit of valid exposure. Keep related slides, coincident segments and repeated injection realizations together when constructing holdouts or resampling uncertainties. Paired injections isolate pipeline differences. Stratify by morphology and epoch, then average under the target population, with weights for a different injection proposal if needed. The review describes how waveform duration and replacing Gaussian noise with O3 data affected the interpretation of a mock challenge. [Cuoco et al., Secs. 7.1 and 7.3.2](https://arxiv.org/abs/2412.15046v1)

**A fixed-background counterexample.** For one candidate per trial, take \(X\sim N(\mu,1)\) independent of a binary flag \(B_m\) within each class. Under noise, \(\mu=0\) and \(P(B_m)=1/4\). Requiring the flag changes the score cutoff from \(\Phi^{-1}(0.99)\) to \(\Phi^{-1}(0.96)\) at the same 1% null probability. For \(\mu=2\) the unconstrained efficiency is 0.3721. The gated efficiency is \(P(B_m)\,\overline\Phi[\Phi^{-1}(0.96)-2]\). A population with flag probability 0.9 gains efficiency (0.5386), while one with probability 0.1 loses it (0.0598). The calculation concerns a binary surrogate for a learned preference. An event FAR in inverse years additionally requires a time model and valid exposure.

## Analysis workflows

- [Evaluating a learned gravitational-wave event search at a calibrated false-alarm rate](methodology/ML-SEARCH.md)
