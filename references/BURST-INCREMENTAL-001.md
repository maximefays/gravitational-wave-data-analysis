---
id: BURST-INCREMENTAL-001
title: Disjoint false-alarm allocations across correlated searches
domain: burst-searches
status: source-reviewed
summary: Decompose a multi-resolution event probability into order-dependent increments
  and transform between survivor and original-population rates.
aliases:
- additional false alarm probability
- HACR search bank
- survivor conditioning
prerequisites:
- STAT-TRIALS-001
related_concepts:
- TRACK-LENGTHBANK-001
- TF-BOXSCALE-001
sources:
- PAPER-GAIR-HACR
verification:
  source_checked: true
  derivation_checked: true
  numerical_tested: false
  real_data_tested: false
---

# Disjoint false-alarm allocations across correlated searches

Suppose a record fires at scale j when event Aⱼ occurs. Define Bⱼ as Aⱼ together with no earlier alarm. These first-trigger events are disjoint, hence the familywise probability equals ∑ⱼdⱼ with dⱼ=Pr₀(Bⱼ), without any assumption of independent scales. If one tunes on survivors, the relevant conditional rate is hⱼ=Pr₀(Aⱼ | no earlier alarm)=dⱼ/(1−∑ₖ<ⱼdₖ) whenever that denominator is positive. Equivalently the no-alarm probability is ∏ⱼ(1−hⱼ). The order changes each incremental contribution. It leaves the union unchanged when all event definitions remain frozen. Gair and Jones request M times an additional false-alarm probability for a scale while examining only surviving noise realizations, with M the original sample count. [§III.B, pp. 8–9](https://arxiv.org/abs/gr-qc/0610046v2)

For two perfectly identical frozen branches the second increment is zero, irrespective of how often the first branch fires. For a target 0.02 in each of two disjoint first-alarm allocations, the second survivor rate is 0.02/0.98. Setting both survivor rates to 0.02 instead yields union probability 0.0396. These rates are probabilities over pipeline-sized records; conversion to false event counts per live time needs an event counting rule, particularly if several candidates survive in one record.

With few background records the survivor count shrinks and the tuning uncertainty grows. If selecting among several thresholds on injections, the surviving background depends on previous selections. Keep the final assessment separate from the thresholds' optimization and preserve the selected branch order. A scheduled adaptive instrument bank may have operating-state-specific increments; pool them by live-time exposure only if the target estimand permits that averaging.

[Inspected source edition](https://arxiv.org/abs/gr-qc/0610046v2)
