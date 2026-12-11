---
id: "INFO-BOTTLENECK-001"
title: "The information bottleneck and predictive distortion"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Optimize a stochastic compressor for a specified relevance variable and identify the induced distortion between the predictive distributions it merges."
aliases: ["information bottleneck", "predictive compression", "Blahut–Arimoto updates"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["INFO-CMI-001", "INFO-RATEDIST-001"]
sources: ["PAPER-TISHBY-2000"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# The information bottleneck and predictive distortion

Let discrete variables X,Y have a specified joint law; X is observed and Y designates what the representation should predict. For a stochastic encoder \(q(z|x)\) impose \(Y-X-Z\). The information bottleneck objective is \(I(X;Z)-\beta I(Y;Z)\), \(\beta\ge0\), with natural logs in this entry. The predictive loss is exactly
\[
 I(X;Y)-I(Z;Y)
 =\sum_{x,z}p(x)q(z|x)D_{\rm KL}(p(y|x)\Vert p(y|z)).
\]
This follows by taking the expected log ratio \(p(y|x)/p(y|z)\) and using the Markov condition. Thus two very different strain samples can be merged at zero predictive cost if their conditional label distributions agree. Equal reconstructed amplitudes do not imply this equality. [Tishby, Pereira & Bialek, v1, Theorems 4–5, Eqs. (15)–(19), (28)](https://arxiv.org/abs/physics/0004057v1)

For fixed decoder distributions and encoder marginal q(z), varying the normalized encoder rows gives \(q(z|x)\propto q(z)\exp[-\beta D_{\rm KL}(p(y|x)\Vert p(y|z))]\). The marginals and decoder are recalculated consistently with the joint law. A solution of these self-consistency equations need not be the best global representation when optimizing over encoders. At β=0 a constant code has objective zero. In deterministic continuous encoders, literal mutual information can be infinite; use a declared noise or quantization model before interpreting a finite bit budget.

For GW work Y might label signal/noise, waveform family, sky patch or glitch mechanism. These are different experiments. A code perfectly predictive of signal *presence* under one training prior can remove information about polarization sign or the difference between competing signal models. A rare-event FAR target weights extreme false positives differently from the average label log loss entering mutual information. Describe the joint population on which the compression objective was computed and test any claimed detection gain at the scientific operating point. The variational identity is source-supported; the transfer to an instrument-state-aware target remains conditional on that population.
