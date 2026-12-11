---
id: "PHY-CHIRPCYCLES-001"
title: "Adiabatic chirps and the number of cycles per logarithmic interval"
domain: "physics"
status: "analytically reviewed"
summary: "Estimate which part of a chirp contributes coherent SNR from its frequency evolution and amplitude convention."
aliases: ["stationary phase", "number of cycles", "chirp residence time"]
prerequisites: ["PHY-CHARSTRAIN-001"]
related_concepts: ["CW-FSTAT-001", "STAT-MATCH-001"]
sources: ["PAPER-MOORE-2015"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Adiabatic chirps and the number of cycles per logarithmic interval

Write the real strain as \(A(t)\cos\phi(t)\), with peak amplitude \(A\), instantaneous frequency \(F=\dot\phi/(2\pi)>0\) and locally monotonic nonzero chirp rate \(\dot F\) in Hz/s. For a positive Fourier frequency \(f\), the positive rotating exponential is stationary at \(t_f\) where \(F(t_f)=f\). Taylor expansion of its phase gives \(\phi(t)-2\pi ft\simeq \mathrm{const}+\pi\dot F(t_f)(t-t_f)^2\). Integrating that quadratic phase has modulus \(1/\sqrt{|\dot F|}\). The real cosine supplies a half, giving \(|\tilde h|\simeq A(t_f)/(2\sqrt{|\dot F|})\) and \(h_c\simeq A\sqrt{f^2/|\dot F|}\). The review's \(h_0\) is the RMS amplitude; substituting \(A=\sqrt2h_0\) recovers its Eq. (35). The result requires a slowly varying envelope over the stationary region of width \(|\dot F|^{-1/2}\) in time and enough distance from either record edge.

Over \(d\ln f\), a chirp spends \(dt=f\,d\ln f/|\dot F|\) and accumulates \(f^2d\ln f/|\dot F|\) cycles. Thus an equal peak amplitude can yield very different optimal SNR at equal frequency. The cycle count describes the energy in a logarithmic interval and presumes phase tracking for matched filtering. An excess-power search also pays for the noise dimensions in its integration region. Equal accumulated signal energy does not equalize the two searches' thresholds.

The stationary approximation diverges when \(\dot F\to0\) at fixed record length. If the frequency excursion \(|\dot F|T\) is below the resolution \(1/T\), finite observation time controls the Fourier peak. If multiple times map to the same frequency, their complex amplitudes must be added before squaring and they can cancel. A folding frequency trajectory or an abrupt burst cutoff requires a different approximation. [Moore, Cole & Berry, v2, Sec. 3.1, Eqs. (30)–(35)](https://arxiv.org/pdf/1408.0740v2)
