---
id: "DET-CAVITY-001"
title: "Arm-cavity storage, poles and free spectral range"
domain: "detector-response"
status: "analytically reviewed"
summary: "Separate optical storage and direction-dependent antenna factors when reasoning about high-frequency response."
aliases: ["Fabry–Perot arm cavity", "storage time", "cavity pole", "free spectral range"]
prerequisites: ["DET-ARM-001"]
related_concepts: ["DET-READOUT-001"]
sources: ["PAPER-RAKHMANOV-2008"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Arm-cavity storage, poles and free spectral range

In a resonant, fixed Fabry–Perot cavity with one-way light travel time \(T_a\) and constant positive round-trip field retention \(0<q=r_1r_2<1\), successive copies of a phase signal arrive at delays \(2jT_a\) with weights \(q^j\). Relative to DC response, summing the geometric series gives
\[
C(f)=(1-q)\sum_{j=0}^\infty q^j e^{-4\pi i fT_a j}=\frac{1-q}{1-q e^{-4\pi i fT_a}}.
\]
The normalization removes the DC gain \(1/(1-q)\); using intensity reflectivities in place of field amplitudes changes the pole. \(C(0)=1\) and the response repeats every \(1/(2T_a)\). For \(4\pi |f|T_a\ll1\), expand the denominator to obtain \(C(f)\simeq[1+i f/f_p]^{-1}\), with low-frequency slope scale \(f_p=(1-q)/(4\pi qT_a)\). The exact exponential envelope of successive echoes has inverse time constant \(-\ln q/(2T_a)\). Its pole in Hz agrees with this slope scale to leading order in \(1-q\) at high finesse. Calling both scales the cavity pole without specifying the approximation can produce small discrepancies.

Under the identical-arm, simple resonant model the Michelson antenna response multiplies \(C(f)\). For \(q\to0\), a single round-trip response remains. At a free spectral range the normalized optical factor returns to unity, while a perpendicular incident wave has a round-trip response zero. Optical resonance alone therefore cannot predict gravitational wave sensitivity. A modern controlled differential arm readout adds feedback, signal recycling and instrument-specific calibration. Applying the same inverse optical response to already calibrated strain can change both the modeled signal and noise units. Use the signal and noise model associated with the actual reported channel. [Rakhmanov, Romano & Whelan, v1, Sec. 4, Eqs. (25)–(33)](https://arxiv.org/pdf/0808.3805v1)
