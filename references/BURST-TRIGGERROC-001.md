---
id: "BURST-TRIGGERROC-001"
title: "Transporting a follow-up score between detector configurations"
domain: "burst-searches"
status: "analytically reviewed"
summary: "Threshold transport requires the selected background score distribution and the upstream trigger rate as well as a population of recoverable signals."
aliases: ["per-trigger false alarm probability", "BayesWave network efficiency"]
prerequisites: ["BURST-CONSISTENCY-001", "STAT-SELECTED-001"]
related_concepts: ["BAYES-ATOMVOLUME-001", "BURST-SLIDES-001"]
sources: ["PAPER-LEE-TRANSIENTS-2024", "PAPER-LEE-NETWORK-2021"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Transporting a follow-up score between detector configurations

Let U denote acceptance by a frontend and R the dimensionless follow-up ranking score in detector configuration d. For a stationary marked trigger stream with mean noise-trigger rate λ_U,d, its exceedance rate is λ_U,d P₀(R≥r | U,d). The factorization follows by counting accepted triggers and averaging the fraction above threshold. It holds for a population intensity over the same observing state and clustering convention. A Poisson expression for the probability of at least one exceedance in a window needs the additional Poisson count model. If the score is recorded only on selected triggers, the unconditional search efficiency for a specified source distribution is P₁(U|d)P₁(R≥r | U,d). A follow-up applied separately at every injection time estimates a different quantity unless one also imposes the frontend.

At per-trigger false-alarm probability α, use a configuration-specific background quantile r_d and compare detection probability at r_d. At equal FAR, α itself changes with λ_U,d. A simple exact counterexample to score-value interpretation is a configuration change that adds δ to every signal and every background log odds. The respective survival curves then both translate, giving identical per-trigger ROC coordinates; λ_U,d can still change. Randomization or an explicit ties rule matters for a point mass such as a score assigned to Gaussian-noise-like segments. A background tail fraction with zero observed exceedances has finite counting uncertainty. Correlated time-slide triggers need an effective uncertainty model.

Lee et al. studied O3a cWB-selected background, an independent set of injection times and their particular signal, glitch and Gaussian rejection choices. Their measured HL and HLV efficiency curves were similar despite larger signal/glitch scores for many HLV events, complementing the earlier scaling in idealized noise. The conditioning and livetime definition must accompany any transfer of their thresholds. [Lee et al., §§III–V, Figs. 3–5](https://arxiv.org/abs/2403.16837v1) · [Earlier scaling, §IV](https://arxiv.org/abs/2102.10816v1)

## Analysis workflows

- [Gravitational-wave analysis terminology and reporting usage](methodology/GLOSSARY.md)
- [Measuring transient-search recovery with injections](methodology/INJECTIONS-RECOVERY.md)
- [Evaluating a learned gravitational-wave event search at a calibrated false-alarm rate](methodology/ML-SEARCH.md)
