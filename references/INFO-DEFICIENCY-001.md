---
id: "INFO-DEFICIENCY-001"
title: "Ordering full and compressed statistical experiments"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Construct parameter-independent reconstruction kernels and bound the cost of a representation uniformly across bounded decision losses."
aliases: ["Blackwell ordering", "Le Cam deficiency", "randomization criterion", "Markov kernel", "comparison of experiments"]
prerequisites: ["STAT-INFO-001"]
related_concepts: ["INFO-LECAM-001", "INFO-SCORECOMP-001"]
sources: ["PAPER-MARIUCCI-2016"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Ordering full and compressed statistical experiments

Fix a parameter set Θ and two families of measurement laws \(P_\theta,Q_\theta\), possibly on different spaces. Following Mariucci define the directed deficiency \(\delta(P,Q)=\inf_K\sup_\theta\mathrm{TV}(KP_\theta,Q_\theta)\) with K a Markov kernel from P-observations to Q-observations independent of the unknown parameter. The symmetric Le Cam distance is the maximum of the two directions. An actual kernel satisfying \(KP_\theta=Q_\theta\) for all θ establishes that the P experiment can realize every decision available with Q. Indeed generate a synthetic Q observation with K and apply the Q procedure. If the uniform TV error of that kernel is at most ε, the risk discrepancy at each θ for a loss in [0,1] is at most ε. This remains true for randomized procedures since averaging a bounded loss preserves its range. A signed loss bounded in absolute value by one instead introduces a factor two. [Mariucci, v1, §2, Definitions 2.1, 2.4–2.6 and comparison of risks](https://arxiv.org/abs/1605.03301v1)

For compression to \(T(X)\), the forward direction has zero deficiency by construction. The question is whether a reverse kernel approximately reproduces the *raw experiment for every parameter*. For known covariance and Gaussian means in a fixed signal subspace, retain the whitened projected coordinates. Given them, append independent standard Gaussian noise in the orthogonal complement. This kernel exactly reproduces the full family. If the covariance in that complement depends on an instrumental-state label included in Θ, the same reverse kernel is inadequate. Local Fisher agreement for one waveform at one fiducial parameter cannot establish global equivalence.

A binary counterexample quantifies the failure. If compression maps two parameter values to identical laws but their full laws differ by TV distance d, any reverse kernel produces the same synthetic distribution for both. The TV triangle inequality forces a worst-case reconstruction error at least d/2. For labels ± of a real mean shift and magnitude-only compression, d approaches one for well-separated signed signals, even though magnitude can still detect departures from zero. The relevant parameter set, loss range and model of instrumental contamination determine which comparisons transfer. Approximate equivalence between sequences of experiments additionally requires uniform convergence of the two deficiencies along the declared asymptotic sequence.
