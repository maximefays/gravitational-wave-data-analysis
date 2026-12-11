---
id: TF-RIDGE-001
title: Reassigning time-frequency coefficients and recovering oscillatory ridges
domain: signal-processing
status: source-grounded
summary: Distinguish an energy concentration, a phase-derived frequency estimate and a recoverable mode in a multicomponent transient.
aliases: [time-frequency reassignment, synchrosqueezing, Wigner–Ville distribution, ridge detection, instantaneous frequency, cross-term interference]
prerequisites: [TF-ATOMS-001]
related_concepts: [BURST-GRAPH-001, BURST-TRACK-001]
sources: [PAPER-AUGER-2013]
verification: {source_checked: true, derivation_checked: true, numerical_tested: false, real_data_tested: false}
---

# Reassigning time-frequency coefficients and recovering oscillatory ridges

Consider an analytic strain \(x(t)=\sum_k A_k(t)e^{2\pi i\phi_k(t)}\) with \(\phi_k'\) in Hz. In the centered STFT convention of TF-ATOMS-001 write \(V=|V|e^{i\theta}\). On coefficients above a reliability floor, use \(\hat f=(2\pi)^{-1}\partial_t\theta\) and \(\hat t=t-(2\pi)^{-1}\partial_f\theta\). Multiplying an STFT by a linear phase convention changes these formulas. As independent sign checks, a single tone produces \(\partial_t\theta=2\pi f_0\), and an isolated impulse at \(u_0\) with a real positive window gives \(\partial_f\theta=-2\pi(u_0-t)\). Derivative-window STFTs avoid unwrapping noisy phases. [Auger et al., pp. 34–36](https://doi.org/10.1109/MSP.2013.2265316)

Spectrogram reassignment deposits \(|V|^2\) at \((\hat t,\hat f)\), concentrating displayed energy. Frequency synchrosqueezing sums *complex* \(V(t,f)\) at \((t,\hat f)\). With the above convention and \(g(0)\ne0\), \(\int V(t,f)df=g^*(0)x(t)\) by Fourier inversion. Thus integrating the squeezed coefficients over all output frequencies recovers the retained linear integral. Integrating a band around one ridge recovers that component approximately when its amplitude and instantaneous frequency vary slowly across the window, other modes are well separated relative to window bandwidth, and little coefficient mass was discarded. Real signals require the appropriate analytic-signal convention. A ridge can be fitted by maximizing accumulated local magnitude with penalties for slope and curvature. Specify the number of paths, search band, crossing policy and smoothness weights. A fast chirp can spread over many frequencies within the window, and two approaching ridges can merge or exchange identity. [Auger et al., Eqs. (9)–(14)](https://doi.org/10.1109/MSP.2013.2265316)

**Where a spurious ridge comes from.** In Hz, \(W_x(t,f)=\int x(t+u/2)x^*(t-u/2)e^{-2\pi ifu}du\). In the ideal-tone distributional limit, adding two unit tones gives their two auto terms and \(2\cos(2\pi(f_1-f_2)t)\,\delta(f-(f_1+f_2)/2)\). The component between the tones changes sign even though neither tone occupies that frequency. Smoothing with a window's Wigner distribution yields its spectrogram and trades cross-term suppression against blurring. Looking only at \(|W_x|\) hides the sign oscillation. Reassignment of noise is nonlinear, especially near zeros where \(\partial_t\theta=\mathrm{Im}[(\partial_tV)/V]\). A Gaussian STFT coefficient law does not give the null of a ridge extracted after reassignment. For a GW candidate freeze the floor, path choices, transforms and vetoes and recalibrate the entire search on representative background. The cited review demonstrates mode recovery in other signals. Its reconstruction conditions alone do not measure GW detection power. [Auger et al., pp. 34–39](https://doi.org/10.1109/MSP.2013.2265316)
