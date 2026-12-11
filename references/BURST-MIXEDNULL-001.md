---
id: "BURST-MIXEDNULL-001"
title: "Combining a Gaussian-noise hypothesis with a transient-glitch null"
domain: "burst-searches"
status: "analytically reviewed"
summary: "Comparing a signal against a background mixture uses a weighted harmonic combination of pairwise Bayes factors and requires prevalence at the analysis entry point."
aliases: ["Gaussian noise gate", "mixture null", "BayesWave signal versus noise"]
prerequisites: ["BAYES-GLITCH-001", "BURST-TRIGGERROC-001"]
related_concepts: ["BAYES-SELECT-001", "BAYES-ONSOURCE-001"]
sources: ["PAPER-LEE-TRANSIENTS-2024"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Combining a Gaussian-noise hypothesis with a transient-glitch null

A highly flexible glitch model can assign small prior predictive density to an ordinary quiet segment. The ratio Z_S/Z_G can then favor the signal model even when the signal fits worse in predictive terms than ordinary Gaussian noise N. For exclusive background hypotheses N and G with glitch fraction g, Z₀=(1−g)Z_N+gZ_G. Normalize each component on the same observable space. Then 1/B_S0=(1−g)/B_SN+g/B_SG. In log space the denominator requires a log-sum-exp. Unknown g can be marginalized against a prior informed by independent background, with observing state included. A signal-plus-glitch alternative must have its own predictive density if simultaneous events are relevant.

Set g=1/2. For candidate A let B_SN=0.1 and B_SG=100; for B let both equal 2. A beats B using signal/glitch odds. Its mixture factor is 1/(5+0.005)<1, whereas B has factor 2. A numerical lower confidence bound on log B_SN used to flag indistinguishable Gaussian segments, as in the source analysis, is another policy and does not implement this particular prior mixture. The flag creates ties; removing flagged segments from the denominator of a per-trigger ROC would alter that estimand. [Lee et al., §§II.B–C, III.A, Eq. (11)](https://arxiv.org/abs/2403.16837v1)

For an upstream selection U, known class acceptance a_M=P(U|M) shifts the component rates. For a deterministic gate on the full datum d in U, a truncated class density is p(d|M)1_U/a_M and postselection class priors are proportional to original priors times a_M. These factors cancel when posterior odds use both transformations consistently. Using untruncated likelihoods with postselection class priors double counts that gate. If only a reduced score is passed downstream or the gate uses additional omitted features, estimate the joint trigger/score distribution. A calibrated FAR still requires the occurrence intensity. This mixture is an analytical construction alongside the paper’s measured gate.
