---
id: "CBC-CHIRP-001"
title: "Inspiral energy balance and the observable chirp mass"
domain: "compact-binaries"
status: "analytically reviewed"
summary: "Infer the leading mass combination and time-frequency residence from a circular radiation-driven inspiral."
aliases: ["chirp mass", "frequency evolution", "quadrupole balance"]
prerequisites: ["PHY-QUAD-001"]
related_concepts: ["PHY-CHIRPCYCLES-001", "CBC-SIREN-001"]
sources: ["PAPER-SATHYAPRAKASH-SCHUTZ-2009"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Inspiral energy balance and the observable chirp mass

For masses \(m_1,m_2\), set \(M=m_1+m_2\), \(\eta=m_1m_2/M^2\) and \(\mathcal M=\eta^{3/5}M\). A Newtonian circular orbit emits dominant harmonic frequency \(f=\Omega/\pi\); the angular orbital frequency is half the angular wave frequency. Use \(x=(\pi GMf/c^3)^{2/3}\). Binding energy \(E=-\eta M c^2x/2\) and quadrupole luminosity \(L=32(c^5/G)\eta^2x^5/5\) give \(\dot E=-L\). Differentiating \(x\) gives
\[
\dot f=\frac{96}{5}\pi^{8/3}(G\mathcal M/c^3)^{5/3} f^{11/3}.
\]
The right side has units s⁻². Integrating gives \(t_c-t=5(G\mathcal M/c^3)^{-5/3}(\pi f)^{-8/3}/256\) if the leading chirp law is extrapolated to infinite frequency. The instantaneous time scale \(f/\dot f\) is \(8/3\) times this extrapolated duration. Use finite upper bounds for a physical observing band or merger model.

At this order any binary with the same chirp mass has the same frequency derivative at the same frequency. Observing a longer phase evolution improves measurement of this combination but cannot separate its component masses at Newtonian order. Higher-order phase, tides, amplitude harmonics and spin physics can break or create other degeneracies. Rising frequency curvature measured from an arbitrary ridge is insufficient to identify a compact binary. Changing line-of-sight velocities, environmental torques, nonquadrupole harmonics or a different radiation mechanism alter the balance relation. Cosmological clocks measure the redshifted chirp mass.

For a fixed observer-frame mass, most inspiral cycles occur below the highest-frequency segment. The contribution to squared SNR still weights by the detector PSD and the spectrum. A lower analysis cutoff can add many waveform cycles but little SNR in a steep noise wall and can greatly increase time span and template density. [Sathyaprakash & Schutz, Sec. 3.4.2, Eqs. (30)–(33)](https://arxiv.org/abs/0903.0338)
