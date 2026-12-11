---
id: FAIL-PRIOR-RANK-001
title: A prior sampler passes a parameter-rank check while discarding all measurements
summary: Ranks averaged across simulated datasets can be uniform under a completely unresponsive inference algorithm.
sources: [PAPER-MODRAK-SBC]
related_concepts: [ML-SBC-001, ML-FLOW-001, PE-FISHER-001]
---

# A prior sampler passes a parameter-rank check while discarding all measurements

Collect a global rank histogram for a continuous parameter drawn from the simulation prior. If the tested algorithm returns independent samples from that same prior on every observation, all values in each rank comparison are unconditionally exchangeable. A familiar-looking histogram is possible even with noiseless measurements that identify the parameter exactly. Checking the distribution of posterior samples pooled across replicates against the prior also passes in this example.

Choose a test quantity that responds to the measurement, for instance the log likelihood at the parameter, or an identifiable projection of the network residual. Compare true and fitted draws evaluated on the *same* measurement. ML-SBC-001 constructs a discrete case where one posterior draw already changes the theoretical rank probability from 1/2 to 3/4. The example uses explicit random tie-breaking. Additional posterior draws or test quantities affect power and multiple-testing considerations.

For local diagnosis select groups by measured strain summaries before inspecting the diagnostic. A group defined by simulated truth has a different reference law because its definition selects one of the values being ranked. In a nearly uninformative detector the prior may be the correct posterior; choose a regime with quantified information gain when testing sensitivity to this failure. [Modrák et al., §§3–4 and Appendix B](https://arxiv.org/abs/2211.02383v3)
