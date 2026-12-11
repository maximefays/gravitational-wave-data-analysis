---
id: ML-LABELSHIFT-001
title: Identifiable class proportions under label shift
domain: machine-learning
status: analytically-checked
summary: Use a fixed detector classifier as a mixture measurement and diagnose when
  its confusion matrix destroys prevalence information.
aliases:
- black-box shift estimation
- confusion inversion
- label shift
- class prior correction
prerequisites:
- ML-TRANSFER-001
related_concepts:
- ML-TRANSFER-001
- ML-MIXTURES-001
sources:
- PAPER-LIPTON-BBSE
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Identifiable class proportions under label shift

Let Y be one of K classes and g(X) a frozen output label. Obtain a conditional matrix A_ij=P(g(X)=i|Y=j) on a representative labeled source population. Columns sum to one. If the target class conditionals are unchanged, the unlabelled target histogram b obeys b=Aπ, where π is its vector of class probabilities. The paper instead uses the source joint confusion C=A diag(p) and estimates w_j=π_j/p_j. Every target-supported class needs positive source prevalence in that representation. A left inverse recovers π in the population; empirical inversion has uncertainty in both A and b. For errors δA,δb the linearization is δπ=A⁻¹(δb−δAπ), exposing the amplification in weak singular directions. Constraining estimates to the simplex can repair impossible signs without making a poorly observed direction identifiable.

With two classes, let t=P(g=1|Y=1), f=P(g=1|Y=0). Then b₁=f+(t−f)π₁. If t=f the classifier output has zero prevalence information. If t<f a consistently reversed detector can still estimate prevalence. Accuracy alone is therefore a poor design target for this inverse problem. If f changes by Δ across an observing epoch, solving with the old A overestimates π₁ by (1−π₁)Δ/(t−f) when t>f. At very low prevalence even a tiny increase in noise triggers can dominate the estimate.

For a burst search classify the observational unit first. An imbalance among triggered candidates is conditional on the upstream thresholds, vetoes and detector uptime. Translating that mixture to an astrophysical rate requires selection efficiency and exposure. Changes in waveform or glitch morphology within their labels also change A. A classifier probability under new priors can be updated by multiplying old class probabilities by w and renormalizing only if the class-conditionals assumption and the original probability calibration hold. A hard confusion-based prevalence estimate by itself requires no probability calibration.

**Evidence.** Manuscript Eq. (1), Lemma 1, Proposition 2 and Theorem 3. The two-class false-positive drift calculation is independent. [Inspected manuscript](https://arxiv.org/abs/1802.03916v3)
