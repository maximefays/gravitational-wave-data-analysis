---
id: FAIL-MIRROR-001
title: A linearly polarized burst can fit both three-site timing mirrors exactly
summary: Even with exact arrival delays and two full-rank responses, a burst confined to the line common to both detector response planes leaves both source directions admissible.
sources: [PAPER-GURSEL-TINTO-1989]
related_concepts: [NET-RECON-001, NET-NULL-001, NET-RANK-001]
---

Section III of Gürsel & Tinto uses the response amplitudes to break the timing ambiguity between a pair of directions mirrored across the sites' plane. The text immediately after Eq. (3.5b) asserts that only the correct template exactly predicts the first detector. Consider fixed long-wavelength responses and arbitrary polarization waveforms. The timing branches already align the records identically. Let \(F_A,F_B\) be real three-by-two antenna matrices with distinct rank-two column spaces. Their planes intersect in a line. Pick a unit detector vector \(s\) on that line. For any burst envelope \(g(t)\), \(s g(t)\) can be produced on either branch by a fixed polarization vector times \(g(t)\). Both reproduce all three strain records, including their relative arrival times. [Gürsel & Tinto, p. 3893](https://doi.org/10.1103/PhysRevD.40.3884)

VAL-GURSEL-001 constructs three equatorial Michelson interferometers at noncollinear sites. The unit common strain is approximately \((-0.37958,0.14872,0.91313)\). Both timing branches reconstruct all samples to within \(2.23\times10^{-16}\) in the configured strain units. Exciting the two polarizations with independent time profiles gives total squared residual below \(4\times10^{-33}\) at the true branch and 0.592775 at its mirror with unit weights. These are deterministic examples. With distinct response planes, independence of the two temporal profiles spans the true plane and removes this exact degeneracy. If the two planes coincide, every strain from that plane is compatible with both.

Retain both timing solutions and inspect their response ranks and residuals under the same waveform freedom. An observation sufficiently close to the intersection can leave weak evidence between the branches in noise. A fourth site off the original baseline plane can supply an independent timing constraint, at the cost of another usable observation. Applying a source-model polarization constraint instead makes the result conditional on that model.
