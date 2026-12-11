---
id: "NET-MIRRORMATCH-001"
title: "Amplitude consistency at timing-degenerate sky positions"
domain: "network-analysis"
status: "analytically reviewed"
summary: "Quantify how much coherent SNR a mirror solution can retain when its relative delays match exactly."
aliases: ["mirror sky position", "network amplitude consistency", "response plane overlap"]
prerequisites: ["NET-TRIANG-001", "NET-PROJ-001"]
related_concepts: ["NET-RANK-001", "CBC-SIREN-001"]
sources: ["PAPER-FAIRHURST-2018"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Amplitude consistency at timing-degenerate sky positions

With three noncollinear sites, reflection across the baseline plane leaves all intersite delays unchanged. Consider a fixed quadrature waveform shape and normalized complex matched-filter output vector \(z\) with whitened noise. For two unrestricted tensor amplitudes the local coherent fit at sky \(\Omega\) uses \(P_\Omega=AA^+\) on its whitened response columns. Write \(P_m\) for the corresponding projector at the mirror. Both use the same arrival alignment. At the true point a noiseless template-consistent signal \(s\) satisfies \(P_\Omega s=s\); the loss in coherent squared amplitude at the mirror is \(\|s\|^2-\|P_ms\|^2=\|(I-P_m)s\|^2\). Under unit noise in each real quadrature this is also twice the profile log-likelihood loss evaluated on the noiseless signal. Distinguish such a mismatch prediction from a posterior odds calculation.

If both response planes have rank two in a three-dimensional complex network, they always share at least one complex dimension. Principal angles quantify the directional mismatch. A source whose observed coherent vector lies in the intersection has no profile score preference between the two skies, at any amplitude. A source directed into the component farthest from the mirror plane can lose large coherent SNR even though timing favors both equally. Source restrictions, such as a prescribed inclination or handedness, shrink either model further. For general unmodelled multi-bin data with common sky but independent polarization coordinates in each bin, sum the mismatch norm over the properly whitened bins; a frequency-dependent response changes each intersection.

This argument conditions on waveform shape, PSD and the two proposed positions. Actual sky maximization permits small timing shifts to partly compensate amplitude disagreement. Uncertainty in calibration, source parameters and broad likelihood peaks further change patch weights. Geometry gives a mechanism for disfavoring a mirror, not a universal fraction of events for which it can be removed. [Fairhurst, v1, Secs. 2–3, coherent localization](https://arxiv.org/pdf/1712.04724v1)
