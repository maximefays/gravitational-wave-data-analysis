---
id: "DET-RESP-001"
title: "Delay and tensor response of a short burst"
domain: "detector-response"
status: "pilot"
summary: "Map geocentric polarization coefficients into site strain with a consistent delay sign and covariance frame."
aliases: ["antenna factor","arrival-time phase","plane wave"]
prerequisites: []
related_concepts: ["NET-PROJ-001"]
sources: ["PAPER-CHATTERJI-2006"]
verification: {"source_checked":true,"derivation_checked":true,"numerical_tested":false,"real_data_tested":false}
---

# Delay and tensor response of a short burst

For short observations compared with the rotation of the Earth and arm light travel time short compared with the wave period, treat each interferometer as a stationary differential strain sensor. In a common Cartesian frame its tensor is \(D_a=(u_a u_a^T-v_a v_a^T)/2\) for unit arm directions \(u_a,v_a\). Contraction with the plus and cross basis tensors gives dimensionless \(F_a^A=D_a:e_A\). For orthogonal arms along \(x,y\), and \(e_+=xx^T-yy^T,\ e_\times=xy^T+yx^T\), this gives \(F^+=1,\ F^\times=0\). Calibrated output is strain.

Let \(\Omega\) be the unit vector **toward** the source. A planar wave propagates along \(-\Omega\), giving site arrival delay \(\tau_a=(r_0-r_a)\cdot\Omega/c\). A site lying toward the source receives it earlier (\(\tau_a<0\)). With our negative forward Fourier sign, unshifted data obey \(d_a(f)=\sum_A e^{-2\pi i f\tau_a}F_a^A h_A(f)+n_a(f)\). One may instead advance data with \(T_{aa}=e^{+2\pi i f\tau_a}\). For dense spectral covariance this also maps \(C\mapsto T C T^H\). Acting twice with the propagation correction shifts the predicted sky fringes. All complex exponent arguments are dimensionless.

Unknown sky changes both differential phases and antenna factors. A common origin shift produces a phase absorbable into arbitrary \(h_A(f)\). Missing a site requires slicing both response and unwhitened covariance to the active sites before whitening. Restricting a previously whitened coordinate vector can mix the missing site's measurement into the surviving coordinates.

**Provenance and scope.** Time alignment, measurement and wrong-sky phase are in II.A–B, Eqs. (1)–(4), p. 3, and II.D Eq. (34), p. 7. The tensor contraction, Fourier sign check, common-origin invariance and covariance transformation above are independent consequences of the differential-arm and linear propagation models. No site ephemeris, finite-arm transfer function or physical-detector geometry test was run for this entry. [Chatterji et al., v2](https://arxiv.org/abs/gr-qc/0605002v2)
