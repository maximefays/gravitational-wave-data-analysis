---
id: "INFO-DQM-001"
title: "Quadratic-mean differentiability and the Gaussian local experiment"
domain: "cross-disciplinary"
status: "literature-synthesis"
summary: "Identify when local waveform or noise changes admit a finite score and an information-limited root-n experiment."
aliases: ["differentiability in quadratic mean", "Hellinger tangent", "local asymptotic normality", "contiguity"]
prerequisites: ["INFO-HELLINGER-001", "PE-FISHER-001"]
related_concepts: ["STAT-NUISCORE-001", "INFO-VANTREES-001"]
sources: ["PAPER-GASSIAT-2024", "PAPER-CHEN-MOUSTAKI-2020"]
verification: {"source_checked": true, "derivation_checked": true, "numerical_tested": false, "real_data_tested": false}
---

# Quadratic-mean differentiability and the Gaussian local experiment

For a dominated parametric model write \(s_\theta=\sqrt{p_\theta}\). At an interior parameter, differentiability in quadratic mean means
\[
 \int [s_{\theta+h}-s_\theta-\tfrac12 h^T U_\theta s_\theta]^2\,d\mu=o(\|h\|^2)
\]
for a square-integrable score vector \(U\). Normalization gives \(E_\theta U=0\), and \(I=E_\theta UU^T\). With the project's half-squared-root-distance convention, \(H^2(P_{\theta+h},P_\theta)=h^TIh/8+o(\|h\|^2)\). This gives a coordinate-independent meaning to the Fisher metric through local measurement overlap. One-dimensional paths or directional differentiability used for a particular bound do not automatically provide a full multidimensional expansion. [Gassiat & Stoltz, v1, §§2–3](https://arxiv.org/abs/2402.06431v1)

For an iid regular model differentiable in quadratic mean, the log ratio at a fixed offset \(h/\sqrt n\) relative to \(\theta\) has the null expansion \(h^T\Delta_n-\tfrac12 h^TIh+o_P(1)\), with \(\Delta_n=n^{-1/2}\sum_i U(X_i)\Rightarrow N(0,I)\). At that scale the Gaussian shift experiment has finite separation. Fitting nuisance scores projects the shift in their orthogonal complement. Approximating an LR *maximum* over parameters requires additional localization, identifiability and uniform approximation of the feasible local set; the pointwise expansion does not suffice. [Chen, Moustaki & Zhang, v2, regularity C1–C5 and Theorem 1](https://arxiv.org/abs/2008.03971v2)

**Moving support control.** With \(X\sim\mathrm{Uniform}(0,\theta)\) and positive \(h\), the affinity is \(\sqrt{\theta/(\theta+h)}\). Its expansion gives \(H^2\sim h/(2\theta)\), linear in h instead of quadratic. The model puts probability on a newly available interval. A derivative computed only at points inside the old support loses the contribution from its boundary. The sample maximum approaches the endpoint on an order-1/n scale. A comparable issue arises if a hard event-selection boundary changes with the parameter while its conditioning probability is omitted. In a finite, nonrepeated waveform observation, identifying what grows with n is indispensable: a denser sampling grid of the same band-limited strain is not a sequence of independent experiments.
