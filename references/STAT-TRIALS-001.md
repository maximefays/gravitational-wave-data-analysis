---
id: "STAT-TRIALS-001"
title: "Calibration after searching over response hypotheses"
domain: "statistical-detection"
status: "pilot"
summary: "Account for dependence and selection when a fixed-sky statistic is optimized over sky, time or morphology."
aliases: ["look elsewhere effect","multiple trials","sky scan","false alarm probability"]
prerequisites: ["STAT-GAUSS-001","NET-PROJ-001"]
related_concepts: ["BURST-VETO-001","NET-NULL-001","PROB-ADAPT-001"]
sources: ["PAPER-CHATTERJI-2006"]
verification: {"source_checked":true,"derivation_checked":true,"numerical_tested":true,"real_data_tested":true}
---

# Calibration after searching over response hypotheses

Write \(T_j=x^HP_jx\) under \(H_0:x\sim\mathcal{CN}(0,I)\). For fixed rank-one \(P_j\), \(P(T_j>t)=e^{-t}\), but a reported \(T_{\max}\) crosses whenever *any* \(T_j\) does. In two dimensions use \(P_1=e_1e_1^H,\ P_2=e_2e_2^H\). Orthogonal proper Gaussian components are independent, hence \(P(T_{\max}>t)=1-(1-e^{-t})^2\). At \(t=\log 100\), the searched probability is \(0.0199\). Repeating an identical template changes nothing. These two examples have equal grid cardinality and different significance.

For centered proper Gaussian data, \(\mathrm{Cov}(T_i,T_j)=\mathrm{tr}(P_iP_j)\) by the fourth moment pairing identity. Real detector sky templates share data and generally overlap. For any finite union, \(\max_j p_j\le P(\cup_j\{T_j>t\})\le\min(1,\sum_jp_j)\). Pairwise correlations alone generally do not supply a complete extremal law. If minimizing null energy over hypotheses, explicitly implement the lower-tail selection; a fixed-direction, upper-tail null-stream test answers a different question.

**Practical calibration.** Freeze preprocessing, PSD training, masks, trigger formation, coincidence, rank cuts, grids and clustering. Generate exchangeable trials under an explicit noise hypothesis or use representative off-source analysis. Record the event counting rule, livetime and its uncertainty; a per-trial probability alone has no units of events per time. Time slides destroy genuine zero-lag cross-site correlations, so empirical backgrounds require justification when sites share noise. Use injections separate from threshold tuning and compare efficiencies at equivalent significance.

Two independent data vectors can also acquire dependent scores through their weights. If they share an off-source covariance, a fit that gives an unusually high crossing probability raises it for both vectors. If both vectors enter that covariance, their gains compete for a fixed sum. To estimate the chance of any crossing, repeat the full fitting procedure on each independent noise pair and calibrate its maximum. PROB-ADAPT-001 gives the two exact laws for a fixed rank-one response. VAL-ADAPT-002 checks this form of trial dependence across four training sizes.

**Evidence.** Sky minimization and template overlap enter II.C after Eq. (24), p. 5, and III.D, pp. 12–14. The analytic two-template example, overlap covariance and union bounds are independent mathematical checks. VAL-NET-001 tests both the fixed and maximized cases. Neither experiment calibrates the paper's \(10^4\)-direction sky search. [Chatterji et al., v2](https://arxiv.org/abs/gr-qc/0605002v2)

## A held-out search in O3a strain

DATA-001 calibrated the complete 12-tile maximum on 55,740 eligible one-second trials, separately for coherent energy and coherent-minus-null energy in Hanford–Livingston (HL) and Hanford–Livingston–Virgo (HLV). Each threshold admitted 61 calibration seconds (3.94/h). Across 59,069 subsequent seconds, both HL rankings crossed 72 times (4.39/h), and both HLV rankings crossed 27 times (1.65/h). Of the HLV crossings, 26 were common to both rankings. The HLV rankings disagreed on only two days and missed the prespecified rate-equivalence criterion. One calibration day contributed 41 of the 61 HLV baseline crossings. At the primary injection strength both HLV rankings recovered zero of 512 coherent overlays and accepted zero of 512 glitch overlays. The paired day-level interval for each efficiency difference extends from −0.171 to +0.171. These observations leave the equal-rate sensitivity comparison unresolved for the frozen population and direction. The result uses one fixed spectrum per site fitted on 14,751 seconds from separate training days and counts crossing seconds without clustering. [GWOSC O3a strain release](https://doi.org/10.7935/nfnt-hm34)

## Analysis workflows

- [Short-duration all-sky burst search and candidate review](methodology/BURST-SHORT.md)
- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
- [Follow a gravitational-wave alert with electromagnetic observations](methodology/MULTIMESSENGER-FOLLOWUP.md)
- [Report candidates, sensitivity and upper limits in a gravitational-wave analysis](methodology/REPORTING.md)
- [Calibrating zero-lag candidates with time-shifted backgrounds](methodology/SIGNIFICANCE-SLIDES.md)
- [Choosing between a fixed FAR, a loudest event and a background percentile](methodology/SIGNIFICANCE-THRESHOLDS.md)
- [Search on an external trigger and report a distance exclusion](methodology/TRIGGERED-GRB.md)
