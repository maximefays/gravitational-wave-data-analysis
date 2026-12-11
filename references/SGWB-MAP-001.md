---
id: SGWB-MAP-001
title: Which anisotropic sky powers can a detector network resolve?
domain: stochastic-backgrounds
status: verified
summary: Estimate angular power from detector cross spectra, propagate its sampling covariance through regularization, and test which sky components are confounded by environmental correlations.
aliases: [stochastic sky map, dirty map, Fisher matrix, anisotropic cross-correlation, sky resolution operator]
prerequisites: [SGWB-ORF-001]
related_concepts: [SGWB-SCORE-001, NET-RANK-001]
sources: [PAPER-ROMANO-CORNISH-2017]
verification: {source_checked: true, derivation_checked: true, numerical_tested: true, real_data_tested: false}
---

# Which anisotropic sky powers can a detector network resolve?

For an unpolarized stochastic field with known spectral shape, a detector pair measures a linear combination of angular powers in each time-frequency cell. Define a one-sided cross spectrum \(c=2\tilde d_I\tilde d_J^*/\tau\) for a positive interior frequency of a segment of duration \(\tau\). Its units are strain²/Hz. In the 2017 convention a response matrix element for a pixel power density is its solid angle times \(\bar H(f)\sum_A R_I^A R_J^{A*}/2\). For integrated pixel power, absorb the solid angle into the unknown. The expected cross spectrum is \(Mp\), plus any instrumental cross spectrum. Baseline phase matters even when the sky power itself is real. [Romano & Cornish, §§7.1 and 7.3](https://arxiv.org/abs/1608.06889v2)

**Count each quadrature once.** Let \(y=(\operatorname{Re}c,\operatorname{Im}c)^T\) denote real and imaginary parts stacked over all selected observations, and \(A=[\operatorname{Re}M;\operatorname{Im}M]\) the corresponding real design. At zero cross spectrum two independent proper Gaussian Fourier coefficients with auto PSDs \(P_I,P_J\) give \(\operatorname{Var}(\operatorname{Re}c)=\operatorname{Var}(\operatorname{Im}c)=P_I P_J/2\). Averaging \(L\) independent products divides each variance by \(L\). Repeated negative-frequency conjugates carry the same information. A nonzero mean cross spectrum or correlated time-frequency cells can require an expanded covariance model.

**What the map estimates.** Fix the design, unrestricted real map coefficients and the known quadrature covariance \(V\). Generalized least squares gives the dirty map \(X=A^TV^{-1}y\) and Fisher matrix \(F=A^TV^{-1}A\). Under matching noise moments, \(E[X]=Fp\) and \(\mathrm{Cov}(X)=F\). The dirty map of one unit sky pixel is a column of \(F\). These identities follow by linearity without requiring individual cross products to have a Gaussian density. The interpretation as maximum likelihood additionally assumes a suitable Gaussian likelihood for the data being fit.

Factor \(V=LL^T\), whiten \(A\) and \(y\) by solving with \(L\), and retain singular values of the whitened design above a specified cutoff. For a hard cutoff, the clean estimate has mean \(P_r p\) where \(P_r\) projects onto retained right singular vectors. Its covariance on a retained mode of singular value \(s\) is \(1/s^2\). Zero variance in a discarded coordinate simply means the algorithm fixed that coordinate. For any regularization mapping the dirty map to \(GX\), use the resolution operator \(GF\) and covariance \(GFG^T\) when the assumed noise covariance is correct. If the actual covariance of \(y\) is \(V_*\), propagate it through the complete map weights \(B=GA^TV^{-1}\) as \(BV_*B^T\).

**Distinguish two kinds of missing information.** Identical response columns for two sky pixels identify their sum. Additional baseline phase coverage can distinguish them. An instrumental cross spectrum \(b\) adds \(A^TV^{-1}b\) to the mean dirty map in real coordinates. If \(b=Aq\), it produces the same mean as sky increment \(q\) across that entire design. More measurements with those same signatures reduce variance while preserving this ambiguity. Include nuisance templates in the whitened design and inspect whether the sky modes of interest survive projection away from their span. Use independent constraints when those spaces overlap.

**Tested example.** Two antipodal pixels with integrated powers 0.16 and 0.04 have identical real responses at zero relative phase. The expected minimum-norm map there is (0.10, 0.10). A second state with opposite quarter-cycle phases resolves the difference in the imaginary cross spectrum. The ensemble mean reconstructed powers were 0.16015 and 0.03956 over 40,000 independent trials averaging 32 cross products in each state. A nuisance column copying the first pixel left the augmented design at rank two for three unknowns. VAL-SGWB-MAP-001 tests clean and dirty map moments for both a null and an injected sky. The fixture fixes the weights and rank rule and measures no sky-scan event rate. The response and rank arguments apply under the sampling conditions above. [Source formulation, Eqs. (7.28)–(7.47), §9.6](https://doi.org/10.1007/s41114-017-0004-1)

## Analysis workflows

- [Estimate an isotropic stochastic background across baselines](methodology/SGWB-ISOTROPIC.md)
