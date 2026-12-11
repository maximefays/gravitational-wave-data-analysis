---
id: "NOISE-WITNESS-001"
title: "Witness self-noise and the residual correlated strain spectrum"
domain: "noise-subtraction"
status: "analytically reviewed"
summary: "Distinguish the regression coefficient optimal for single-site subtraction from the physical coupling and the cross-site residual bias."
aliases: ["Schumann noise", "witness SNR", "errors in variables"]
prerequisites: ["NOISE-WIENER-001"]
related_concepts: ["SGWB-MARG-001", "NOISE-ARRAY-001"]
sources: ["PAPER-THRANE-2014-MAGNETIC"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Witness self-noise and the residual correlated strain spectrum

At frequency \(f\) let measured site strain be \(d_a=h_a+n_a+r_a m\), and the calibrated environmental witness \(w_a=m+\eta_a\). Take a common field spectrum \(M\), site-specific witness noise spectra \(N_a\), and independent sensor errors across sites, independent of all strain and common-field terms. The transfer from physical field to strain is complex \(r_a\), in strain per unit field. The minimum mean-square population coefficient predicting strain from the witness is \(b_a=S_{dw}/S_{ww}=r_a M/(M+N_a)\). This shrinks the physical coupling by \(\rho_{w,a}^2/(1+\rho_{w,a}^2)\), with power SNR \(\rho_{w,a}^2=M/N_a\). Even infinite training time cannot remove this attenuation under the model.

After cleaning \(d'_a=d_a-b_a w_a\), the environmental residual is \((r_a-b_a)m-b_a\eta_a\). At one site its PSD is \(|r_a|^2 MN_a/(M+N_a)\). Across distinct sites, the residual environmental CSD in project order is
\[
S'_{12,\rm env}=(r_1-b_1)(r_2-b_2)^*M
=\frac{r_1r_2^*M}{(1+\rho_{w,1}^2)(1+\rho_{w,2}^2)} .
\]
The paper orients some cross statistics with the first site conjugated. Complex quantities in that convention require conjugation here. With independent witness errors, externally measured \(b_a=r_a\) would remove the mean common-field term, yet inject \(|r_a|^2N_a\) into each auto spectrum, affecting estimator variance. A pair of correlated sensor errors instead adds \(b_1 b_2^* S_{\eta_1\eta_2}\). If a local disturbance also drives strain, further cross terms appear; either under- or over-subtraction is possible. Which coefficient is preferable depends on target auto power, cross bias or detection uncertainty.

These identities condition on ensemble coefficients and stable coupling. Re-estimating weights on the candidate can subtract chance signal correlations, while held-out training retains coefficient estimation uncertainty. Inspect residual CSD with its complex phase, local strain power and signal transfer separately. A cleaner auto PSD at both sites cannot in itself certify an unbiased stochastic-background measurement. [Thrane et al., v2, Sec. IV, Eqs. (14)–(26)](https://arxiv.org/pdf/1406.2367v2)

## Analysis workflows

- [Select witnesses and validate subtraction from calibrated strain](methodology/NOISE-SUBTRACTION.md)
- [Report candidates, sensitivity and upper limits in a gravitational-wave analysis](methodology/REPORTING.md)
