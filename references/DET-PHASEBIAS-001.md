---
id: "DET-PHASEBIAS-001"
title: "Timing bias from frequency-dependent calibration phase"
domain: "detector-response"
status: "analytically reviewed"
summary: "Project a small phase error onto the arrival-time and constant-phase directions with the waveform-specific spectral weights."
aliases: ["calibration systematics", "phase slope", "clock error"]
prerequisites: ["NET-TIMING-001", "DET-READOUT-001"]
related_concepts: ["NET-TRIANG-001"]
sources: ["PAPER-FAIRHURST-2009"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Timing bias from frequency-dependent calibration phase

Suppose measured positive-frequency data contain a template times \(e^{i\delta\psi(f)}\), and the fitted model allows \(e^{i\delta\phi-2\pi if\delta t}\). To leading order minimize \(E_w[(\delta\psi-\delta\phi+2\pi f\delta t)^2]\) with the normalized noise-weighted template density. The intercept absorbs the mean phase and ordinary weighted regression gives \(\delta t=-\operatorname{Cov}_w(f,\delta\psi)/(2\pi\operatorname{Var}_w f)\). This sign refers to an error multiplying the data. A multiplicative error defined on the template has the opposite sign. A calibrated signal delayed by \(\tau\) carries \(\delta\psi=-2\pi f\tau\), recovering \(\delta t=\tau\). A constant phase error gives zero timing bias when initial phase is free. Altering the template spectrum or noise PSD alters the projection.

If \(|\delta\psi|\le\epsilon\) radians on the retained band, then \(|\operatorname{Cov}(f,\delta\psi)|\le\epsilon E|f-E f|\le\epsilon\sigma_f\), giving \(|\delta t|\le\epsilon/(2\pi\sigma_f)\). A bound on overall amplitude calibration gives a different perturbation direction, orthogonal at linear order in this ideal complex-quadrature model. Timing bias in this approximation is independent of signal amplitude while the random standard error falls as \(1/\rho\). A bright source can therefore have precise yet biased timing.

Network localization depends on differences of such biases. A common absolute clock delay disappears after fitting a shared epoch. Equal frequency-dependent phase errors need not cancel across sites with different spectral weights. For two signals with different spectra in the same detector, a general phase error cannot be summarized by a universal clock shift. This analysis linearizes a smooth phase perturbation about a single mode. If an offset moves the dominant peak of a multimodal timing likelihood, integrate the uncertain calibrated waveform likelihood directly. [Fairhurst, v2, Sec. 5, Eqs. (37)–(45)](https://arxiv.org/pdf/0908.2356v2)
