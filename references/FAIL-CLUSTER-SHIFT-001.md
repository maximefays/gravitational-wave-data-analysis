---
id: FAIL-CLUSTER-SHIFT-001
title: Applying a raw cluster-power cutoff to summed excess
summary: A size-dependent threshold shift changes the probability of retaining even a one-pixel noise component.
sources: [PAPER-SYLVESTRE-TFCLUSTERS]
related_concepts: [BURST-CLUSTEREXCESS-001, BURST-PERCOLATION-001]
---

In Sylvestre's inspected preprint gr-qc/0210043v1, Eq. (18) defines the cluster energy estimate as the sum of pixel powers after subtracting the threshold η from each. Eq. (19) gives the conditional density of an individual *raw* power, a shifted exponential supported on P>η. The convolution in Eq. (20) and its incomplete-gamma tail in Eq. (21) retain the shift Sη for S pixels. Applied to the estimator of Eq. (18) this changes the support. The PDF equation was visually inspected, independent of the text extraction. [Eqs. (18)–(21), p. 5](https://arxiv.org/abs/gr-qc/0210043v1)

Fix S=1 and assume an exponential null with mean μ. Given that the pixel is black, its probability of having positive excess smaller than η is 1−exp(−η/μ). The raw-pixel law gives zero mass in that interval. More generally the raw and excess upper cuts giving the same Gamma survival are q_raw=q_ex+Sη. If every threshold and statistic consistently uses raw units, the selected set is identical. If the observables are switched while holding the cut fixed, the acceptance changes, by different amounts across component sizes.

Record which observable is histogrammed, its lower endpoint, the joint selection, and whether the area cut uses the seed pixels. Confidence is high on the support mismatch as written within this preprint. The journal equation, authors' intended convention and implementation consequences remain unverified. No inference about the reported search efficiency follows from this textual discrepancy alone.
