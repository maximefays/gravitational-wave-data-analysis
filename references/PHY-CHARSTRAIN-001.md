---
id: "PHY-CHARSTRAIN-001"
title: "Characteristic strain and SNR per logarithmic frequency"
domain: "physics"
status: "analytically reviewed"
summary: "Compare deterministic waveforms with strain sensitivity curves while retaining Fourier, observation-time and PSD conventions."
aliases: ["characteristic strain", "noise amplitude per logarithmic frequency", "ASD"]
prerequisites: ["DSP-PSD-001"]
related_concepts: ["PHY-HRSS-001", "STAT-MATCH-001"]
sources: ["PAPER-MOORE-2015"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Characteristic strain and SNR per logarithmic frequency

For projected real strain with physical Fourier transform \(\tilde h(f)\) and one-sided noise PSD \(S_n(f)\), define \(h_c=2f|\tilde h|\) and \(h_n=\sqrt{f S_n}\) for \(f>0\). Both carry strain units. Substitution in the known-template matched-filter norm yields \(\rho^2=4\int|\tilde h|^2/S_n\,df=\int (h_c/h_n)^2\,d\ln f\). Every logarithmic frequency interval contributes its width times the local **squared ratio**, rather than the graphical area between two logarithmic ordinates. A ratio of unity across one octave contributes \(\ln 2\) to squared SNR. Narrow overlap between a tall source curve and a sensitivity dip can matter less than weak broadband overlap.

On a one-sided ASD plot the equivalent source ordinate for this comparison is \(h_c/\sqrt f\) in strain/√Hz. It describes a specified transient. A random stationary background instead requires an ensemble covariance and a finite observing time when deriving a detection statistic. Its estimated strain ASD cannot simply replace this deterministic ordinate in the known-template likelihood. Likewise, a curve averaged over sky or inclination must be paired with the same response convention for the signal; projecting a signal and also dividing the detector response into the noise can count antenna suppression twice.

For a real sinusoid of peak amplitude \(A\) at an integer-bin frequency, observed through a rectangular window of duration \(T\), the positive peak has \(|\tilde h|=AT/2\). In locally flat noise Parseval gives \(\rho^2=A^2T/S_n\) up to band-edge loss. The characteristic-strain peak grows as \(T\) while its width shrinks as \(1/T\); a point above the plotted noise curve alone does not determine detection significance. Choose the actual window and duration, then integrate the spectrum. [Moore, Cole & Berry, v2, Sec. 2, Eqs. (16)–(21)](https://arxiv.org/pdf/1408.0740v2)
