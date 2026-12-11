---
id: BURST-DESIGN-001
title: Selecting an unmodelled burst search from its signal and glitch assumptions
domain: burst-searches
status: source-grounded
summary: Choose the data representation, treatment of unknown sky and morphology, and glitch alternative before interpreting a burst candidate.
aliases: [Coherent WaveBurst, X-Pipeline, BayesWave, STAMP, seedless clustering, unknown duration, unknown bandwidth, unknown sky position, unmodelled transient]
prerequisites: [NET-PROJ-001, BURST-TRACK-001]
related_concepts: [BURST-GRAPH-001, BURST-CONSISTENCY-001, BAYES-JOINTGLITCH-001, NET-TFCOH-001, BURST-POWER-001]
sources: [PAPER-BACON-2018, PAPER-KLIMENKO-2008, PAPER-SUTTON-2010, PAPER-CORNISH-LITTENBERG-2015, PAPER-THRANE-2011, PAPER-THRANE-COUGHLIN-2014]
verification: {source_checked: true, derivation_checked: false, numerical_tested: false, real_data_tested: false}
---

# Selecting an unmodelled burst search from its signal and glitch assumptions

| Search family and observable | Structure exploited | Nuisance or glitch that can survive |
|---|---|---|
| cWB fits whitened detector wavelet coefficients on candidate clusters | A sky-dependent network response shares polarization amplitudes across sites. Regularization changes the weak-polarization fit. Cluster construction selects the TF support. Wavegraph adds a morphological graph when a waveform family can guide the tracks. | A glitch pair can fit a full-row-rank response in a small network. A restricted graph can exclude unexpected bursts. [Klimenko et al., §§2–3](https://arxiv.org/abs/0802.3232v2) · [Bacon et al., §§II–III](https://arxiv.org/abs/1805.04023v4) |
| Targeted X-Pipeline searches clustered time–frequency pixels near an external trigger | A sky prior and on-source interval reduce the parameter volume. Coherent projection and a comparison with detector-diagonal energy test cancellation. | A loud one-site glitch can cross a pure energy cut. Poor sky registration weakens genuine cancellation. Tune cuts off source and preserve the trigger-window definition. [Sutton et al., §§II–III](https://arxiv.org/abs/0908.3665v2) |
| BayesWave fits coherent wavelet sums and compares model evidences | Sky delays, shared waveform parameters, wavelet-count priors and polarization assumptions couple the sites. Independent site wavelets describe glitches. | At low network SNR or with one site dominating, the allocation depends strongly on priors. An event containing both components calls for a joint model. [Cornish & Littenberg, §§3–6](https://arxiv.org/abs/1410.3835v3) |
| STAMP and directed cross-power searches integrate selected pixels or tracks | The real, delay-corrected cross power adds when two sites contain the same emission. Phase continuity is needed within each Fourier segment. A seedless curve bank can accumulate many individually weak pixels. | A narrow bank misses fragmented or wide tracks. Noise coherent across sites can have a nonzero mean. Searching unknown delay and duration increases the background of loud tracks. [Thrane et al., §§III–V](https://arxiv.org/abs/1012.2150v3) · [Thrane & Coughlin, §§II–IV](https://arxiv.org/abs/1401.8060v1) |

**Choosing the domain of the search.** For a point source with delay error \(\delta\tau\), the directed real cross power loses a factor \(\cos(2\pi f\delta\tau)\) at frequency \(f\) for a real aligned signal mean. Cover the high-frequency end when choosing a delay grid. On one short baseline a delay labels a ring on the sky. A changing baseline or antenna pattern breaks the single-static-delay approximation over a long observation. Network projection uses the full set of site delays and antenna responses. Maximizing over sky, constraining sky from an external trigger, and integrating over a prior define different inferential questions.

For unknown duration \(T_s\) and bandwidth \(B_s\), a bank of rectangular tiles covers roughly \(T_s B_s\) complex interior Fourier modes per tile in the ideal disjoint-bin construction. A broad tile includes extra noise directions for a narrow signal. Thin tracks trade breadth for sensitivity to a chosen morphology. A broadband impulse can be better localized with a short time window, while a weak slowly evolving tone benefits from longer coherent segments until drift smears the bins. A coherent network fit measures power compatible with the response. A residual veto, a Bayesian evidence ratio, an image reconstruction error and a track ranking have different interpretations. Compare recovered populations using the same observing time, masks, injection distribution and search-level error criterion. The cited search comparisons do not supply a universal ranking across these families.

## Analysis workflows

- [Choosing between a fixed FAR, a loudest event and a background percentile](methodology/SIGNIFICANCE-THRESHOLDS.md)
- [Search on an external trigger and report a distance exclusion](methodology/TRIGGERED-GRB.md)
