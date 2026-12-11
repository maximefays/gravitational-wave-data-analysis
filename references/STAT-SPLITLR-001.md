---
id: "STAT-SPLITLR-001"
title: "Split likelihood ratios with a composite null"
domain: "statistical-detection"
status: "literature-synthesis"
summary: "Protect a finite-sample test against overfitting by fitting a normalized predictive alternative independently of the evaluation sample."
aliases: ["universal inference", "split likelihood ratio", "cross-fit e-value", "composite null"]
prerequisites: ["STAT-DECISION-001"]
related_concepts: ["STAT-ANYTIME-001", "BAYES-EVID-001"]
sources: ["PAPER-WASSERMAN-2020"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Split likelihood ratios with a composite null

Split independent units into training D and evaluation B. Fit any normalized predictive joint density \(q_D(B)\) on D or according to a conditional model fixed before seeing B. For null family \(p_\theta(B),\theta\in\Theta_0\), use
\[
 E=\frac{q_D(B)}{\sup_{\theta\in\Theta_0}p_\theta(B)}.
\]
For each true null \(\theta\), the denominator dominates \(p_\theta\), so \(E_\theta[E\mid D]\le\int_{p_\theta>0}q_D(b)db\le1\). Markov's inequality controls \(P_\theta(E\ge1/\alpha)\le\alpha\) for every member, even if the full alternative is singular. A certified upper bound on the null supremum can preserve validity conservatively. A numerical optimizer that returns only a lower bound can inflate the ratio. [Wasserman, Ramdas & Balakrishnan, v4, §§2–3, Theorems 1 and 3](https://arxiv.org/abs/1912.11436v4)

At a point null, evaluating E at each candidate parameter and inverting the test gives a finite-sample confidence set. The test only requires that the numerator integrate to at most one for the conditioning used. A denoising score or unnormalized neural energy is generally unsuitable. Averaging the D→B and B→D ratios preserves the expectation bound by linearity despite their dependence. Multiplying them, or choosing the larger after observing the outcomes, lacks this argument.

For a fixed real Gaussian null B with unit variance, evaluating a unit-variance mean fit from D at B gives a genuine density ratio. If the fitted mean is replaced by B itself, the one-observation ratio becomes \(e^{B^2/2}\), with infinite null expectation. An on-candidate optimizer converted a valid e-value into a GLR with a completely different calibration. In GW work, making D and B adjacent overlapping Fourier windows fails to ensure the needed independence; a valid conditional joint density for B given D could substitute. Under strong loss of power from splitting a short burst, the type-I bound survives but may have little scientific utility. Compare its operating power for an explicitly specified waveform population, not just its admissible cutoff.
