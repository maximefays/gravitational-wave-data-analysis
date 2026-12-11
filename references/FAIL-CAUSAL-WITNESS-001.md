---
id: FAIL-CAUSAL-WITNESS-001
title: Perfect coherence with a late witness
summary: A retrospective frequency-domain subtraction can recover every sample while the best live predictor recovers none.
sources: [PAPER-COREY-CAUSAL]
related_concepts: [NOISE-CAUSAL-001, NOISE-PREVIEW-001, NOISE-WIENER-001]
---

# Perfect coherence with a late witness

Let y_t be iid zero mean with unit variance, and x_t=y_(t−1) the only noise witness. All available live witness samples through t depend only on earlier independent target samples, so E[y_t | x_t,x_(t−1),…]=0 and the smallest live mean-square residual is one. The retrospective predictor x_(t+1) recovers y_t exactly. Both signals have identical unit power and magnitude-squared coherence one at every frequency. Spectral magnitude and a noncausal residual forecast alone cannot reveal this gap.

Check the phase orientation against an impulse or timestamped disturbance, express allowed lookahead in samples, and distinguish actuator latency from the arrival time of information. For broadband measurements the phase and latency dependence of the causal innovation filter are required. Widening a strictly past-only FIR filter never supplies the missing independent innovation. Physically earlier sensors, tolerated output delay or demonstrably predictable field structure can help. Evaluating a low-latency method using future proxy or target samples switches to the retrospective experiment. [Corey et al., §2, Eq. (11)](https://arxiv.org/abs/1808.00082v1)
