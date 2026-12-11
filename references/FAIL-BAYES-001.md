---
id: FAIL-BAYES-001
title: Pairing a selected likelihood with an intrinsic prior
summary: Dividing the event likelihood by its detection probability while retaining an intrinsic prior biases single-event parameter inference.
sources: [PAPER-THRANE-TALBOT-2019, PAPER-THRANE-TALBOT-2020]
related_concepts: [BAYES-SELECT-001, BAYES-RECYCLE-001]
---

Consider two source classes \(L,H\), with intrinsic high fraction \(1/4\). For data categories (miss, soft, loud), let \(p(d|L)=(0.8,0.18,0.02)\) and \(p(d|H)=(0.2,0.30,0.50)\). Retain either soft or loud. The class efficiencies are \(0.2,0.8\). For a loud observation the ordinary posterior high probability is \((0.25\cdot0.50)/(0.75\cdot0.02+0.25\cdot0.50)=25/28\). Using the selected likelihood \(p(\mathrm{loud}|\theta,\mathrm{det})\) with the intrinsic prior instead yields \(25/37\). The extra inverse efficiency favors hard-to-detect sources. The correct detected high fraction is \(0.25\cdot0.8/0.35=4/7\); pairing it with the conditional likelihood returns \(25/28\).

**Diagnostic.** Enumerate the data that trigger selection. Check that the selected prior times selected likelihood is proportional, at fixed observed \(d\), to their intrinsic product. Confirm that \(d\) contains the decision-relevant information. At the population level compare the likelihood for the detected mark distribution conditional on count with the joint count-and-marks model. A single event analyzed at fixed population and the population hyperlikelihood for a catalog of size one condition on different quantities.

**Mitigation.** Keep one coherent pair of conditioning choices at each generative level. Integrate over missing decision information where needed. A consistent event posterior still leaves uncertainty in the catalog selection function, rate, search model, and efficiency outside well-sampled injection support. VAL-BAYES-001 reproduces the example by exact enumeration.

**Sources.** The 2020 corrigendum item 1, p. 1 explains the cancellation. Tutorial v9 Appendix E, Eq. (98), p. 14 warns against the population-level mismatched integral. The discrete example is an independent counterexample. [Corrigendum](https://doi.org/10.1017/pasa.2020.23) · [Tutorial](https://arxiv.org/abs/1809.02293v9)
