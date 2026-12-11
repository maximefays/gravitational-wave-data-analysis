---
id: ML-FOCAL-001
title: Focal risk, class decisions and posterior odds
domain: machine-learning
status: analytically-checked
summary: Distinguish the class decision recovered by focal loss from the conditional
  probability needed to interpret event odds.
aliases:
- focal loss
- strictly proper scoring rules
- probability calibration
- class imbalance
prerequisites:
- ML-MIXTURES-001
related_concepts:
- ML-MIXTURES-001
- ML-SEGMENT-001
sources:
- PAPER-CHAROEN-FOCAL
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Focal risk, class decisions and posterior odds

For binary classes let η=P(Y=1|x), and let q be the claimed probability of class 1. Write ℓ₁(q)=−(1−q)^γ log q and ℓ₀(q)=−q^γ log(1−q), with γ≥0. The conditional risk is ηℓ₁+(1−η)ℓ₀. Near a correctly classified positive, put ε=1−q. Its loss scales as ε^(γ+1), reducing the influence of easy examples relative to log loss. This gives a controllable change in the objective for a dense image with many trivial backgrounds.

For an interior optimum differentiate the risk to obtain η/(1−η)=ℓ₀′(q)/(−ℓ₁′(q)). Here −ℓ₁′=(1−q)^γ/q−γ(1−q)^(γ−1)log q; ℓ₀′ follows by reflection. When γ=0 the right side equals q/(1−q). For γ=1 and q=3/4 the implied odds are (3−log(1/4))/(1/3−log(3/4)), about 7.06, whereas the displayed score odds equal 3. Thus classification calibration at the population optimum coexists with biased raw probabilities. The derived link assumes the unweighted focal risk. Class weights multiply the corresponding terms and change the conversion. Finite, misspecified or overtrained networks can deviate from the population optimum.

A pixel probability is conditional on image labeling, signal population and the associated training selection. Even a perfectly inverted focal link estimates that conditional label probability only. Thresholding and connecting pixels into candidate tracks changes the trial and the false-alarm quantity. Matched exposure and an independently calibrated event statistic are needed to compare dense objectives. A visually cleaner segmented track has no implicit timing likelihood or calibrated event odds.

**Evidence.** Manuscript Theorems 3, 5 and 11. The binary derivative check is independent. See also Lin et al., §3, for the dense detection objective. [Inspected manuscript](https://arxiv.org/abs/2011.09172v2)
